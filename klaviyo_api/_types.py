"""Types the hand-written scaffold and the generated surface share.

- `_D`: the type variable the clients and resources are generic over. It is
  `Never` on a client constructed without `dict_responses=True`, so
  `Model | _D` reads as just `Model` to a type checker, and
  `dict[str, Any]` on one constructed with it.
- `RequestOptions`: the per-call `request_options=` every endpoint method
  takes.
- `ClientOptions`: the client constructor's keyword arguments other than
  `dict_responses`, which the generated clients' `__init__` and `options()`
  overloads take as `**kwargs`. `tests/test_client_options.py` checks it
  matches `_ClientBase.__init__`.
- `ResponseInfo` and `RawResponse`: the status and headers of a response.
"""

from __future__ import annotations

import os
import ssl
from dataclasses import dataclass
from typing import Any, Awaitable, Callable, Mapping, Union

import httpx
from typing_extensions import Never, TypedDict, TypeVar

_D = TypeVar("_D", default=Never)

# A user-supplied callback that fetches a fresh OAuth access token. Called
# on a 401 (expired/invalid/revoked token) so long-lived clients can refresh
# in place without being torn down. May be sync or async on the async
# client (the sync client needs a plain function); must return the new
# `access_token` string (falsy return means "couldn't refresh — surface
# the 401").
RefreshAccessToken = Callable[[], Union[str, Awaitable[str]]]


class RequestOptions(TypedDict, total=False):
    """Settings for one call, passed as `request_options=` to any endpoint
    method. Each one overrides the client's setting for that call only; any
    other key raises `TypeError`."""

    timeout: float | None
    """Seconds before the request times out; `None` for no timeout."""
    max_retries: int
    """Retries after a retryable failure (see the README's Retries section)."""
    headers: Mapping[str, str]
    """Extra headers. `Authorization`, `revision` and `accept` are dropped,
    as for the client's `default_headers`."""


class ClientOptions(TypedDict, total=False):
    """`KlaviyoClient(...)` / `AsyncKlaviyoClient(...)` keyword arguments other than
    `dict_responses`. See `_ClientBase.__init__` for what each one does."""

    api_key: str | None
    access_token: str | None
    base_url: str
    revision: str | None
    timeout: float | None
    max_retries: int
    max_delay: float
    inline_includes: bool
    proxy: str | None
    verify: bool | str | os.PathLike[str] | ssl.SSLContext
    cert: str | tuple[str, str] | None
    default_headers: Mapping[str, str] | None
    refresh_access_token: RefreshAccessToken | None
    app_info: str | None


@dataclass(frozen=True)
class ResponseInfo:
    """The HTTP status and headers of the response a model was parsed from,
    available as `model.last_response`."""

    status_code: int
    headers: httpx.Headers


@dataclass(frozen=True)
class RawResponse:
    """A response as `raw_request()` returns it: the status, the headers and
    the decoded body (parsed JSON, or `None` for an empty body)."""

    status_code: int
    headers: httpx.Headers
    body: Any

    @property
    def info(self) -> ResponseInfo:
        return ResponseInfo(self.status_code, self.headers)


__all__ = ["ClientOptions", "RawResponse", "RequestOptions", "ResponseInfo"]
