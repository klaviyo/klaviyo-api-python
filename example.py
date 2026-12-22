"""Common usage patterns for `klaviyo_api`.

Optimized for visual inspection: each section is a self-contained snippet
you can copy into your own code. Nothing here makes a network call unless
you actually run the function.

Set `KLAVIYO_API_KEY` in your environment before running:

    source ~/.klaviyo_private_key
    .venv/bin/python example.py

The `__main__` block at the bottom drives `quickstart()` against the live
API. Every other function is meant to be read.
"""
from __future__ import annotations

import asyncio
import os
import warnings
from datetime import datetime

from klaviyo_api import AsyncKlaviyoClient, KlaviyoAPIError, KlaviyoBetaWarning, NotFoundError
from klaviyo_api.apis.accounts.models import GetAccountResponseCollection
from klaviyo_api.apis.profiles.models import GetProfileResponse


# ─── Construction ─────────────────────────────────────────────────────────

def with_api_key(api_key: str) -> AsyncKlaviyoClient:
    return AsyncKlaviyoClient(api_key=api_key)


def with_oauth(access_token: str) -> AsyncKlaviyoClient:
    return AsyncKlaviyoClient(access_token=access_token)


def with_full_transport_config(api_key: str) -> AsyncKlaviyoClient:
    return AsyncKlaviyoClient(
        api_key=api_key,
        revision="2026-04-15",
        timeout=30.0,
        max_retries=5,
        max_delay=120.0,
        proxy="http://corp-proxy.example.com:8080",
        verify=True,
        default_headers={"x-trace-id": "trace-abc123"},
    )


# ─── Typed list + single fetch ────────────────────────────────────────────

async def list_and_fetch_account(client: AsyncKlaviyoClient) -> GetAccountResponseCollection:
    coll = await client.Accounts.get_accounts()
    assert isinstance(coll, GetAccountResponseCollection)
    first = coll.data[0]
    _ = first.attributes.contact_information.organization_name
    _ = await client.Accounts.get_account(first.id)
    return coll


# ─── Compound documents (oneOf includes) ──────────────────────────────────
# `included` is a typed union — pydantic picks the right variant per item.

async def profile_with_includes(
    client: AsyncKlaviyoClient, profile_id: str
) -> GetProfileResponse:
    compound = await client.Profiles.get_profile(
        profile_id, include=["lists", "segments"]
    )
    assert isinstance(compound, GetProfileResponse)
    for item in compound.included or []:
        # `item` is one of ListResponseObjectResource | SegmentResponseObjectResource | ...
        _ = item.id
    return compound


# ─── Relationship endpoints ───────────────────────────────────────────────
# Resources expose related-resource and relationship-id endpoints generated
# straight from the spec.

async def lists_attached_to_profile(client: AsyncKlaviyoClient, profile_id: str) -> list[str]:
    from klaviyo_api.apis.profiles.models import (
        GetListResponseCollection,
        GetProfileListsRelationshipsResponseCollection,
    )
    # Full related lists (with attributes).
    related = await client.Profiles.get_lists_for_profile(profile_id)
    assert isinstance(related, GetListResponseCollection)
    related_ids = [r.id for r in related.data]
    # Or just the relationship ids — cheaper.
    rel = await client.Profiles.get_list_ids_for_profile(profile_id)
    assert isinstance(rel, GetProfileListsRelationshipsResponseCollection)
    rel_ids = [r.id for r in rel.data]
    assert set(related_ids) == set(rel_ids)
    return related_ids


# ─── Cursor pagination ────────────────────────────────────────────────────
# `iter_<resource>` walks `links.next` automatically. Each iter wraps the
# corresponding `get_<resource>`, so it yields the same shape — typed
# pydantic model by default, raw dict if the client was constructed with
# `dict_responses=True`.
#
# When you only need a few fields, `fields_*` makes the per-page payload
# dramatically smaller. On a model client a sparse call returns a partial
# model (reading a required field the API left out raises AttributeError);
# with `dict_responses=True`, as here, it returns the dict. This applies to
# both `get_*` and `iter_*` since iter routes through get.

