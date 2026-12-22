"""`inline_includes=True` denormalizes JSON:API `?include=...` responses
by moving each `included` resource into the `relationships.<rel>.data`
slot(s) that point at it, then dropping `included`."""
from __future__ import annotations

from typing import Any, Callable

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient
from klaviyo_api._decorators import inline_includes_into_data


def _client(handler: Callable[[httpx.Request], httpx.Response]) -> AsyncKlaviyoClient:
    client = AsyncKlaviyoClient(
        api_key="pk_x", max_retries=0,
        dict_responses=True, inline_includes=True,
    )
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    return client


# ─── unit tests on the helper ─────────────────────────────────────────────


def test_helper_inlines_list_relationship_data():
    payload = {
        "data": {
            "type": "profile", "id": "P1",
            "relationships": {
                "lists": {"data": [{"type": "list", "id": "L1"}, {"type": "list", "id": "L2"}]}
            },
        },
        "included": [
            {"type": "list", "id": "L1", "attributes": {"name": "VIP"}},
            {"type": "list", "id": "L2", "attributes": {"name": "Newsletter"}},
        ],
    }
    out = inline_includes_into_data(payload)
    assert "included" not in out
    items = out["data"]["relationships"]["lists"]["data"]
    assert items[0] == {"type": "list", "id": "L1", "attributes": {"name": "VIP"}}
    assert items[1] == {"type": "list", "id": "L2", "attributes": {"name": "Newsletter"}}


def test_helper_inlines_singular_relationship_data():
    payload = {
        "data": {
            "type": "comment", "id": "C1",
            "relationships": {"author": {"data": {"type": "people", "id": "9"}}},
        },
        "included": [
            {"type": "people", "id": "9", "attributes": {"name": "Dan"}},
        ],
    }
    out = inline_includes_into_data(payload)
    assert "included" not in out
    assert out["data"]["relationships"]["author"]["data"] == {
        "type": "people", "id": "9", "attributes": {"name": "Dan"},
    }


def test_helper_handles_collection_with_shared_include():
    payload = {
        "data": [
            {"type": "p", "id": "1", "relationships": {"a": {"data": {"type": "x", "id": "X1"}}}},
            {"type": "p", "id": "2", "relationships": {"a": {"data": {"type": "x", "id": "X1"}}}},
        ],
        "included": [
            {"type": "x", "id": "X1", "attributes": {"k": "v"}},
        ],
    }
    out = inline_includes_into_data(payload)
    assert out["data"][0]["relationships"]["a"]["data"]["attributes"] == {"k": "v"}
    assert out["data"][1]["relationships"]["a"]["data"]["attributes"] == {"k": "v"}


def test_helper_does_not_recurse_into_included_relationships():
    """Single pass: included resources keep their own `relationships` block
    unchanged. We don't try to walk `list-X.relationships.tags.data` even
    if a tag is in `included`."""
    payload = {
        "data": {
            "type": "p", "id": "1",
            "relationships": {"lists": {"data": [{"type": "list", "id": "L1"}]}},
        },
        "included": [
            {
                "type": "list", "id": "L1",
                "attributes": {"name": "n"},
                "relationships": {"tag": {"data": {"type": "tag", "id": "T1"}}},
            },
            {"type": "tag", "id": "T1", "attributes": {"label": "vip"}},
        ],
    }
    out = inline_includes_into_data(payload)
    inlined_list = out["data"]["relationships"]["lists"]["data"][0]
    # The list's `relationships.tag.data` is left as the bare identifier;
    # we did not walk into it to inline the tag's attributes.
    assert inlined_list["relationships"]["tag"]["data"] == {"type": "tag", "id": "T1"}


def test_helper_passes_through_when_no_included():
    payload = {"data": {"type": "p", "id": "1"}}
    assert inline_includes_into_data(payload) is payload


def test_helper_passes_through_when_empty_included():
    payload = {"data": {"type": "p", "id": "1"}, "included": []}
    assert inline_includes_into_data(payload) is payload


