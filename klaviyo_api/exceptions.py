"""The SDK's exceptions.

    KlaviyoError                        every error the SDK raises at request time
    ├── KlaviyoAPIError                 the API returned a status other than 2xx
    │   ├── BadRequestError             400, and any other 4xx without its own class
    │   ├── AuthenticationError         401
    │   ├── PermissionDeniedError       403
    │   ├── NotFoundError               404
    │   ├── ConflictError               409
    │   ├── RateLimitError              429
    │   └── ServerError                 5xx
    ├── KlaviyoConnectionError          no usable response: the connection failed or
    │                                   timed out, the body couldn't be decoded, or
    │                                   the client is closed
    ├── KlaviyoResponseValidationError  a successful response didn't match its model
    └── KlaviyoAuthError (a ValueError) unusable credentials: passed to the
                                        constructor, or returned by
                                        `refresh_access_token`

A redirect (3xx) raises `KlaviyoAPIError` itself: the SDK doesn't follow
redirects, and one usually means `base_url` is wrong.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

import httpx


class KlaviyoError(Exception):
    """Base class of every error the SDK raises at request time."""


@dataclass(frozen=True)
class ErrorDetail:
    """One entry of a JSON:API error response's `errors` array."""

    id: str | None = None
    status: int | None = None
    code: str | None = None
    title: str | None = None
    detail: str | None = None
    source: Mapping[str, Any] = field(default_factory=dict)
    meta: Mapping[str, Any] = field(default_factory=dict)
    """Extra details the API gave for this error, such as the existing
    profile's ID in a 409 `duplicate_profile` error (`meta["duplicate_profile_id"]`)."""

    @property
    def pointer(self) -> str | None:
        """`source.pointer`: the JSON Pointer to the request field at fault,
        e.g. `/data/attributes/email`."""
        value = self.source.get("pointer")
        return value if isinstance(value, str) else None

    @property
    def parameter(self) -> str | None:
        """`source.parameter`: the query parameter at fault."""
        value = self.source.get("parameter")
        return value if isinstance(value, str) else None

    @classmethod
    def from_json(cls, raw: Mapping[str, Any]) -> ErrorDetail:
        status = raw.get("status")
        try:
            status_int = int(status) if status is not None else None
        except (TypeError, ValueError):
            status_int = None
        source = raw.get("source")
        meta = raw.get("meta")

        def _str(key: str) -> str | None:
            value = raw.get(key)
            return value if isinstance(value, str) else None

        return cls(
            id=_str("id"),
            status=status_int,
            code=_str("code"),
            title=_str("title"),
            detail=_str("detail"),
            source=source if isinstance(source, Mapping) else {},
            meta=meta if isinstance(meta, Mapping) else {},
        )


def _parse_errors(body: object) -> tuple[ErrorDetail, ...]:
    if not isinstance(body, Mapping):
        return ()
    errors = body.get("errors")
    if not isinstance(errors, list):
        return ()
    return tuple(ErrorDetail.from_json(e) for e in errors if isinstance(e, Mapping))


class KlaviyoAPIError(KlaviyoError):
    """Raised on a response from the Klaviyo API with a status other than
    2xx, after any retries. 4xx and 5xx statuses have subclasses (see the
    module docstring); a redirect raises this class itself. Catch it to
    handle them all.

    Attributes:
        status: The HTTP status code.
        body: The parsed JSON body, or the raw text when it isn't JSON.
        headers: The response headers.
        errors: The JSON:API `errors` array, parsed into `ErrorDetail`s.
            Empty when the body has none.
    """

    def __init__(
        self,
        status: int,
        body: object,
        headers: httpx.Headers | Mapping[str, str] | None = None,
    ) -> None:
        self.status = status
        self.body = body
        self.headers = httpx.Headers(headers or {})
        self.errors = _parse_errors(body)
        location = self.headers.get("location")
        if 300 <= status < 400:
            where = f" to {location}" if location else ""
            super().__init__(
                f"Klaviyo API error {status}: redirected{where}. The SDK doesn't follow "
                "redirects: check base_url"
            )
        else:
            super().__init__(f"Klaviyo API error {status}: {body}")


class BadRequestError(KlaviyoAPIError):
    """400, or any other 4xx that has no class of its own."""