async def first_n_profile_ids(api_key: str, n: int) -> list[str]:
    """Just the IDs of the first n profiles — sparse fieldsets keep the
    per-page payload to id+type only, regardless of how rich each profile
    actually is."""
    async with AsyncKlaviyoClient(api_key=api_key, dict_responses=True) as client:
        ids: list[str] = []
        async for page in client.Profiles.iter_profiles(
            page_size=min(n, 100), fields_profile=["id"]
        ):
            assert isinstance(page, dict)
            ids.extend(p["id"] for p in page["data"])
            if len(ids) >= n:
                break
        return ids[:n]


async def first_n_profile_emails(client: AsyncKlaviyoClient, n: int) -> list[str]:
    """`iter_<resource>_items` yields one resource at a time across pages.
    Each item is a typed pydantic model, so attribute access is checked."""
    emails: list[str] = []
    async for profile in client.Profiles.iter_profiles_items(page_size=min(n, 100)):
        if profile.attributes.email:
            emails.append(profile.attributes.email)
        if len(emails) >= n:
            break
    return emails


# ─── Inline includes (denormalize compound documents) ────────────────────
# JSON:API splits `?include=...` responses into a top-level `included`
# array; relationship blocks only carry `{type, id}` identifiers. With
# `inline_includes=True`, the SDK stitches each `included` resource into
# the relationship slot(s) that point at it, then drops `included`.
# Works with the typed path — relationship-data in compound-doc
# responses is `<X>ResourceIdentifier | <X>ResponseResource`, so
# pydantic accepts either shape.

async def inline_compound_doc(api_key: str, profile_id: str) -> str | None:
    async with AsyncKlaviyoClient(api_key=api_key, inline_includes=True) as client:
        resp = await client.Profiles.get_profile(
            profile_id, include=["segments"]
        )
        # The inlined arm is the full SegmentResponseResource; `.attributes`
        # works via dot notation. `resp.included` is None — dropped.
        rels = resp.data.relationships
        if rels and rels.segments and rels.segments.data:
            seg = rels.segments.data[0]
            return getattr(getattr(seg, "attributes", None), "name", None)
        return None


# ─── Sparse fieldsets (typed pydantic path) ───────────────────────────────
# Sparse fields leave out attributes the schema marks required, so the SDK
# returns a partial model: what the API sent is typed as usual, and reading
# a required field it left out raises AttributeError.

async def sparse_account_fetch(api_key: str) -> str:
    async with AsyncKlaviyoClient(api_key=api_key) as client:
        result = await client.Accounts.get_account(
            "AbC123",
            fields_account=["timezone", "preferred_currency", "locale"],
        )
        return result.data.attributes.timezone


# ─── Per-block overrides via `client.options()` ───────────────────────────
# `client.options(**overrides)` yields a scoped `AsyncKlaviyoClient` with the given
# overrides applied to that block only. Useful when most of the workflow
# wants the long-lived client's defaults but a few calls need different
# settings — a longer timeout for a slow endpoint, raw dicts for a sparse
# fields call, an extra trace header for one request, etc. Accepts any
# `AsyncKlaviyoClient(...)` constructor kwarg; typo'd names raise `TypeError`
# before any I/O. Scope ends when the `async with` block exits — the
# scoped client is cleaned up; the parent is untouched.

async def options_example(api_key: str, profile_id: str) -> object:
    async with AsyncKlaviyoClient(api_key=api_key) as client:
        # Most calls use the default config (typed responses, 30s timeout).
        await client.Profiles.get_profile(profile_id)

        # One slow call needs a 5-minute timeout, and we want raw dicts
        # so we can use sparse fields.
        async with client.options(
            dict_responses=True, timeout=300.0
        ) as scoped:
            sparse = await scoped.Profiles.get_profile(
                profile_id,
                fields_profile=["email", "phone_number"],
            )
            assert isinstance(sparse, dict)

        # Scope ended — back to defaults.
        full = await client.Profiles.get_profile(profile_id)
        return full


