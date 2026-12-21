"""The sync client, `KlaviyoClient`, end to end against `httpx.MockTransport`.

The resources are generated from the same operations as `AsyncKlaviyoClient`'s,
and the retry, refresh and logging policy is shared (`_TransportBase`), so
these cover the parts with their own sync code: the transport's I/O, the
base client's lifecycle and `options()`, the sync decorators, pagination
and the beta namespace.
"""

from __future__ import annotations

import io
import json
import threading
import warnings
from pathlib import Path
from typing import Any, Callable

import httpx
import pytest
from pydantic import BaseModel

from klaviyo_api import KlaviyoClient, KlaviyoAPIError, KlaviyoBetaWarning

FIXTURE = Path(__file__).parent / "fixtures" / "responses" / "get_account.json"

_PROFILE = {
    "type": "profile",
    "id": "P1",
    "attributes": {"email": "x@y.com", "subscriptions": {}, "predictive_analytics": {}},
    "links": {"self": "https://a.klaviyo.com/api/profiles/P1"},
    "relationships": {},
}


def _client(handler: Callable[[httpx.Request], httpx.Response], **kwargs: Any) -> KlaviyoClient:
    """A `KlaviyoClient` whose transport sends to `handler`, keeping the
    client's auth and revision headers."""
    kwargs.setdefault("max_retries", 0)
    if "access_token" not in kwargs:
        kwargs.setdefault("api_key", "pk_test")
    client = KlaviyoClient(**kwargs)
    _install(client, handler)
    return client


def _install(client: KlaviyoClient, handler: Callable[[httpx.Request], httpx.Response]) -> None:
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )


def _account() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(FIXTURE.read_text())
    return data


# ─── Requests and responses ───────────────────────────────────────────────


def test_get_returns_a_typed_model() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_account())

    with _client(handler) as client:
        result = client.Accounts.get_account("AbC123")
    assert isinstance(result, BaseModel)
    assert result.data.id == "AbC123"  # type: ignore[union-attr]
    request = captured[0]
    assert request.url.path == "/api/accounts/AbC123"
    assert request.headers["authorization"] == "Klaviyo-API-Key pk_test"
    assert request.headers["revision"] == KlaviyoClient.DEFAULT_REVISION
    assert request.headers["accept"] == "application/vnd.api+json"


def test_dict_responses_and_sparse_fields() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_account())

    with _client(handler, dict_responses=True) as client:
        result = client.Accounts.get_account("AbC123", fields_account=["timezone", "locale"])
    assert isinstance(result, dict)
    assert captured[0].url.params["fields[account]"] == "timezone,locale"


def test_sparse_fields_return_a_partial_model() -> None:
    sparse = {"data": {"type": "account", "id": "AbC123", "attributes": {"timezone": "US/Eastern"}},
              "links": {"self": "x"}}
    client = _client(lambda request: httpx.Response(200, json=sparse))
    account = client.Accounts.get_account("AbC123", fields_account=["timezone"])
    assert account.data.attributes.timezone == "US/Eastern"
    client.close()


def test_request_body_is_serialized_as_json_api() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(204)

    body = {"data": {"type": "event", "attributes": {"properties": {}, "metric": {}, "profile": {}}}}
    with _client(handler) as client:
        assert client.Events.create_event(body=body) is None
    request = captured[0]
    assert request.method == "POST"
    assert request.headers["content-type"] == "application/vnd.api+json"
    assert json.loads(request.content) == body


def test_error_response_raises() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"errors": [{"detail": "not found"}]})

    with _client(handler) as client, pytest.raises(KlaviyoAPIError) as excinfo:
        client.Accounts.get_account("nope")
    assert excinfo.value.status == 404
    assert excinfo.value.body == {"errors": [{"detail": "not found"}]}


def test_multipart_upload_sends_the_file() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json={"data": None})

    with _client(handler) as client:
        client.Images.upload_image_from_file(file=io.BytesIO(b"\x89PNG-bytes"), name="logo")
    request = captured[0]
    assert (request.headers.get("content-type") or "").startswith("multipart/form-data")
    assert b"\x89PNG-bytes" in request.content


# ─── Retries and token refresh ────────────────────────────────────────────


def test_retries_then_succeeds() -> None:
    responses = iter([
        httpx.Response(429, headers={"retry-after": "0"}, json={"err": "throttled"}),
        httpx.Response(503, json={"err": "down"}),
        httpx.Response(200, json={"data": []}),
    ])
    client = _client(lambda request: next(responses), max_retries=3, dict_responses=True)
    client._transport._sleep_for = lambda *_args: 0.0  # type: ignore[method-assign]
    assert client.Accounts.get_accounts() == {"data": []}
    client.close()


def test_gives_up_after_max_retries() -> None:
    calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(503, json={"err": "down"})

    client = _client(handler, max_retries=2, dict_responses=True)
    client._transport._sleep_for = lambda *_args: 0.0  # type: ignore[method-assign]
    with pytest.raises(KlaviyoAPIError) as excinfo:
        client.Accounts.get_accounts()
    assert excinfo.value.status == 503
    assert calls == 3
    client.close()


def test_retry_rewinds_an_uploaded_file() -> None:
    bodies: list[bytes] = []

    def handler(request: httpx.Request) -> httpx.Response:
        bodies.append(request.read())
        if len(bodies) == 1:
            # 429, not 503: a POST is only retried on statuses that mean
            # the request wasn't processed.
            return httpx.Response(429, json={"err": "slow down"})
        return httpx.Response(200, json={"data": None})

    client = _client(handler, max_retries=1)
    client._transport._sleep_for = lambda *_args: 0.0  # type: ignore[method-assign]
    client.Images.upload_image_from_file(file=io.BytesIO(b"PNG-bytes"), name="logo")
    assert len(bodies) == 2
    assert b"PNG-bytes" in bodies[1]
    client.close()


