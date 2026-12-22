"""HTTP transport for the async client, and the policy both clients share.

Owns: auth header construction and retry-with-backoff on transient errors.
Endpoint wrappers (e.g. `Accounts`, `Profiles`) call into this module rather
than calling httpx directly, so retry and auth behavior stays in one place. Pagination lives one level up — each
generated `iter_*` method drives its corresponding `get_*` in a loop, so
sparse-fields, dict_responses, and any other request-level behavior flows
through unchanged.

`_TransportBase` holds everything that doesn't do I/O: headers, auth, the
retry and token-refresh decisions, and logging. `_Transport` (here) and
`_sync_transport._SyncTransport` add only the I/O — the httpx client, the
request, the backoff sleep and the refresh lock — so the two clients retry,
refresh and log identically.

Retries. A response is retried when retrying can't repeat a write:

- 429 on any method: the server rejected the request without acting on it.
- 500, 502, 503, 504 and 524 on GET, PUT and DELETE, which are idempotent.
  POST and PATCH aren't retried on these: the write may already have
  happened, and Klaviyo has no idempotency keys to make a retry safe.
- A connection error, timeout or dropped connection on GET, PUT and DELETE.
  On POST and PATCH only a failure to connect is retried (`ConnectError`,
  `ConnectTimeout`, `PoolTimeout`), since the request was never sent.

The wait before a retry is the response's `Retry-After` when it has one,
exactly as given and however long (as the legacy SDK did); otherwise it
backs off exponentially with jitter, capped at `max_delay`. There's no timeout unless you set
one (`timeout=`, or `request_options={"timeout": ...}`), also as the legacy
SDK had it: some endpoints take minutes.

Headers live on the transport, not on the httpx client, and are sent with
every request. That lets scoped clients from `options()` share their
parent's connection pool while sending their own revision and headers.
The `Authorization` value and its refresh lock are an `_AuthState`, which
scoped clients share with their parent unless they change the credentials,
so a token refreshed by one is used by all.

Only a 2xx response is a success: anything else, a redirect included (the
SDK doesn't follow them), raises a `KlaviyoAPIError`.
"""

from __future__ import annotations

import asyncio
import contextvars
import functools
import inspect
import ipaddress
import json
import logging
import math
import os
import platform
import random
import ssl
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any, ClassVar, Literal, Mapping, Union
from urllib.parse import parse_qs

import httpx

from ._types import RawResponse, RefreshAccessToken, RequestOptions
from .exceptions import KlaviyoAPIError, KlaviyoAuthError, KlaviyoConnectionError, error_for_status

# Re-exported: `RefreshAccessToken` lived here before `_types`.
__all__ = ["RefreshAccessToken", "user_agent"]


DEFAULT_BASE_URL = "https://a.klaviyo.com"
# default-revision:start  (updated by codegen from spec)
DEFAULT_REVISION = "2026-10-15"
# default-revision:end
DEFAULT_MAX_RETRIES = 3
DEFAULT_MAX_DELAY_S = 60.0
# No timeout, as in the legacy SDK: some endpoints take minutes.
DEFAULT_TIMEOUT_S: float | None = None
# Retried on any method (see the module docstring).
RETRYABLE_ON_ANY_METHOD: frozenset[int] = frozenset({429})
# Retried on idempotent methods only.
RETRYABLE_STATUSES: frozenset[int] = frozenset({429, 500, 502, 503, 504, 524})
IDEMPOTENT_METHODS: frozenset[str] = frozenset({"GET", "HEAD", "OPTIONS", "PUT", "DELETE"})
# Connection failures that mean the request was never sent, so retrying
# can't repeat a write.
_NOT_SENT_ERRORS: tuple[type[httpx.TransportError], ...] = (
    httpx.ConnectError,
    httpx.ConnectTimeout,
    httpx.PoolTimeout,
)
# Transient failures that may happen after the request was sent: retried on
# idempotent methods only.
_TRANSIENT_ERRORS: tuple[type[httpx.TransportError], ...] = (
    httpx.TimeoutException,
    httpx.NetworkError,
    httpx.RemoteProtocolError,
)
_RESERVED_HEADER_NAMES: frozenset[str] = frozenset(
    {"authorization", "revision", "accept"}
)
# The keys `request_options=` takes (`_types.RequestOptions`).
_REQUEST_OPTION_KEYS: frozenset[str] = frozenset({"timeout", "max_retries", "headers"})
# The exponent of the backoff is capped here, so a huge `max_retries` can't
# overflow `2.0 ** n`. 2 ** 32 seconds is far past any sane `max_delay`.
_MAX_BACKOFF_EXPONENT = 32