# ─── FilterBuilder ────────────────────────────────────────────────────────
# Klaviyo list endpoints accept a `filter=` query string of the form
# `<op>(field,value)` joined by commas (AND). FilterBuilder is a fluent
# builder for these — type-validates values and renders datetimes in the
# bare ISO-8601 format the API expects.
#
# Operators: equals, any, less_than/less_or_equal/greater_than/greater_or_equal,
# contains, contains_any, contains_all, starts_with, ends_with, has.

async def profiles_recently_created(
    client: AsyncKlaviyoClient, since: datetime
) -> int:
    """AND across fields: subscribed AND created>since."""
    from klaviyo_api import FilterBuilder
    f = (
        FilterBuilder()
        .greater_than("created", since)
        .equals("subscribed", True)
    )
    page = await client.Profiles.get_profiles(filter=str(f), page_size=10)
    return len(page.data)


async def profiles_in_email_set(
    client: AsyncKlaviyoClient, emails: list[str]
) -> int:
    """OR over one field — `any` is the only OR FilterBuilder offers."""
    from klaviyo_api import FilterBuilder
    f = FilterBuilder().any("email", emails)
    page = await client.Profiles.get_profiles(filter=str(f), page_size=10)
    return len(page.data)


async def profiles_with_email_named_smith(client: AsyncKlaviyoClient) -> int:
    """Substring match + non-null check.

    `contains` is a string-only operator (substring); pair it with `has` to
    require the field actually exists, since `contains("name", "smith")` on
    a null name field is just false.
    """
    from klaviyo_api import FilterBuilder
    f = FilterBuilder().contains("name", "smith").has("email")
    page = await client.Profiles.get_profiles(filter=str(f), page_size=10)
    return len(page.data)


async def profiles_in_datetime_range(
    client: AsyncKlaviyoClient, start: datetime, end: datetime
) -> int:
    """Half-open datetime range. Datetimes serialize as bare ISO-8601 (no quotes)."""
    from klaviyo_api import FilterBuilder
    f = (
        FilterBuilder()
        .greater_or_equal("created", start)
        .less_than("created", end)
    )
    page = await client.Profiles.get_profiles(filter=str(f), page_size=10)
    return len(page.data)


# ─── Create: pass the attributes ──────────────────────────────────────────
# `attributes=` takes a plain dict (typed as a TypedDict, so your editor
# completes the keys and a type checker flags a missing required one). The
# SDK builds the JSON:API document, fills in `type`, and validates it before
# sending: a misspelled key raises `ValidationError` instead of being dropped.

async def create_profile(client: AsyncKlaviyoClient, email: str) -> str:
    resp = await client.Profiles.create_profile(attributes={"email": email})
    # sends {"data": {"type": "profile", "attributes": {"email": "..."}}}
    assert resp is not None and resp.data.id is not None
    return resp.data.id


# ─── Update by ID ─────────────────────────────────────────────────────────
# The ID goes in once, as the first argument; the SDK copies it into
# `data.id`. Leave a key out to leave that field alone, or pass `None` to
# clear it.

async def rename_profile(client: AsyncKlaviyoClient, profile_id: str, first_name: str) -> None:
    await client.Profiles.update_profile(
        profile_id,
        attributes={"first_name": first_name, "last_name": None},
    )


# ─── Relationships by ID ──────────────────────────────────────────────────
# `relationships=` takes plain IDs and expands them to `{type, id}`
# identifiers. Resources nested inside `attributes` (here, the profiles to
# subscribe) are plain dicts too, and their `type` is filled in.

async def bulk_subscribe_profile_emails_to_list(
    client: AsyncKlaviyoClient, list_id: str, emails: list[str], consented_at: datetime
) -> None:
    await client.Profiles.bulk_subscribe_profiles(
        attributes={
            "profiles": {
                "data": [
                    {
                        "attributes": {
                            "email": e,
                            "subscriptions": {
                                "email": {
                                    "marketing": {
                                        "consent": "SUBSCRIBED",
                                        "consented_at": consented_at,
                                    }
                                }
                            },
                        }
                    }
                    for e in emails
                ]
            }
        },
        relationships={"list": list_id},
    )