class AuthenticationError(KlaviyoAPIError):
    """401: the API key or access token is missing, invalid or expired."""


class PermissionDeniedError(KlaviyoAPIError):
    """403: the credentials lack a scope the endpoint needs."""


class NotFoundError(KlaviyoAPIError):
    """404."""


class ConflictError(KlaviyoAPIError):
    """409."""


class RateLimitError(KlaviyoAPIError):
    """429, after any retries."""

    @property
    def retry_after(self) -> float | None:
        """Seconds the server asked the client to wait, from the
        `Retry-After` header, or `None` when it sent none."""
        from ._transport import _parse_retry_after

        return _parse_retry_after(self.headers.get("retry-after"))


class ServerError(KlaviyoAPIError):
    """5xx, after any retries."""


_BY_STATUS: dict[int, type[KlaviyoAPIError]] = {
    400: BadRequestError,
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    429: RateLimitError,
}


def error_for_status(
    status: int,
    body: object,
    headers: httpx.Headers | Mapping[str, str] | None = None,
) -> KlaviyoAPIError:
    """The `KlaviyoAPIError` subclass instance for an HTTP status:
    `KlaviyoAPIError` itself for one below 400, such as a redirect."""
    cls = _BY_STATUS.get(status)
    if cls is None:
        if status < 400:
            cls = KlaviyoAPIError
        else:
            cls = ServerError if status >= 500 else BadRequestError
    return cls(status, body, headers)


class KlaviyoConnectionError(KlaviyoError):
    """Raised when there was no usable response, after any retries: the
    connection couldn't be made, the request timed out, or the body couldn't
    be decoded. Also raised for a call on a closed client. The httpx
    exception, when there is one, is the `__cause__`."""


class KlaviyoResponseValidationError(KlaviyoError):
    """Raised when a successful response doesn't match the model the SDK
    expected, for example because it lacks a field the schema marks
    required. The request itself succeeded: for a write, the change was made.

    Attributes:
        model: The name of the model the body didn't match.
        status: The HTTP status code of the (successful) response.
        body: The parsed response body, so nothing in it is lost.
        headers: The response headers.

    The pydantic `ValidationError`, when there is one, is the `__cause__`.
    """

    def __init__(
        self,
        model: str,
        status: int,
        body: object,
        headers: httpx.Headers | Mapping[str, str] | None = None,
        detail: str = "",
    ) -> None:
        self.model = model
        self.status = status
        self.body = body
        self.headers = httpx.Headers(headers or {})
        message = f"the {status} response didn't match {model}"
        super().__init__(f"{message}: {detail}" if detail else message)


class KlaviyoAuthError(KlaviyoError, ValueError):
    """Raised when credentials are unusable: missing, empty, both an API key
    and an access token, or containing whitespace or control characters
    (surrounding whitespace is removed first). Raised at construction, or
    during a request for a token `refresh_access_token` returned. The
    message never includes the credential."""


class KlaviyoBetaWarning(UserWarning):
    """Emitted the first time a client reads each beta resource, such as
    `client.beta.Forms`.

    Beta endpoints ride a `.pre` revision header and may change or
    disappear without the standard deprecation window. See:
    https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions
    """


class KlaviyoDeprecationWarning(DeprecationWarning):
    """Emitted when code gets the bundled legacy SDK from `klaviyo_api`:
    `KlaviyoAPI` or `openapi_client`.

    The legacy SDK (version 25.0.0) calls API revision 2026-10-15, which
    retires in October 2028, and it will be removed from this package then.
    Move to `KlaviyoClient`; see MIGRATING.md. To silence the warning
    until then:

        warnings.simplefilter("ignore", klaviyo_api.KlaviyoDeprecationWarning)
    """


__all__ = [
    "AuthenticationError",
    "BadRequestError",
    "ConflictError",
    "ErrorDetail",
    "KlaviyoAPIError",
    "KlaviyoAuthError",
    "KlaviyoBetaWarning",
    "KlaviyoConnectionError",
    "KlaviyoDeprecationWarning",
    "KlaviyoError",
    "KlaviyoResponseValidationError",
    "NotFoundError",
    "PermissionDeniedError",
    "RateLimitError",
    "ServerError",
    "error_for_status",
]
