"""Responses (models, `last_response`, open enums, extra fields, item
iterators) and the errors the SDK raises."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

import httpx
import pytest
from pydantic import ValidationError

from klaviyo_api import (
    AsyncKlaviyoClient,
    AuthenticationError,
    BadRequestError,
    ConflictError,
    KlaviyoClient,
    KlaviyoAPIError,
    KlaviyoConnectionError,
    KlaviyoResponseValidationError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ServerError,
)
from klaviyo_api.apis.profiles.models import (
    BulkProfileSuppressionsCreateJobResponseStatus,
    ProfileCreateQueryAttributes,
    PushTokenCreateQueryPlatform,
)

FIXTURE = Path(__file__).parent / "fixtures" / "responses" / "get_account.json"
Handler = Callable[[httpx.Request], httpx.Response]


def _account() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(FIXTURE.read_text())
    return data


def _client(handler: Handler, **kwargs: Any) -> KlaviyoClient:
    kwargs.setdefault("max_retries", 0)
    client = KlaviyoClient(api_key="pk_test", **kwargs)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    return client


def _no_sleep(client: KlaviyoClient) -> None:
    client._transport._sleep_for = lambda *_a: 0.0  # type: ignore[method-assign]


# ─── Responses ────────────────────────────────────────────────────────────


def test_last_response_carries_status_and_headers() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=_account(), headers={"RateLimit-Remaining": "9"})

    with _client(handler) as client:
        account = client.Accounts.get_account("AbC123")
    assert account.last_response is not None
    assert account.last_response.status_code == 200
    assert account.last_response.headers["ratelimit-remaining"] == "9"


def test_response_models_keep_fields_the_api_adds() -> None:
    body = _account()
    body["data"]["attributes"]["brand_new_field"] = {"x": 1}

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=body)

    with _client(handler) as client:
        account = client.Accounts.get_account("AbC123")
    assert account.data.attributes.model_extra == {"brand_new_field": {"x": 1}}


def test_a_response_that_doesnt_match_its_model_raises_with_the_body() -> None:
    body = {"data": {"type": "account", "id": "AbC123", "attributes": "not an object"}}

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=body)

    with _client(handler) as client, pytest.raises(KlaviyoResponseValidationError) as info:
        client.Accounts.get_account("AbC123")
    assert info.value.status == 200
    assert info.value.body == body
    assert info.value.model == "GetAccountResponse"
    assert isinstance(info.value.__cause__, ValidationError)


def test_request_only_enums_and_models_stay_strict() -> None:
    with pytest.raises(ValueError):
        PushTokenCreateQueryPlatform("palm-os")
    with pytest.raises(ValidationError, match="emial"):
        ProfileCreateQueryAttributes(emial="ada@example.com")  # type: ignore[call-arg]


def test_iter_items_yields_resources_across_pages() -> None:
    pages = {
        None: {"data": [{"id": "p1"}, {"id": "p2"}],
               "links": {"next": "https://a.klaviyo.com/api/profiles?page%5Bcursor%5D=c2"}},
        "c2": {"data": [{"id": "p3"}], "links": {"next": None}},
    }

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=pages[request.url.params.get("page[cursor]")])

    with _client(handler, dict_responses=True) as client:
        ids = [item["id"] for item in client.Profiles.iter_profiles_items(page_size=2)]
    assert ids == ["p1", "p2", "p3"]


@pytest.mark.asyncio
async def test_async_iter_items() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"data": [{"id": "p1"}], "links": {}})

    client = AsyncKlaviyoClient(api_key="pk_test", max_retries=0, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    async with client:
        ids = [item["id"] async for item in client.Profiles.iter_profiles_items()]
    assert ids == ["p1"]


# ─── Errors ───────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    ("status", "error"),
    [
        (400, BadRequestError),
        (401, AuthenticationError),
        (403, PermissionDeniedError),
        (404, NotFoundError),
        (409, ConflictError),
        (422, BadRequestError),
        (429, RateLimitError),
        (500, ServerError),
    ],
)
def test_errors_by_status(status: int, error: type[KlaviyoAPIError]) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status, json={"errors": []})

    with _client(handler) as client, pytest.raises(error) as info:
        client.Accounts.get_account("AbC123")
    assert isinstance(info.value, KlaviyoAPIError)
    assert info.value.status == status


def test_errors_carry_headers_and_parsed_details() -> None:
    body = {
        "errors": [
            {
                "id": "e1",
                "status": 400,
                "code": "invalid",
                "title": "Invalid input.",
                "detail": "email is not valid",
                "source": {"pointer": "/data/attributes/email"},
            }
        ]
    }

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(400, json=body, headers={"X-Request-Id": "r1"})

    with _client(handler) as client, pytest.raises(BadRequestError) as info:
        client.Profiles.create_profile(attributes={"email": "nope"})
    err = info.value
    assert err.body == body
    assert err.headers["x-request-id"] == "r1"
    (detail,) = err.errors
    assert (detail.code, detail.status, detail.pointer) == ("invalid", 400, "/data/attributes/email")


def test_rate_limit_error_has_retry_after() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, json={"errors": []}, headers={"Retry-After": "7"})

    with _client(handler) as client, pytest.raises(RateLimitError) as info:
        client.Accounts.get_account("AbC123")
    assert info.value.retry_after == 7.0


# ─── Retries ──────────────────────────────────────────────────────────────


def _counting(*responses: httpx.Response | Exception) -> tuple[list[str], Handler]:
    seen: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.method)
        item = responses[min(len(seen), len(responses)) - 1]
        if isinstance(item, Exception):
            raise item
        return item

    return seen, handler


@pytest.mark.parametrize("status", [500, 502, 503, 504])
def test_get_retries_server_errors(status: int) -> None:
    seen, handler = _counting(httpx.Response(status), httpx.Response(200, json=_account()))
    with _client(handler, max_retries=2) as client:
        _no_sleep(client)
        client.Accounts.get_account("AbC123")
    assert len(seen) == 2


def test_post_isnt_retried_on_a_server_error() -> None:
    seen, handler = _counting(httpx.Response(503, json={"errors": []}))
    with _client(handler, max_retries=2, dict_responses=True) as client:
        _no_sleep(client)
        with pytest.raises(ServerError):
            client.Profiles.create_profile(attributes={"email": "a@b.c"})
    assert seen == ["POST"]


def test_post_is_retried_on_429() -> None:
    seen, handler = _counting(
        httpx.Response(429, json={"errors": []}), httpx.Response(201, json={"data": {}})
    )
    with _client(handler, max_retries=2, dict_responses=True) as client:
        _no_sleep(client)
        client.Profiles.create_profile(attributes={"email": "a@b.c"})
    assert seen == ["POST", "POST"]


def test_post_is_retried_when_the_connection_never_opened() -> None:
    seen, handler = _counting(
        httpx.ConnectError("refused"), httpx.Response(201, json={"data": {}})
    )
    with _client(handler, max_retries=2, dict_responses=True) as client:
        _no_sleep(client)
        client.Profiles.create_profile(attributes={"email": "a@b.c"})
    assert len(seen) == 2


def test_post_isnt_retried_after_a_read_timeout() -> None:
    seen, handler = _counting(httpx.ReadTimeout("slow"))
    with _client(handler, max_retries=2, dict_responses=True) as client:
        _no_sleep(client)
        with pytest.raises(KlaviyoConnectionError) as info:
            client.Profiles.create_profile(attributes={"email": "a@b.c"})
    assert len(seen) == 1
    assert isinstance(info.value.__cause__, httpx.ReadTimeout)


def test_get_retries_network_errors_then_wraps_them() -> None:
    seen, handler = _counting(httpx.ReadError("reset"))
    with _client(handler, max_retries=2) as client:
        _no_sleep(client)
        with pytest.raises(KlaviyoConnectionError):
            client.Accounts.get_account("AbC123")
    assert len(seen) == 3


# ─── User-Agent and raw_request ───────────────────────────────────────────


def test_user_agent_names_the_sdk_and_app_info() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=_account())

    with _client(handler, app_info="MyPlugin/1.2") as client:
        client.Accounts.get_account("AbC123")
    agent = seen[0].headers["user-agent"]
    assert agent.startswith("klaviyo-api-python/")
    assert " (sync) python/" in agent and " httpx/" in agent
    assert agent.endswith(" MyPlugin/1.2")


@pytest.mark.parametrize(("client_class", "marker"), [(KlaviyoClient, "(sync)"), (AsyncKlaviyoClient, "(async)")])
def test_user_agent_names_the_client(client_class: type, marker: str) -> None:
    agent = client_class(api_key="pk_x")._transport._headers["user-agent"]
    name, client, *_ = agent.split(" ")
    assert name.startswith("klaviyo-api-python/")
    assert client == marker


def test_raw_request_goes_through_auth_and_returns_status_headers_body() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"data": []}, headers={"X-Thing": "1"})

    with _client(handler) as client:
        resp = client.raw_request("get", "/api/new-thing", params={"page[size]": 5})
    assert (resp.status_code, resp.body, resp.headers["x-thing"]) == (200, {"data": []}, "1")
    assert seen[0].url.params["page[size]"] == "5"
    assert seen[0].headers["authorization"] == "Klaviyo-API-Key pk_test"
    assert seen[0].headers["revision"] == KlaviyoClient.DEFAULT_REVISION


def test_raw_request_raises_api_errors() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"errors": []})

    with _client(handler) as client, pytest.raises(NotFoundError):
        client.raw_request("GET", "/api/missing")
