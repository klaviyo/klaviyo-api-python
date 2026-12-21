"""Hand-written bases for the generated `KlaviyoClient` and `AsyncKlaviyoClient`.

`klaviyo_api/client.py` is generated: each client there pins
`DEFAULT_REVISION`, lists its stable resources in `_RESOURCES`, implements
`_attach_resources()` and overloads `__init__` and `options()` so
`dict_responses` sets its type (see `_types._D`). Construction, auth,
`options()` validation and loading resources live in `_ClientBase`, shared
by both clients; `AsyncBaseKlaviyoClient` (here) and
`_sync_base_client.BaseKlaviyoClient` add the transport and its lifecycle.

Resources load on first use: `client.Profiles` imports
`klaviyo_api.apis.profiles` (and its models) the first time it's read, so
`import klaviyo_api` doesn't pay for the thousands of model classes a
program never touches.
"""

from __future__ import annotations

import importlib
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, AsyncIterator, ClassVar, Generic, Mapping

from typing_extensions import Self

from ._transport import (
    DEFAULT_BASE_URL,
    DEFAULT_MAX_DELAY_S,
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT_S,
    CertTypes,
    VerifyTypes,
    _Transport,
)
from ._types import _D, RawResponse, RefreshAccessToken, RequestOptions

# Constructor arguments that configure the connection pool itself. A scoped
# client from `options()` that leaves these alone shares its parent's pool.
_POOL_ARGS = ("base_url", "proxy", "verify", "cert")
# Constructor arguments that set the credentials. A scoped client that
# leaves these alone shares its parent's `Authorization` and token refreshes.
_AUTH_ARGS = ("api_key", "access_token", "refresh_access_token")