# What `verify=` takes: `True` (system CAs), `False`, a CA bundle file or
# directory, or an `ssl.SSLContext`.
VerifyTypes = Union[bool, str, os.PathLike[str], ssl.SSLContext]
# What `cert=` takes: a PEM file with the key, or `(cert_file, key_file)`.
CertTypes = Union[str, tuple[str, str]]

# Build the default SSL context once per process. `httpx.create_ssl_context()`
# loads the CA bundle and parses every cert — cheap once, but pricy when paid
# per httpx client instance. It's read-only: any other `verify=` or `cert=`
# gets a context of its own (see `_ssl_context`), so a client certificate
# loaded for one client is never presented by another.
_DEFAULT_SSL_CONTEXT = httpx.create_ssl_context()

# The `_AuthState`s whose refresh callback is running in this context. A
# request the callback makes on the same client mustn't wait for the lock
# the refresh holds, or refresh again: its 401 is raised instead.
_REFRESHING: contextvars.ContextVar[frozenset[int]] = contextvars.ContextVar(
    "klaviyo_api_refreshing", default=frozenset()
)

logger = logging.getLogger("klaviyo_api")
# A library logs only where the application has configured logging: without
# this, Python's last-resort handler prints every warning and error to stderr.
logger.addHandler(logging.NullHandler())


@functools.lru_cache(maxsize=1)
def _sdk_version() -> str:
    """The installed distribution's version, for the User-Agent. Read from
    the package metadata so `setup.py` keeps the only version field."""
    try:
        from importlib.metadata import packages_distributions, version

        package = __name__.split(".")[0]
        for dist in sorted(packages_distributions().get(package, [])):
            return version(dist)
    except Exception:  # noqa: BLE001 — never fail a request over the User-Agent
        pass
    return "unknown"


def user_agent(app_info: str | None = None, *, client: Literal["sync", "async"]) -> str:
    """`klaviyo-api-python/<version> (<client>) python/<version> httpx/<version>`,
    with the caller's `app_info` (e.g. `"MyPlugin/1.2.3"`) appended. `client`
    is `sync` or `async`, so API usage can be counted by client; the bundled
    legacy client sends `(legacy)` (see `_legacy_user_agent`)."""
    agent = (
        f"klaviyo-api-python/{_sdk_version()} ({client}) "
        f"python/{platform.python_version()} httpx/{httpx.__version__}"
    )
    return f"{agent} {app_info}" if app_info else agent


def _with_cursor(params: Mapping[str, Any] | None) -> Mapping[str, Any] | None:
    """`params` with a `page[cursor]` that's a `links.next` URL (as the
    legacy SDK took it) replaced by the cursor in that URL."""
    value = params.get("page[cursor]") if params else None
    if isinstance(value, str) and ("page[cursor]=" in value or "page%5Bcursor%5D=" in value):
        found = parse_qs(value.split("?", 1)[-1]).get("page[cursor]")
        if found:
            return {**params, "page[cursor]": found[0]}  # type: ignore[dict-item]
    return params


def _parse_retry_after(value: str | None) -> float | None:
    """Parse a `Retry-After` header per RFC 9110: either a non-negative
    integer of seconds, or an HTTP-date. Returns seconds-from-now, or
    None if the value is missing or unparseable."""
    if not value:
        return None
    try:
        seconds = float(value)
    except ValueError:
        pass
    else:
        # `inf` or `nan` isn't a wait anyone can honor: use the backoff.
        return max(0.0, seconds) if math.isfinite(seconds) else None
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())


