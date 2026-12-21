"""Hand-written base for the generated sync `KlaviyoClient`.

The constructor and `options()` validation are `_base_client._ClientBase`'s,
shared with `AsyncKlaviyoClient`. This adds the sync transport and its
lifecycle: `with`, `close()`, `raw_request()` and a `with`-block `options()`.
"""

from __future__ import annotations

from contextlib import contextmanager
from typing import Any, Iterator, Mapping

from typing_extensions import Self

from ._base_client import _ClientBase
from ._sync_transport import _SyncTransport
from ._types import _D, RawResponse, RequestOptions


class BaseKlaviyoClient(_ClientBase[_D]):
    """Base of the generated sync `KlaviyoClient`: the sync transport and its
    lifecycle."""

    _transport: _SyncTransport

    def _connect(self, **transport_kwargs: Any) -> None:
        self._transport = _SyncTransport(**transport_kwargs)

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *exc: object) -> None:
        self._transport.close()

    def close(self) -> None:
        self._transport.close()

    def raw_request(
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
        a method for yet. See `AsyncKlaviyoClient.raw_request`.

            resp = client.raw_request("GET", "/api/new-thing", params={"page[size]": 5})
            resp.status_code, resp.headers, resp.body
        """
        self._transport._check_raw_path(path)
        return self._transport.request(
            method.upper(),
            path,
            params=params,
            json=json,
            files=files,
            data=data,
            revision=revision,
            options=request_options,
        )

    @contextmanager
    def options(self, **overrides: Any) -> Iterator[Self]:
        """Context manager yielding a scoped client with overrides applied,
        for one-off changes such as a timeout or raw dict responses,
        without changing the long-lived client.

            with KlaviyoClient(api_key="pk_xxx") as client:
                with client.options(dict_responses=True, timeout=60.0) as scoped:
                    raw = scoped.Profiles.get_profile(pid)

        Accepts exactly the `KlaviyoClient(...)` constructor kwargs and raises
        `TypeError` for any other name before any I/O. Unspecified options,
        auth included, inherit from this client. The scoped client shares
        this client's connection pool unless an override changes the pool
        itself (`base_url`, `proxy`, `verify` or `cert`). For a single call,
        `request_options=` on the method is lighter still.
        """
        scoped = self._scoped(overrides)
        try:
            yield scoped
        finally:
            scoped.close()


__all__ = ["BaseKlaviyoClient"]
