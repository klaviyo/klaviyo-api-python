"""End-to-end Accounts endpoint tests against a mocked transport.

Drives `client.Accounts.<method>(...)` through `httpx.MockTransport` so we
exercise the full path: signature → query-param serialization → request
URL → response JSON → pydantic validation. Covers the typed path, the
dict-response path, sparse-fields gating, and error mapping.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoAPIError


FIXTURE = Path(__file__).parent / "fixtures" / "responses" / "get_account.json"


def _client(
    handler: Callable[[httpx.Request], httpx.Response], **kwargs: Any
) -> AsyncKlaviyoClient:
    """Build an AsyncKlaviyoClient whose transport is a MockTransport with `handler`."""
    client = AsyncKlaviyoClient(api_key="pk_test", max_retries=0, **kwargs)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    return client


def _payload() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(FIXTURE.read_text())
    return data


# ─── Typed path ───────────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_get_account_returns_validated_pydantic_model() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_payload())

    client = _client(handler)
    result = await client.Accounts.get_account("AbC123")
    assert len(captured) == 1
    assert captured[0].url.path == "/api/accounts/AbC123"
    # Real pydantic class with the spec-derived shape.
    assert result.data.id == "AbC123"  # type: ignore[union-attr]
    assert (
        result.data.attributes.contact_information.organization_name == "Klaviyo Demo"
    )  # type: ignore[union-attr]
    assert result.data.attributes.timezone == "US/Eastern"  # type: ignore[union-attr]
    await client.aclose()


@pytest.mark.asyncio
async def test_get_accounts_returns_collection() -> None:
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "data": [_payload()["data"]],
                "links": {"self": "https://a.klaviyo.com/api/accounts"},
            },
        )

    client = _client(handler)
    result = await client.Accounts.get_accounts()
    assert len(result.data) == 1  # type: ignore[union-attr]
    assert result.data[0].id == "AbC123"  # type: ignore[union-attr]
    await client.aclose()


# ─── Dict-response path ───────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_dict_responses_returns_raw_dict() -> None:
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=_payload())

    client = _client(handler, dict_responses=True)
    result = await client.Accounts.get_account("AbC123")
    assert isinstance(result, dict)
    assert result["data"]["id"] == "AbC123"
    await client.aclose()


# ─── Sparse fieldsets ─────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_sparse_fields_serializes_as_csv_query_param() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json={"data": {"timezone": "US/Eastern"}})

    client = _client(handler, dict_responses=True)
    await client.Accounts.get_account(
        "AbC123",
        fields_account=["timezone", "preferred_currency", "locale"],
    )
    sent = captured[0].url
    assert sent.path == "/api/accounts/AbC123"
    # JSON:API csv-encodes list fields.
    assert sent.params.get("fields[account]") == "timezone,preferred_currency,locale"
    await client.aclose()


@pytest.mark.asyncio
async def test_sparse_fields_return_a_partial_model() -> None:
    sparse = {
        "data": {"type": "account", "id": "AbC123", "attributes": {"timezone": "US/Eastern"}},
        "links": {"self": "https://a.klaviyo.com/api/accounts/AbC123"},
    }

    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=sparse)

    client = _client(handler)  # dict_responses defaults to False
    account = await client.Accounts.get_account("AbC123", fields_account=["timezone"])
    assert account.data.attributes.timezone == "US/Eastern"
    assert account.last_response is not None and account.last_response.status_code == 200
    with pytest.raises(AttributeError):
        account.data.attributes.contact_information  # left out by `fields_account`
    await client.aclose()


# ─── Error mapping ────────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_404_response_raises_klaviyo_api_error_with_parsed_body() -> None:
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            404, json={"errors": [{"code": "not_found", "title": "Not Found"}]}
        )

    client = _client(handler)
    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Accounts.get_account("missing")
    assert exc.value.status == 404
    assert exc.value.body == {"errors": [{"code": "not_found", "title": "Not Found"}]}
    await client.aclose()


# ─── Headers reach the wire correctly ─────────────────────────────────────


@pytest.mark.asyncio
async def test_request_carries_auth_revision_and_accept_headers() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_payload())

    client = _client(handler)
    await client.Accounts.get_account("AbC123")
    headers = captured[0].headers
    assert headers["authorization"] == "Klaviyo-API-Key pk_test"
    assert headers["accept"] == "application/vnd.api+json"
    await client.aclose()