def _parse_error_body(raw: bytes) -> object:
    """Decode an error response body: parsed JSON when possible, decoded
    text otherwise. Keeps `KlaviyoAPIError.body` consistently typed."""
    if not raw:
        return ""
    text = raw.decode("utf-8", errors="replace")
    try:
        return json.loads(text)
    except ValueError:
        return text


def _rewind_files(files: Mapping[str, Any]) -> bool:
    """Reset every file-like value in `files` to position 0 in preparation
    for a retry. Returns True on success; False if any stream is not
    seekable (caller should not retry — re-uploading an empty body is
    silent corruption). Raw `bytes` values pass through unchanged.

    Handles both shapes httpx accepts: a bare value, or a tuple where the
    second element is the content (`(filename, content)` /
    `(filename, content, content_type)`).
    """
    for value in files.values():
        stream = value[1] if isinstance(value, tuple) and len(value) >= 2 else value
        if isinstance(stream, (bytes, bytearray)):
            continue
        seek = getattr(stream, "seek", None)
        if seek is None:
            return False
        try:
            seek(0)
        except (OSError, ValueError):
            return False
    return True


def _clean_secret(name: str, value: object) -> str:
    """`value` without surrounding whitespace (a key read from a file or a
    secret often ends in a newline), or `KlaviyoAuthError` if it's still not
    a usable header value. The message never includes the value."""
    if not isinstance(value, str):
        raise KlaviyoAuthError(f"{name} must be a str, not {type(value).__name__}")
    cleaned = value.strip()
    if not cleaned:
        raise KlaviyoAuthError(f"{name} is empty")
    # Keys and tokens are printable ASCII. Anything else would make httpx
    # reject the header with an error that quotes it.
    if not all("!" <= c <= "~" for c in cleaned):
        raise KlaviyoAuthError(
            f"{name} contains whitespace, control or non-ASCII characters"
        )
    return cleaned


def _build_auth_header(
    api_key: str | None, access_token: str | None
) -> tuple[str, str]:
    # Use `is not None`, not truthiness — passing api_key="" alongside a
    # real access_token shouldn't silently use the token; it should fail
    # mutual-exclusion. And api_key="" alone shouldn't say "missing", it
    # should say "empty".
    if api_key is not None and access_token is not None:
        raise KlaviyoAuthError("pass exactly one of api_key or access_token")
    if api_key is not None:
        return "Authorization", f"Klaviyo-API-Key {_clean_secret('api_key', api_key)}"
    if access_token is not None:
        return "Authorization", f"Bearer {_clean_secret('access_token', access_token)}"
    raise KlaviyoAuthError("one of api_key or access_token is required")


def _is_loopback(host: str) -> bool:
    if host == "localhost" or host.endswith(".localhost"):
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def _check_base_url(base_url: str) -> None:
    """Refuse an `http://` base URL, except for a local test server: it
    would send the credentials unencrypted, and Klaviyo answers it with a
    redirect to https, which the SDK doesn't follow."""
    url = httpx.URL(base_url)
    if url.scheme == "http" and not _is_loopback(url.host):
        raise ValueError(
            "base_url uses http://, which would send your credentials unencrypted: "
            "use https:// (http:// is allowed only for localhost)"
        )


def _ssl_context(verify: VerifyTypes, cert: CertTypes | None) -> ssl.SSLContext | bool:
    """The `verify=` value for httpx. Builds the context here, not in
    httpx, since httpx 0.28 deprecates a CA path and `cert=`; and builds a
    new one whenever `cert` is given, so the shared default is never
    changed."""
    if isinstance(verify, ssl.SSLContext):
        if cert is not None:
            raise ValueError(
                "pass either cert= or an ssl.SSLContext as verify=, not both: load the "
                "client certificate into your context with load_cert_chain()"
            )
        return verify
    if cert is None:
        if verify is True:
            return _DEFAULT_SSL_CONTEXT
        if verify is False:
            return False
    if verify is True:
        ctx = httpx.create_ssl_context()  # a new one, with the same CAs as the default
    elif verify is False:
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    elif isinstance(verify, (str, os.PathLike)):
        if os.path.isdir(verify):
            ctx = ssl.create_default_context(capath=verify)
        else:
            ctx = ssl.create_default_context(cafile=verify)
    else:
        raise TypeError(
            f"verify must be a bool, a CA bundle path or an ssl.SSLContext, not {type(verify).__name__}"
        )
    if cert is not None:
        if isinstance(cert, str):
            ctx.load_cert_chain(cert)
        else:
            ctx.load_cert_chain(*cert)
    return ctx


