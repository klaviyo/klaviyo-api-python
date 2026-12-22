"""Pagination flows through the SDK method (e.g. `get_profiles`) rather
than the transport directly. Each `iter_*` is a thin loop over its `get_*`,
threading `page_cursor`. These tests cover the loop's edge cases:
filter/page-size survival across pages, missing/unchanged cursor stops, and
the typed-vs-dict yield shape."""
from __future__ import annotations

from typing import Any, Callable

import httpx
import pytest
from pydantic import BaseModel

from klaviyo_api import AsyncKlaviyoClient


_PAGE_FAKE_PROFILE = {
    "type": "profile",
    "id": "P1",
    "attributes": {"email": "x@y.com", "subscriptions": {}, "predictive_analytics": {}},
    "links": {"self": "https://a.klaviyo.com/api/profiles/P1"},
    "relationships": {},
}


def _client_with_handler(
    handler: Callable[[httpx.Request], httpx.Response],
    *,
    dict_responses: bool = False,
) -> AsyncKlaviyoClient:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0, dict_responses=dict_responses)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    return client


@pytest.mark.asyncio
async def test_iter_threads_cursor_and_keeps_caller_params() -> None:
    """Filter / page-size from the original call survive every page —
    cursor flows through the SDK kwarg, not from the next URL's query
    string, so there's nothing the server can echo to override us."""
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        if request.url.params.get("page[cursor]") is None:
            return httpx.Response(
                200,
                json={
                    "data": [_PAGE_FAKE_PROFILE],
                    "links": {
                        "self": "https://a.klaviyo.com/api/profiles",
                        # Server echoes a different page-size on next; we ignore.
                        "next": "https://a.klaviyo.com/api/profiles?filter=evil&page[size]=999&page[cursor]=cur2",
                    },
                },
            )
        return httpx.Response(
            200,
            json={
                "data": [_PAGE_FAKE_PROFILE],
                "links": {"self": "https://a.klaviyo.com/api/profiles"},
            },
        )

    client = _client_with_handler(handler)
    pages = []
    async for page in client.Profiles.iter_profiles(
        filter="equals(email,'x@y.com')", page_size=50
    ):
        pages.append(page)
    assert len(pages) == 2

    # Page 1: caller's params on the wire as-is.
    assert captured[0].url.params.get("filter") == "equals(email,'x@y.com')"
    assert captured[0].url.params.get("page[size]") == "50"
    assert captured[0].url.params.get("page[cursor]") is None

    # Page 2: caller's filter + page-size preserved; cursor sourced from links.next.
    assert captured[1].url.params.get("filter") == "equals(email,'x@y.com')"
    assert captured[1].url.params.get("page[size]") == "50"
    assert captured[1].url.params.get("page[cursor]") == "cur2"

    await client.aclose()


@pytest.mark.asyncio
async def test_iter_yields_typed_models_by_default() -> None:
    """Typed yields by default — no `dict_responses=True`."""
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "data": [_PAGE_FAKE_PROFILE],
                "links": {"self": "https://a.klaviyo.com/api/profiles"},
            },
        )

    client = _client_with_handler(handler)
    pages = []
    async for page in client.Profiles.iter_profiles():
        pages.append(page)
    assert len(pages) == 1
    # Typed (pydantic) model, not a dict — the exact class name tracks the
    # spec and is renamed by codegen, so assert the shape, not the name.
    assert isinstance(pages[0], BaseModel)
    await client.aclose()


@pytest.mark.asyncio
async def test_iter_yields_dicts_when_dict_responses_set() -> None:
    """Dict yields when client opted into `dict_responses=True`."""
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "data": [_PAGE_FAKE_PROFILE],
                "links": {"self": "https://a.klaviyo.com/api/profiles"},
            },
        )

    client = _client_with_handler(handler, dict_responses=True)
    pages = []
    async for page in client.Profiles.iter_profiles():
        pages.append(page)
    assert len(pages) == 1
    assert isinstance(pages[0], dict)
    await client.aclose()


@pytest.mark.asyncio
async def test_iter_stops_when_next_url_has_no_cursor() -> None:
    """Defensive: if `links.next` is set but has no `page[cursor]`, stop
    instead of looping forever on the same request."""
    call_count = 0

    def handler(_req: httpx.Request) -> httpx.Response:
        nonlocal call_count
        call_count += 1
        return httpx.Response(
            200,
            json={
                "data": [_PAGE_FAKE_PROFILE],
                # `next` URL with no cursor — would loop forever before the guard.
                "links": {
                    "self": "https://a.klaviyo.com/api/profiles",
                    "next": "https://a.klaviyo.com/api/profiles?filter=foo",
                },
            },
        )

    client = _client_with_handler(handler)
    pages: list[Any] = []
    async for page in client.Profiles.iter_profiles():
        pages.append(page)
        if len(pages) > 5:
            break
    assert len(pages) == 1
    assert call_count == 1
    await client.aclose()


@pytest.mark.asyncio
async def test_iter_stops_when_cursor_is_unchanged() -> None:
    """Same defensive guard for a server that returns the same cursor twice."""
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "data": [_PAGE_FAKE_PROFILE],
                "links": {
                    "self": "https://a.klaviyo.com/api/profiles",
                    "next": "https://a.klaviyo.com/api/profiles?page[cursor]=stuck",
                },
            },
        )

    client = _client_with_handler(handler)
    pages: list[Any] = []
    async for page in client.Profiles.iter_profiles():
        pages.append(page)
        if len(pages) > 5:
            break
    assert len(pages) == 2  # one cursor=None, one cursor=stuck, then bail
    await client.aclose()