class _ClientBase(Generic[_D]):
    """Shared constructor for both clients. Not meant to be instantiated
    directly — use `klaviyo_api.KlaviyoClient` or `klaviyo_api.AsyncKlaviyoClient`."""

    # Revision the subclass's resources and models were generated against;
    # set by the generated subclass.
    DEFAULT_REVISION: ClassVar[str]

    # `{attribute: (module, class)}` for the stable resources, loaded on
    # first use by `__getattr__`. Set by the generated subclass.
    _RESOURCES: ClassVar[Mapping[str, tuple[str, str]]] = {}

    def __init__(
        self,
        *,
        api_key: str | None = None,
        access_token: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        revision: str | None = None,
        timeout: float | None = DEFAULT_TIMEOUT_S,
        max_retries: int = DEFAULT_MAX_RETRIES,
        max_delay: float = DEFAULT_MAX_DELAY_S,
        dict_responses: bool = False,
        inline_includes: bool = False,
        proxy: str | None = None,
        verify: VerifyTypes = True,
        cert: CertTypes | None = None,
        default_headers: Mapping[str, str] | None = None,
        refresh_access_token: RefreshAccessToken | None = None,
        app_info: str | None = None,
        _http_client: Any = None,
        _auth: Any = None,
    ) -> None:
        """
        Args:
            api_key:
                Klaviyo private API key (`pk_…`). Sent as
                `Authorization: Klaviyo-API-Key <key>`. Mutually exclusive
                with `access_token`; exactly one is required. Surrounding
                whitespace (such as a trailing newline) is removed.
            access_token:
                OAuth bearer token. Sent as `Authorization: Bearer <token>`.
                Mutually exclusive with `api_key`.
            base_url:
                API host. Default `https://a.klaviyo.com`. Override it to
                go through a proxy or reach a test server. It must be
                `https://`, except for `localhost`.
            revision:
                Klaviyo API revision header sent on every stable request.
                Defaults to the class's `DEFAULT_REVISION` — the revision
                this client's resources and models were generated against.
                Beta calls always send the `.pre` revision their models
                were generated against, whatever this is. *Changing this is
                rarely correct:* the response shapes the SDK validates
                against come from the generation-time revision. Calling a
                *newer* revision can return payloads the typed models
                don't accept; calling an *older* revision can omit fields
                the models require.
            timeout:
                Per-request timeout in seconds. Default: none, as in the
                legacy SDK, since some endpoints take minutes. Override one
                call with `request_options={"timeout": ...}` (`None` there
                turns it off for that call).
            max_retries:
                Number of additional attempts after a retryable failure.
                Total attempts allowed is `max_retries + 1`. Default 3. See
                the README's "Transport configuration" section for what's
                retried on which methods.
            max_delay:
                Cap on the per-retry backoff sleep in seconds. A
                `Retry-After` from the server is waited out however long it
                is, as in the legacy SDK. Default 60s.
            dict_responses:
                When True, every endpoint method returns the raw response
                body as a `dict` instead of a typed pydantic model. (A
                sparse-fields call, `fields_*`, returns a partial model
                without it.) Default False.
            inline_includes:
                When True, denormalize JSON:API `?include=...` responses
                by moving each resource from the top-level `included`
                array into the `relationships.<name>.data` slot(s) it's
                referenced from, then drop `included` from the payload.
                Single-pass — inlined resources keep their own
                `relationships` blocks unchanged (no transitive walk).
                Works with both `dict_responses=False` (typed) and
                `dict_responses=True` (raw dict): typed relationship-data
                fields in compound-doc responses are unions of
                `<X>ResourceIdentifier | <X>ResponseResource`, so
                pydantic accepts both the bare-identifier and the
                inlined-resource shapes. Default False.
            proxy:
                HTTP/HTTPS proxy URL passed to the httpx client
                (`httpx.Client` or `httpx.AsyncClient`, `proxy=…`).
            verify:
                TLS verification. `True` (default) verifies against the
                usual CA bundle; pass a path to a custom CA bundle (a file
                or a directory), an `ssl.SSLContext`, or `False` to disable
                verification (don't, except in tests).
            cert:
                Client certificate for mutual TLS. Either a path to a single
                PEM file, or a `(cert, key)` tuple of paths. It's used by
                this client only. With an `ssl.SSLContext` as `verify`, load
                the certificate into the context instead.
            default_headers:
                Extra headers added to every request. Cannot override
                `Authorization`, `revision`, or `accept` — those collisions
                are dropped case-insensitively to keep the validated auth
                and revision intact. A `User-Agent` here replaces the SDK's;
                to identify your integration, prefer `app_info`.
            refresh_access_token:
                Optional callback invoked when a request returns `401`
                (an expired, invalid, or revoked OAuth token), letting a
                long-lived client refresh the token in place instead of
                being rebuilt. Takes no arguments and returns the new
                `access_token` string. On `AsyncKlaviyoClient` it may be a
                plain function or an async coroutine function (both are
                awaited correctly); `KlaviyoClient` needs a plain function.
                The returned token is installed as `Authorization: Bearer
                <token>` and the failed request is retried once — if it
                still `401`s the credentials are genuinely bad and the
                error surfaces normally.
                Concurrent 401s are coalesced so the callback fires at most
                once per refresh, across this client and the scoped clients
                its `options()` makes. A falsy return means "couldn't
                refresh" and the original 401 is raised. A request the
                callback makes on this client doesn't refresh again: its
                401 is raised. Most useful with
                `access_token=` auth, though the returned token is always
                sent as a bearer token regardless of how the client was
                first authenticated.
            app_info:
                Identifies your integration to Klaviyo, e.g.
                `"MyPlugin/1.2.3"` or `"MyPlugin/1.2.3 (+https://example.com)"`.
                Appended to the SDK's `User-Agent`
                (`klaviyo-api-python/<version> (sync|async) python/<version>
                httpx/<version>`).
        """
        if revision is None:
            revision = self.DEFAULT_REVISION
        # Save the constructor inputs so `options()` can re-derive a scoped
        # client with overrides applied — otherwise a clone would have to
        # introspect the transport, and not every public knob round-trips
        # through the transport (e.g. dict_responses lives on the client).
        self._init_kwargs: dict[str, Any] = {
            "api_key": api_key,
            "access_token": access_token,
            "base_url": base_url,
            "revision": revision,
            "timeout": timeout,
            "max_retries": max_retries,
            "max_delay": max_delay,
            "dict_responses": dict_responses,
            "inline_includes": inline_includes,
            "proxy": proxy,
            "verify": verify,
            "cert": cert,
            "default_headers": default_headers,
            "refresh_access_token": refresh_access_token,
            "app_info": app_info,
        }
        self._connect(
            api_key=api_key,
            access_token=access_token,
            base_url=base_url,
            revision=revision,
            timeout=timeout,
            max_retries=max_retries,
            max_delay=max_delay,
            inline_includes=inline_includes,
            proxy=proxy,
            verify=verify,
            cert=cert,
            default_headers=default_headers,
            refresh_access_token=refresh_access_token,
            app_info=app_info,
            http_client=_http_client,
            auth=_auth,
        )
        self._return_dict = dict_responses
        self._attach_resources()

    def _connect(self, **transport_kwargs: Any) -> None:
        """Create `self._transport`. Implemented by each client's base."""
        raise NotImplementedError

    def _attach_resources(self) -> None:
        """Attach the `self.beta` namespace. Implemented by each generated
        client. (The stable resources load on first use; see
        `__getattr__`.)"""
        raise NotImplementedError

    # Only at runtime: to a type checker the resources are the generated
    # client's annotations, so a misspelled attribute is still an error.
    if not TYPE_CHECKING:

        def __getattr__(self, name: str) -> Any:
            # Python calls this only when normal lookup fails: the first
            # read of each resource. Private names never load anything, so
            # a half-built client (no `_transport` yet) fails normally.
            where = type(self)._RESOURCES.get(name) if not name.startswith("_") else None
            if where is None:
                raise AttributeError(f"{type(self).__name__!r} object has no attribute {name!r}")
            module, cls = where
            resource = getattr(importlib.import_module(module), cls)(
                self._transport, return_dict=self._return_dict
            )
            # Cached on the instance, so later reads skip `__getattr__`.
            self.__dict__[name] = resource
            return resource

    def __dir__(self) -> list[str]:
        return sorted({*super().__dir__(), *type(self)._RESOURCES})

    def _scoped(self, overrides: dict[str, Any]) -> Self:
        """A fresh client of the same class with `overrides` applied to
        this one's constructor arguments, for `options()`. It shares this
        client's connection pool unless an override changes the pool
        itself (`base_url`, `proxy`, `verify`, `cert`), and its current
        `Authorization` and token refreshes unless an override changes the
        credentials (`api_key`, `access_token`, `refresh_access_token`)."""
        valid_keys = set(self._init_kwargs.keys())
        invalid = set(overrides) - valid_keys
        if invalid:
            raise TypeError(
                f"options() got unexpected keyword arguments: {sorted(invalid)}. "
                f"Accepted: {sorted(valid_keys)}"
            )
        merged = {**self._init_kwargs, **overrides}
        same_pool = all(merged[k] == self._init_kwargs[k] for k in _POOL_ARGS)
        same_auth = all(merged[k] == self._init_kwargs[k] for k in _AUTH_ARGS)
        transport = self._transport  # type: ignore[attr-defined]
        return type(self)(
            **merged,
            _http_client=transport._http if same_pool else None,
            _auth=transport._auth if same_auth else None,
        )