def _check_request_options(options: RequestOptions | None) -> None:
    if options:
        unknown = set(options) - _REQUEST_OPTION_KEYS
        if unknown:
            raise TypeError(
                f"request_options got unexpected keys: {sorted(unknown)}. "
                f"Accepted: {sorted(_REQUEST_OPTION_KEYS)}"
            )


class _AuthState:
    """The `Authorization` value a client sends and the lock its token
    refreshes take. Shared by a client and the scoped clients its
    `options()` makes (unless they change the credentials), so a token one
    of them refreshes is the one all of them send."""

    __slots__ = ("value", "lock")

    def __init__(self, value: str, lock: Any) -> None:
        self.value = value
        self.lock = lock


def _drop_reserved(headers: Mapping[str, str] | None) -> dict[str, str]:
    """Caller-provided headers without the ones that would collide with the
    validated auth / revision / accept headers, *case-insensitively* — HTTP
    headers don't care about case, so `{"authorization": …}` is the same
    attack surface as `{"Authorization": …}`."""
    return {
        k: v for k, v in (headers or {}).items() if k.lower() not in _RESERVED_HEADER_NAMES
    }


class _TransportBase:
    """What `_Transport` and `_SyncTransport` share: everything but the I/O.

    A subclass creates `self._http` from `self._http_kwargs` (or reuses the
    `http_client` it was given) and implements the request loop with these
    helpers, in this order: build `_headers_for` the attempt, send, then
    `_log_attempt`; on a transport error, sleep for `_connection_retry_delay`
    (which raises once retrying is over); on a 401, `_should_refresh` and its
    own `_refresh_auth`; otherwise sleep for `_retry_delay` (which raises once
    retrying is over).
    """

    # Which client this transport serves, for the User-Agent.
    _CLIENT: ClassVar[Literal["sync", "async"]]

    def __init__(
        self,
        *,
        api_key: str | None,
        access_token: str | None,
        base_url: str,
        revision: str,
        timeout: float | None,
        max_retries: int,
        max_delay: float,
        inline_includes: bool = False,
        proxy: str | None = None,
        verify: VerifyTypes = True,
        cert: CertTypes | None = None,
        default_headers: Mapping[str, str] | None = None,
        refresh_access_token: RefreshAccessToken | None = None,
        app_info: str | None = None,
        http_client: Any = None,
        auth: _AuthState | None = None,
    ) -> None:
        _check_base_url(base_url)
        if auth is None:
            # Validated even when `auth` is shared, so bad credentials
            # always fail at construction.
            _, auth_value = _build_auth_header(api_key, access_token)
            auth = _AuthState(auth_value, self._new_lock())
        self._auth = auth
        # `httpx.Headers` is case-insensitive, so a caller's `User-Agent` (or
        # any other header) replaces ours instead of being sent twice.
        headers = httpx.Headers({"user-agent": user_agent(app_info, client=self._CLIENT)})
        headers.update(_drop_reserved(default_headers))
        headers["revision"] = revision
        headers["accept"] = "application/vnd.api+json"
        self._base_headers = headers
        self._base_url = base_url
        # The httpx client's arguments; the subclass builds its client. No
        # headers: they're sent per request (see the module docstring). None
        # with a shared pool, which has its own TLS settings, so `options()`
        # doesn't read the cert or CA files again.
        self._http_kwargs: dict[str, Any] = (
            {
                "base_url": base_url,
                "timeout": timeout,
                "proxy": proxy,
                "verify": _ssl_context(verify, cert),
            }
            if http_client is None
            else {}
        )
        # A shared pool (from `options()`) belongs to the parent client,
        # which closes it.
        self._shared_http = http_client
        self._timeout = timeout
        self._max_retries = max_retries
        self._max_delay = max_delay
        self._inline_includes = inline_includes
        self._refresh_access_token = refresh_access_token

    @staticmethod
    def _new_lock() -> Any:
        """The lock token refreshes take: a `threading.Lock` or an
        `asyncio.Lock`. Implemented by each subclass."""
        raise NotImplementedError

    @property
    def _headers(self) -> httpx.Headers:
        """The client's headers, with the current `Authorization`."""
        headers = httpx.Headers(self._base_headers)
        headers["Authorization"] = self._auth.value
        return headers

    def _check_raw_path(self, path: str) -> None:
        """For `raw_request`: a path, or a URL on the client's own base URL.
        Anything else would send the credentials to another host."""
        url = httpx.URL(path)
        if not url.scheme and not url.host:
            return
        base = httpx.URL(self._base_url)
        if (url.scheme, url.host, url.port) != (base.scheme, base.host, base.port):
            raise ValueError(
                "raw_request takes a path such as '/api/accounts', or a URL on the "
                "client's base_url; another host would get your credentials"
            )

    def _check_open(self, method: str, path: str) -> None:
        # `_http` is the subclass's `httpx.Client` or `httpx.AsyncClient`.
        if getattr(getattr(self, "_http", None), "is_closed", False):
            raise KlaviyoConnectionError(f"klaviyo {method} {path}: the client is closed")

    def _maybe_inline(self, payload: Any) -> Any:
        """Apply `inline_includes` denormalization if the client opted in."""
        if not self._inline_includes:
            return payload
        from ._decorators import inline_includes_into_data

        return inline_includes_into_data(payload)

    def _decode(self, response: httpx.Response) -> Any:
        """A response body for the caller: None if empty, else the parsed
        JSON, or the text when the body isn't JSON."""
        if not response.content:
            return None
        try:
            payload = response.json()
        except ValueError:
            return response.text
        return self._maybe_inline(payload)

    def _raw(self, response: httpx.Response) -> RawResponse:
        return RawResponse(response.status_code, response.headers, self._decode(response))

    def _headers_for(
        self,
        *,
        json: Any | None,
        files: Mapping[str, Any] | None,
        revision: str | None,
        options: RequestOptions | None,
    ) -> httpx.Headers:
        """The headers one attempt is sent with: the client's, then the
        call's `request_options` headers, the revision and the content type."""
        headers = httpx.Headers(self._headers)
        if options and options.get("headers"):
            headers.update(_drop_reserved(options["headers"]))
        # `is not None`, not truthiness — `revision=""` is a caller bug we
        # want surfaced (server will 400) rather than silently falling back
        # to the client's default revision header.
        if revision is not None:
            headers["revision"] = revision
        # httpx's `json=` defaults Content-Type to application/json; the
        # JSON:API spec wants application/vnd.api+json. Skip when `files=`
        # is present (multipart) — httpx owns that boundary header.
        if json is not None and files is None:
            headers["content-type"] = "application/vnd.api+json"
        return headers

    def _timeout_for(self, options: RequestOptions | None) -> float | None:
        # `"timeout": None` turns the timeout off for the call.
        if options and "timeout" in options:
            return options["timeout"]
        return self._timeout

    def _max_retries_for(self, options: RequestOptions | None) -> int:
        if options and options.get("max_retries") is not None:
            return options["max_retries"]
        return self._max_retries

    @staticmethod
    def _log_attempt(
        method: str, path: str, response: httpx.Response, started: float, attempt: int
    ) -> None:
        elapsed_ms = (time.monotonic() - started) * 1000
        logger.debug(
            "klaviyo %s %s -> %d (%.1fms, attempt %d)",
            method,
            path,
            response.status_code,
            elapsed_ms,
            attempt,
        )

    def _should_refresh(
        self,
        response: httpx.Response,
        *,
        auth_refreshed: bool,
        files: Mapping[str, Any] | None,
        method: str,
        path: str,
    ) -> bool:
        """Whether to try the token-refresh callback for this response.

        A 401 (expired/invalid/revoked token) triggers the callback at most
        once per request: if the fresh token still 401s, the credentials are
        genuinely bad and we surface it rather than loop.
        """
        if (
            response.status_code != 401
            or self._refresh_access_token is None
            or auth_refreshed
            # A request from inside this client's own refresh callback.
            or id(self._auth) in _REFRESHING.get()
        ):
            return False
        # Multipart bodies: httpx consumed any BinaryIO on this attempt, so
        # rewind before re-sending. Bail (surface the 401) if a stream isn't
        # seekable rather than re-upload empty.
        if files is not None and not _rewind_files(files):
            logger.error(
                "klaviyo %s %s -> 401 (multipart body has non-seekable "
                "stream; cannot retry after token refresh)",
                method,
                path,
            )
            raise self._error(response)
        return True

    @staticmethod
    def _error(response: httpx.Response) -> KlaviyoAPIError:
        return error_for_status(
            response.status_code, _parse_error_body(response.content), response.headers
        )

    def _install_refreshed(self, result: object) -> bool:
        """Install a token the refresh callback returned. False for a falsy
        one ("couldn't refresh"); `KlaviyoAuthError` for an unusable one."""
        if not result:
            return False
        token = _clean_secret("the token refresh_access_token returned", result)
        self._auth.value = f"Bearer {token}"
        return True

    @staticmethod
    def _log_refreshed(method: str, path: str) -> None:
        logger.warning(
            "klaviyo %s %s -> 401, refreshed access token and retrying",
            method,
            path,
        )

    @staticmethod
    def _retryable(method: str, status: int) -> bool:
        if status in RETRYABLE_ON_ANY_METHOD:
            return True
        return method.upper() in IDEMPOTENT_METHODS and status in RETRYABLE_STATUSES

    def _retry_delay(
        self,
        response: httpx.Response,
        *,
        attempt: int,
        files: Mapping[str, Any] | None,
        method: str,
        path: str,
        max_retries: int | None = None,
    ) -> float:
        """Seconds to sleep before retrying a failed response, or raise its
        `KlaviyoAPIError` if it shouldn't be retried."""
        retries = self._max_retries if max_retries is None else max_retries
        if self._retryable(method, response.status_code) and attempt <= retries:
            delay = self._sleep_for(attempt, response)
            # Multipart retries: httpx already consumed any BinaryIO in
            # `files` on the failed attempt. Rewind seekable streams so
            # the next attempt re-uploads the full content; bail with the
            # original error if a stream isn't seekable (re-uploading an
            # empty body is worse than surfacing the original 429).
            if files is not None and not _rewind_files(files):
                logger.error(
                    "klaviyo %s %s -> %d (multipart body has non-seekable "
                    "stream; cannot retry)",
                    method,
                    path,
                    response.status_code,
                )
                raise self._error(response)
            # Numerator = attempts made so far (including the one that
            # just failed); denominator = total attempts allowed
            # (1 initial + N retries). At "attempt 3/4", one more try
            # is still coming.
            logger.warning(
                "klaviyo %s %s -> %d, retrying in %.2fs (attempt %d/%d)",
                method,
                path,
                response.status_code,
                delay,
                attempt,
                retries + 1,
            )
            return delay
        status = response.status_code
        if self._retryable(method, status):
            logger.error(
                "klaviyo %s %s -> %d (giving up after %d attempt%s)",
                method,
                path,
                status,
                attempt,
                "" if attempt == 1 else "s",
            )
        elif 400 <= status < 500:
            # Handled by the caller, typically (a 404 or 409 is often expected).
            logger.info("klaviyo %s %s -> %d", method, path, status)
        elif 300 <= status < 400:
            logger.error(
                "klaviyo %s %s -> %d (redirects aren't followed: check base_url)",
                method,
                path,
                status,
            )
        else:
            logger.error("klaviyo %s %s -> %d (not retried)", method, path, status)
        raise self._error(response)

    def _connection_retry_delay(
        self,
        exc: httpx.TransportError,
        *,
        attempt: int,
        files: Mapping[str, Any] | None,
        method: str,
        path: str,
        max_retries: int,
    ) -> float:
        """Seconds to sleep before retrying after a transport error (no
        response), or raise `KlaviyoConnectionError` from it if it shouldn't
        be retried. Call from the `except` block, so the httpx error chains
        as the `__cause__`."""
        retryable = isinstance(exc, _NOT_SENT_ERRORS) or (
            method.upper() in IDEMPOTENT_METHODS and isinstance(exc, _TRANSIENT_ERRORS)
        )
        if (
            retryable
            and attempt <= max_retries
            and (files is None or _rewind_files(files))
        ):
            delay = self._sleep_for(attempt, None)
            assert delay is not None  # no response, so no Retry-After to exceed
            logger.warning(
                "klaviyo %s %s -> %s, retrying in %.2fs (attempt %d/%d)",
                method,
                path,
                type(exc).__name__,
                delay,
                attempt,
                max_retries + 1,
            )
            return delay
        logger.error(
            "klaviyo %s %s -> %s (giving up after %d attempt%s)",
            method,
            path,
            type(exc).__name__,
            attempt,
            "" if attempt == 1 else "s",
        )
        if isinstance(exc, httpx.LocalProtocolError):
            # Its message quotes the header httpx rejected, which can be the
            # credentials: leave it, and the httpx error, out.
            raise KlaviyoConnectionError(
                f"klaviyo {method} {path}: LocalProtocolError: the request couldn't be "
                "sent, usually because a header value is invalid (details withheld: "
                "they can include credentials)"
            ) from None
        raise KlaviyoConnectionError(
            f"klaviyo {method} {path}: {type(exc).__name__}: {exc}"
        ) from exc

    @staticmethod
    def _other_http_error(exc: httpx.HTTPError, method: str, path: str) -> KlaviyoConnectionError:
        """A `KlaviyoConnectionError` for an httpx error that isn't a
        transport error, such as a body that fails to decompress."""
        return KlaviyoConnectionError(f"klaviyo {method} {path}: {type(exc).__name__}: {exc}")

    def _sleep_for(self, attempt: int, response: httpx.Response | None) -> float:
        """Seconds to sleep before the next retry.

        A `Retry-After` is waited out exactly, however long it is, as the
        legacy SDK did: retrying earlier than the server asked just earns
        another 429, and later wastes the window it gave. Without one (also
        after a connection error, which has no response, or for an `inf` or
        unparsable value) the wait backs off exponentially, capped at
        `max_delay`, with 50–100% multiplicative jitter.
        """
        retry_after = (
            _parse_retry_after(response.headers.get("retry-after"))
            if response is not None
            else None
        )
        if retry_after is not None:
            return retry_after
        exponent = min(max(attempt - 1, 0), _MAX_BACKOFF_EXPONENT)
        base = max(min(2.0**exponent, self._max_delay), 0.0)
        return base * (0.5 + random.random() / 2.0)