def test_helper_leaves_unmatched_relationship_data_alone():
    """If a relationship points at something that wasn't in `included`,
    the bare identifier survives — we only inline what we have."""
    payload = {
        "data": {
            "type": "p", "id": "1",
            "relationships": {
                "lists": {"data": [
                    {"type": "list", "id": "L1"},  # in included
                    {"type": "list", "id": "L2"},  # not in included
                ]}
            },
        },
        "included": [
            {"type": "list", "id": "L1", "attributes": {"name": "VIP"}},
        ],
    }
    out = inline_includes_into_data(payload)
    items = out["data"]["relationships"]["lists"]["data"]
    assert items[0]["attributes"] == {"name": "VIP"}
    assert items[1] == {"type": "list", "id": "L2"}  # left alone


# ─── client integration: flag wiring + transport pass-through ─────────────


def test_inline_includes_works_with_typed_responses():
    """`inline_includes=True` no longer requires `dict_responses=True`.
    Typed relationship-data fields in compound-doc responses are unions of
    `<X>ResourceIdentifier | <X>ResponseResource`; pydantic accepts both
    shapes."""
    AsyncKlaviyoClient(api_key="pk_x", inline_includes=True)  # must not raise


@pytest.mark.asyncio
async def test_inline_via_client_get_profile_typed():
    """Typed (non-dict) path: with `inline_includes=True`, the inlined
    list comes back as a typed `ListResponseResource`, parsed through the
    widened union."""
    from klaviyo_api.apis.profiles.models import ListResponseResource

    # Real-shape response for `get_profile(id, include=["lists"])` —
    # post-stitch, the relationship's `data` is the full ListResponseResource.
    response_body = {
        "data": {
            "type": "profile", "id": "P1",
            "attributes": {
                "email": "x@y.com", "subscriptions": {}, "predictive_analytics": {},
            },
            "relationships": {
                "lists": {"data": [{"type": "list", "id": "L1"}]}
            },
            "links": {"self": "..."},
        },
        "included": [
            {
                "type": "list", "id": "L1",
                "attributes": {
                    "name": "VIP", "created": "2026-04-01T00:00:00Z",
                    "updated": "2026-04-01T00:00:00Z", "opt_in_process": "single_opt_in",
                },
                "links": {"self": "..."},
            },
        ],
        "links": {"self": "..."},
    }

    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_body)

    # Typed mode (`dict_responses=False`) plus `inline_includes=True`.
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0, inline_includes=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    profile = await client.Profiles.get_profile("P1", include=["lists"])
    # Typed object — not a dict.
    assert profile.data.relationships is not None
    inlined = profile.data.relationships.lists.data[0]
    # The inlined arm should be a ListResponseResource with attributes.
    assert isinstance(inlined, ListResponseResource)
    assert inlined.attributes.name == "VIP"
    # `included` was dropped during inlining.
    assert profile.included is None
    await client.aclose()


@pytest.mark.asyncio
async def test_inline_via_client_get_profile():
    """End-to-end: a GET that returns `included` is denormalized in the
    transport before the SDK method returns it."""
    response_body = {
        "data": {
            "type": "profile", "id": "P1",
            "attributes": {"email": "x@y.com"},
            "relationships": {
                "lists": {"data": [{"type": "list", "id": "L1"}]}
            },
        },
        "included": [
            {"type": "list", "id": "L1", "attributes": {"name": "VIP"}},
        ],
    }

    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_body)

    client = _client(handler)
    out = await client.Profiles.get_profile("P1", include=["lists"])
    assert isinstance(out, dict)
    assert "included" not in out
    assert out["data"]["relationships"]["lists"]["data"][0] == {
        "type": "list", "id": "L1", "attributes": {"name": "VIP"},
    }
    await client.aclose()


@pytest.mark.asyncio
async def test_no_inline_when_flag_off():
    """Sanity: with `inline_includes=False`, the response passes through
    unchanged (caller still gets the full `included` array)."""
    response_body = {
        "data": {"type": "profile", "id": "P1", "attributes": {"email": "x@y.com", "subscriptions": {}, "predictive_analytics": {}}, "relationships": {}, "links": {"self": "..."}},
        "included": [{"type": "list", "id": "L1", "attributes": {"name": "VIP"}}],
        "links": {"self": "..."},
    }

    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_body)

    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    out = await client.Profiles.get_profile("P1")
    assert isinstance(out, dict)
    assert "included" in out  # NOT denormalized
    await client.aclose()
