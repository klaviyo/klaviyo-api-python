"""HTTP transport for the sync client (`KlaviyoClient`).

The same as `_transport._Transport` with blocking I/O: an `httpx.Client`,
`time.sleep` between retries and a `threading.Lock` around token refreshes.
Headers, auth, the retry and refresh decisions and logging all come from
`_transport._TransportBase`, so both clients behave identically.
"""

from __future__ import annotations

import inspect
import threading
import time
from typing import Any, Mapping

import httpx

from ._transport import _REFRESHING, _check_request_options, _TransportBase, _with_cursor
from ._types import RawResponse, RequestOptions


class _SyncTransport(_TransportBase):
    """Owns the httpx.Client and the sync request/retry plumbing."""

    _CLIENT = "sync"

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._http = self._shared_http or httpx.Client(**self._http_kwargs)

    @staticmethod
    def _new_lock() -> threading.Lock:
        # Serializes token refreshes across threads sharing the client, so a
        # burst of 401s triggers the callback at most once per token
        # generation (see `_refresh_auth`).
        return threading.Lock()

    def close(self) -> None:
        if self._shared_http is None:
            self._http.close()

    def request(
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
        response = self._request(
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

    def get(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        revision: str | None = None,
    ) -> Any:
        response = self._request("GET", path, params=params, revision=revision)
        return self._maybe_inline(response.json())

    def post(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        files: Mapping[str, Any] | None = None,
        data: Mapping[str, Any] | None = None,
        revision: str | None = None,
    ) -> Any:
        response = self._request(
            "POST",
            path,
            params=params,
            json=json,
            files=files,
            data=data,
            revision=revision,
        )
        return self._decode(response)

    def patch(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        revision: str | None = None,
    ) -> Any:
        response = self._request(
            "PATCH", path, params=params, json=json, revision=revision
        )
        return self._decode(response)

    def put(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        revision: str | None = None,
    ) -> Any:
        response = self._request(
            "PUT", path, params=params, json=json, revision=revision
        )
        return self._decode(response)

    def delete(
        self,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        revision: str | None = None,
    ) -> Any:
        response = self._request(
            "DELETE", path, params=params, json=json, revision=revision
        )
        return self._decode(response)

    def _refresh_auth(self, stale_auth: str | None) -> bool:
        """Fetch a fresh access token via the `refresh_access_token` callback
        and swap it into the `Authorization` header. Same contract as
        `_Transport._refresh_auth`, except the callback must be a plain
        function: the sync client can't await a coroutine.
        """
        if self._refresh_access_token is None:
            return False
        auth = self._auth
        with auth.lock:
            if auth.value != stale_auth:
                # Another thread already refreshed while we waited for the
                # lock — retry with the token it installed, no second call.
                return True
            refreshing = _REFRESHING.set(_REFRESHING.get() | {id(auth)})
            try:
                result = self._refresh_access_token()
            finally:
                _REFRESHING.reset(refreshing)
            if inspect.isawaitable(result):
                close = getattr(result, "close", None)
                if close is not None:
                    close()  # don't leave a never-awaited coroutine behind
                raise TypeError(
                    "refresh_access_token returned an awaitable, but KlaviyoClient is "
                    "the sync client: pass a plain function, or use AsyncKlaviyoClient."
                )
            return self._install_refreshed(result)

    def _request(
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
                response = self._http.request(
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
                time.sleep(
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
                if self._refresh_auth(auth_sent):
                    self._log_refreshed(method, path)
                    continue
            time.sleep(
                self._retry_delay(
                    response,
                    attempt=attempt,
                    files=files,
                    method=method,
                    path=path,
                    max_retries=max_retries,
                )
            )