class _Transport(_TransportBase):
    """Owns the httpx.AsyncClient and the async request/retry plumbing."""

    _CLIENT = "async"

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._http = self._shared_http or httpx.AsyncClient(**self._http_kwargs)

    @staticmethod
    def _new_lock() -> asyncio.Lock:
        # Serializes token refreshes so a burst of concurrent 401s triggers
        # the callback at most once per token generation (see `_refresh_auth`).
        return asyncio.Lock()

    async def aclose(self) -> None:
        if self._shared_http is None:
            await self._http.aclose()

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        files: Mapping[str, Any] | None = None,
        data: Mapping[str, Any] | None = None,
        revision: str | None = None,
        options: RequestOptions | None = None,
    ) -> RawResponse:
        """Send a request with retries, and return its status, headers and
        decoded body. Raises the `KlaviyoAPIError` subclass for a non-2xx status,
        or `KlaviyoConnectionError`, once retrying is over."""
        response = await self._request(
            method,
            path,
            params=params,
            json=json,
            files=files,
            data=data,
            revision=revision,
            options=options,
        )
        return self._raw(response)

    async def get(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        revision: str | None = None,
    ) -> Any:
        response = await self._request("GET", path, params=params, revision=revision)
        return self._maybe_inline(response.json())

    async def post(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        files: Mapping[str, Any] | None = None,
        data: Mapping[str, Any] | None = None,
        revision: str | None = None,
    ) -> Any:
        response = await self._request(
            "POST",
            path,
            params=params,
            json=json,
            files=files,
            data=data,
            revision=revision,
        )
        return self._decode(response)

    async def patch(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        revision: str | None = None,
    ) -> Any:
        response = await self._request(
            "PATCH", path, params=params, json=json, revision=revision
        )
        return self._decode(response)

    async def put(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        revision: str | None = None,
    ) -> Any:
        response = await self._request(
            "PUT", path, params=params, json=json, revision=revision
        )
        return self._decode(response)

    async def delete(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        revision: str | None = None,
    ) -> Any:
        response = await self._request(
            "DELETE", path, params=params, json=json, revision=revision
        )
        return self._decode(response)

    async def _refresh_auth(self, stale_auth: str | None) -> bool:
        """Fetch a fresh access token via the `refresh_access_token` callback
        and swap it into the `Authorization` header. Returns True if the
        header now holds a refreshed token (whether this call refreshed it or
        a concurrent one already did), False if no callback is configured or
        the callback declined to produce a token.

        `stale_auth` is the `Authorization` value the failed request was sent
        with. The lock serializes refreshes; once inside it we re-check the
        current header against `stale_auth` so a stampede of concurrent 401s
        only invokes the callback once — the losers see the header already
        changed and skip straight to retrying with the new token.
        """
        if self._refresh_access_token is None:
            return False
        auth = self._auth
        async with auth.lock:
            if auth.value != stale_auth:
                # Another request already refreshed while we waited for the
                # lock — retry with the token it installed, no second call.
                return True
            refreshing = _REFRESHING.set(_REFRESHING.get() | {id(auth)})
            try:
                result = self._refresh_access_token()
                if inspect.isawaitable(result):
                    result = await result
            finally:
                _REFRESHING.reset(refreshing)
            return self._install_refreshed(result)

    async def _request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        files: Mapping[str, Any] | None = None,
        data: Mapping[str, Any] | None = None,
        revision: str | None = None,
        options: RequestOptions | None = None,
    ) -> httpx.Response:
        _check_request_options(options)
        params = _with_cursor(params)
        timeout = self._timeout_for(options)
        max_retries = self._max_retries_for(options)
        attempt = 0
        auth_refreshed = False
        while True:
            attempt += 1
            self._check_open(method, path)
            # Capture the auth this attempt is sent with so a concurrent
            # refresh can be detected under the lock in `_refresh_auth`.
            auth_sent = self._auth.value
            headers = self._headers_for(
                json=json, files=files, revision=revision, options=options
            )
            started = time.monotonic()
            try:
                response = await self._http.request(
                    method,
                    path,
                    params=params,
                    json=json,
                    files=files,
                    data=data,
                    headers=headers,
                    timeout=timeout,
                )
            except httpx.TransportError as exc:
                await asyncio.sleep(
                    self._connection_retry_delay(
                        exc,
                        attempt=attempt,
                        files=files,
                        method=method,
                        path=path,
                        max_retries=max_retries,
                    )
                )
                continue
            except httpx.HTTPError as exc:
                raise self._other_http_error(exc, method, path) from exc
            self._log_attempt(method, path, response, started, attempt)
            if 200 <= response.status_code < 300:
                return response
            if self._should_refresh(
                response, auth_refreshed=auth_refreshed, files=files, method=method, path=path
            ):
                auth_refreshed = True
                if await self._refresh_auth(auth_sent):
                    self._log_refreshed(method, path)
                    continue
            await asyncio.sleep(
                self._retry_delay(
                    response,
                    attempt=attempt,
                    files=files,
                    method=method,
                    path=path,
                    max_retries=max_retries,
                )
            )