# ─── Relationship endpoints: a list of IDs ────────────────────────────────
# Endpoints under `/relationships/<other>` take `ids=`.

async def attach_flows_to_tag(client: AsyncKlaviyoClient, tag_id: str, flow_ids: list[str]) -> None:
    await client.Tags.tag_flows(tag_id, ids=flow_ids)


# ─── Track an event ───────────────────────────────────────────────────────
# `metric` and `profile` are resources nested in the event's attributes;
# `properties` is an open dict for whatever metadata you want.

async def track_event(
    client: AsyncKlaviyoClient, profile_email: str, metric_name: str, value: float
) -> None:
    await client.Events.create_event(
        attributes={
            "properties": {"order_id": "1234"},
            "value": value,
            "metric": {"data": {"attributes": {"name": metric_name}}},
            "profile": {"data": {"attributes": {"email": profile_email}}},
        }
    )


# ─── The whole document ───────────────────────────────────────────────────
# `body=` takes the full JSON:API document, as a dict or a generated model.
# Use it for a field the SDK doesn't know about yet: a dict body isn't
# checked against the model, though a missing `type` is still filled in.

async def create_profile_with_body(client: AsyncKlaviyoClient, email: str) -> None:
    await client.Profiles.create_profile(
        body={"data": {"attributes": {"email": email, "new_field": "x"}}}
    )


# ─── Error handling ───────────────────────────────────────────────────────
# Each HTTP status class has its own subclass of `KlaviyoAPIError`, which
# carries the status, the parsed body, the response headers and the API's
# `errors[]` list. Network failures raise `KlaviyoConnectionError`.

async def handle_404(client: AsyncKlaviyoClient) -> str | None:
    try:
        await client.Accounts.get_account("does-not-exist")
        return None
    except NotFoundError as exc:
        return f"status={exc.status} detail={exc.errors[0].detail if exc.errors else None}"
    except KlaviyoAPIError as exc:
        return f"status={exc.status} body={exc.body}"


# ─── One call's options and response headers ──────────────────────────────

async def slow_call_with_trace_header(client: AsyncKlaviyoClient) -> str | None:
    resp = await client.Profiles.get_profiles(
        request_options={"timeout": 120.0, "headers": {"x-trace-id": "abc"}}
    )
    # A typed response carries the HTTP status and headers it came with.
    info = resp.last_response
    return info.headers.get("RateLimit-Remaining") if info is not None else None


# ─── Endpoints the SDK doesn't have yet ───────────────────────────────────
# `raw_request` sends a request with the client's auth, revision, retries
# and error handling, and returns the status, headers and decoded body.

async def call_an_unlisted_endpoint(client: AsyncKlaviyoClient) -> object:
    response = await client.raw_request("GET", "/api/accounts", params={"page[size]": 1})
    return response.body


# ─── Beta endpoints ───────────────────────────────────────────────────────
# Beta endpoints share URLs with stable but send a `.pre` revision header.
# The first call to `client.beta` raises `KlaviyoBetaWarning`.
#
# When an endpoint promotes to GA, drop the `.beta` prefix; the call shape
# is identical.

async def beta_forms(client: AsyncKlaviyoClient) -> int:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", KlaviyoBetaWarning)
        coll = await client.beta.Forms.get_forms()
    return len(coll.data)


# ─── Quickstart driver (live) ─────────────────────────────────────────────

async def quickstart() -> None:
    api_key = os.environ["KLAVIYO_API_KEY"]
    async with AsyncKlaviyoClient(api_key=api_key) as client:
        await list_and_fetch_account(client)
        ids = await first_n_profile_ids(api_key, n=5)
        if ids:
            await profile_with_includes(client, ids[0])
            await lists_attached_to_profile(client, ids[0])
        await beta_forms(client)


if __name__ == "__main__":
    asyncio.run(quickstart())