class AsyncBaseKlaviyoClient(_ClientBase[_D]):
    """Base of the generated `AsyncKlaviyoClient`: the async transport and its
    lifecycle."""

    _transport: _Transport

    def _connect(self, **transport_kwargs: Any) -> None:
        self._transport = _Transport(**transport_kwargs)

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self._transport.aclose()

    async def aclose(self) -> None:
        await self._transport.aclose()

    async def raw_request(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        files: Mapping[str, Any] | None = None,
        data: Mapping[str, Any] | None = None,
        revision: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> RawResponse:
        """Send a request to any path, for an endpoint the SDK doesn't have
        a method for yet. Auth, the revision header, retries and logging
        work as for any other call, and so does `inline_includes`.

            resp = await client.raw_request("GET", "/api/new-thing", params={"page[size]": 5})
            resp.status_code, resp.headers, resp.body

        `path` is a path such as `/api/accounts`, or a full URL on the
        client's `base_url` (such as a `links.next`); a URL on another host
        raises `ValueError`, since it would get your credentials. `json` is
        sent as is, as `application/vnd.api+json`. `revision` overrides the
        client's for this request (a beta endpoint needs `"<revision>.pre"`).
        Raises the `KlaviyoAPIError` subclass for a status other than 2xx,
        as other calls do.
        """
        self._transport._check_raw_path(path)
        return await self._transport.request(
            method.upper(),
            path,
            params=params,
            json=json,
            files=files,
            data=data,
            revision=revision,
            options=request_options,
        )

    @asynccontextmanager
    async def options(self, **overrides: Any) -> AsyncIterator[Self]:
        """Async context manager yielding a scoped client with overrides
        applied. Useful for one-off changes — e.g. a timeout for calls that
        shouldn't hang, raw dict responses for a block of calls — without
        mutating the long-lived client or instantiating a fresh one.

            async with AsyncKlaviyoClient(api_key="pk_xxx") as client:
                # default config
                await client.Profiles.get_profile(pid)

                # raw dicts + 60s timeout for this block only
                async with client.options(dict_responses=True, timeout=60.0) as scoped:
                    raw = await scoped.Profiles.get_profile(
                        pid, fields_profile=["email"]
                    )
                    await scoped.Lists.get_lists()  # same overrides

                # back to defaults
                await client.Profiles.get_profile(pid)

        Accepted keyword args are exactly the `AsyncKlaviyoClient(...)`
        constructor kwargs — pass an unknown name and `TypeError` is raised
        before any I/O happens. Overrides not specified inherit from the
        parent client's construction-time values; auth (`api_key` /
        `access_token`) also inherits unless you explicitly override.

        The scoped client shares this client's connection pool, unless an
        override changes the pool itself (`base_url`, `proxy`, `verify` or
        `cert`): then it has its own, closed when the block exits. For a
        single call, `request_options=` on the method is lighter still.
        """
        scoped = self._scoped(overrides)
        try:
            yield scoped
        finally:
            await scoped.aclose()


__all__ = ["AsyncBaseKlaviyoClient"]