def test_401_refreshes_the_token_and_retries() -> None:
    seen: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.headers.get("authorization"))
        if len(seen) == 1:
            return httpx.Response(401, json={"err": "expired"})
        return httpx.Response(200, json={"data": []})

    client = _client(
        handler, access_token="stale", dict_responses=True, refresh_access_token=lambda: "fresh"
    )
    assert client.Accounts.get_accounts() == {"data": []}
    assert seen == ["Bearer stale", "Bearer fresh"]
    client.close()


def test_concurrent_401s_refresh_once() -> None:
    """Threads sharing the client coalesce their refreshes under the lock."""
    refreshes = 0
    barrier = threading.Barrier(4)

    def refresh() -> str:
        nonlocal refreshes
        refreshes += 1
        return "fresh"

    def handler(request: httpx.Request) -> httpx.Response:
        if request.headers.get("authorization") == "Bearer stale":
            return httpx.Response(401, json={"err": "expired"})
        return httpx.Response(200, json={"data": []})

    client = _client(handler, access_token="stale", dict_responses=True, refresh_access_token=refresh)
    # Every thread sends with the stale token before any refresh happens.
    send = client._transport._http.request

    def gated_request(*args: Any, **kwargs: Any) -> httpx.Response:
        stale = client._transport._headers.get("authorization") == "Bearer stale"
        response = send(*args, **kwargs)
        if stale and response.status_code == 401:
            barrier.wait(timeout=5)
        return response

    client._transport._http.request = gated_request  # type: ignore[method-assign]
    results: list[Any] = []
    threads = [
        threading.Thread(target=lambda: results.append(client.Accounts.get_accounts()))
        for _ in range(4)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=10)
    assert results == [{"data": []}] * 4
    assert refreshes == 1
    client.close()


def test_async_refresh_callback_is_rejected() -> None:
    async def refresh() -> str:
        return "fresh"

    client = _client(
        lambda request: httpx.Response(401, json={"err": "expired"}),
        access_token="stale",
        refresh_access_token=refresh,
    )
    with warnings.catch_warnings():
        warnings.simplefilter("error")  # a never-awaited coroutine would warn
        with pytest.raises(TypeError, match="AsyncKlaviyoClient"):
            client.Accounts.get_accounts()
    client.close()


# ─── Pagination ───────────────────────────────────────────────────────────


def test_iter_threads_the_cursor_and_stops() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        links: dict[str, str] = {"self": "https://a.klaviyo.com/api/profiles"}
        if request.url.params.get("page[cursor]") is None:
            links["next"] = "https://a.klaviyo.com/api/profiles?page[cursor]=cur2"
        return httpx.Response(200, json={"data": [_PROFILE], "links": links})

    with _client(handler) as client:
        pages = list(client.Profiles.iter_profiles(page_size=10))
    assert len(pages) == 2
    assert all(isinstance(page, BaseModel) for page in pages)
    assert captured[1].url.params["page[cursor]"] == "cur2"
    assert captured[1].url.params["page[size]"] == "10"


# ─── Lifecycle and options() ──────────────────────────────────────────────


def test_context_manager_closes_the_transport() -> None:
    client = _client(lambda request: httpx.Response(200, json={"data": []}))
    with client:
        pass
    assert client._transport._http.is_closed


def test_options_scopes_overrides_and_closes() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=_account())

    client = _client(handler)
    with client.options(dict_responses=True, default_headers={"x-trace": "1"}) as scoped:
        assert type(scoped) is KlaviyoClient
        _install(scoped, handler)
        assert isinstance(scoped.Accounts.get_account("AbC123"), dict)
    # The scoped client shares the parent's pool, which stays open.
    assert not client._transport._http.is_closed
    assert seen[0].headers["x-trace"] == "1"
    # The parent is unchanged.
    assert isinstance(client.Accounts.get_account("AbC123"), BaseModel)
    client.close()


def test_options_rejects_unknown_names() -> None:
    client = KlaviyoClient(api_key="pk_x")
    with pytest.raises(TypeError, match="timout"):
        with client.options(timout=10):
            pass
    client.close()


# ─── Beta and deprecated aliases ──────────────────────────────────────────


def test_beta_warns_once_and_sends_the_pre_revision() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json={"data": []})

    client = _client(handler, dict_responses=True)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        applications = client.beta.Applications
        assert client.beta.Applications is applications
    assert sum(issubclass(w.category, KlaviyoBetaWarning) for w in caught) == 1
    applications.get_applications()
    assert captured[0].headers["revision"].endswith(".pre")
    client.close()


def test_deprecated_alias_warns_and_forwards() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(204)

    body = {"data": {"type": "campaign-send-job", "id": "JOB1", "attributes": {"action": "cancel"}}}
    client = _client(handler)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        client.Campaigns.update_campaign_send_job("JOB1", body=body)
    deprecations = [w for w in caught if issubclass(w.category, DeprecationWarning)]
    assert len(deprecations) == 1
    assert "cancel_campaign_send" in str(deprecations[0].message)
    assert deprecations[0].filename == __file__  # points at the caller
    assert captured[0].method == "PATCH"
    client.close()
