"""Request-body parameters accept either the typed pydantic model or a
raw dict. The dict path is an escape hatch for prototyping and for spec
fields that aren't in the SDK's schema snapshot yet."""
from __future__ import annotations

import json as _json
from typing import Any, Callable

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient
from klaviyo_api.apis.profiles.models import (
    ProfileCreateQuery,
    ProfileCreateQueryResource,
    ProfileCreateQueryAttributes,
)


def _client(handler: Callable[[httpx.Request], httpx.Response]) -> AsyncKlaviyoClient:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    return client


_FAKE_RESPONSE = {
    "data": {
        "type": "profile",
        "id": "P1",
        "attributes": {"email": "x@y.com", "subscriptions": {}, "predictive_analytics": {}},
        "links": {"self": "https://a.klaviyo.com/api/profiles/P1"},
        "relationships": {},
    },
    "links": {"self": "https://a.klaviyo.com/api/profiles/P1"},
}


@pytest.mark.asyncio
async def test_typed_body_serializes_via_model_dump() -> None:
    """JSON:API resource `type` field has a Literal[X] default applied by
    codegen, so callers never have to pass it; the wire payload still
    carries it."""
    captured: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(_json.loads(request.content))
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    body = ProfileCreateQuery(
        data=ProfileCreateQueryResource(
            attributes=ProfileCreateQueryAttributes(email="x@y.com"),
        )
    )
    await client.Profiles.create_profile(body=body)
    assert captured[0] == {
        "data": {"type": "profile", "attributes": {"email": "x@y.com"}}
    }
    await client.aclose()


@pytest.mark.asyncio
async def test_dict_body_passes_through_unchanged() -> None:
    """Dict path: caller's payload is sent verbatim. No pydantic
    validation, no field renaming. Caller owns the shape."""
    captured: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(_json.loads(request.content))
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    raw_body = {
        "data": {
            "type": "profile",
            "attributes": {
                "email": "x@y.com",
                # A made-up field the SDK's typed model doesn't know about
                # — dict path lets it through to the wire untouched.
                "experimental_field": "hello",
            },
        }
    }
    await client.Profiles.create_profile(body=raw_body)
    assert captured[0] == raw_body
    await client.aclose()


@pytest.mark.asyncio
async def test_write_request_uses_jsonapi_content_type() -> None:
    """JSON:API spec wants application/vnd.api+json on write request bodies."""
    captured: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request.headers.get("content-type", ""))
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    body = ProfileCreateQuery(
        data=ProfileCreateQueryResource(
            attributes=ProfileCreateQueryAttributes(email="x@y.com"),
        )
    )
    await client.Profiles.create_profile(body=body)
    assert captured == ["application/vnd.api+json"]
    await client.aclose()


@pytest.mark.asyncio
async def test_typed_body_omits_untouched_fields() -> None:
    """Untouched optional fields stay off the wire (exclude_unset)."""
    captured: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(_json.loads(request.content))
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    body = ProfileCreateQuery(
        data=ProfileCreateQueryResource(
            attributes=ProfileCreateQueryAttributes(email="x@y.com"),
        )
    )
    await client.Profiles.create_profile(body=body)
    sent_attrs = captured[0]["data"]["attributes"]
    assert sent_attrs == {"email": "x@y.com"}
    await client.aclose()


@pytest.mark.asyncio
async def test_typed_body_preserves_explicit_null() -> None:
    """Explicitly setting a field to None sends `null` on the wire so PATCH
    callers can clear a field."""
    captured: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(_json.loads(request.content))
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    body = ProfileCreateQuery(
        data=ProfileCreateQueryResource(
            attributes=ProfileCreateQueryAttributes(
                email="x@y.com",
                first_name=None,  # explicit clear
            ),
        )
    )
    await client.Profiles.create_profile(body=body)
    sent_attrs = captured[0]["data"]["attributes"]
    assert sent_attrs == {"email": "x@y.com", "first_name": None}
    await client.aclose()


def test_static_type_injection_follows_field_aliases() -> None:
    """Unit-level: `_inject_static_type_fields` must look up nested values
    by their JSON wire name, not their Python field name. `_serialize_request_body`
    dumps with `by_alias=True`, so a field declared as
    `campaign_messages: ... = Field(alias="campaign-messages")` shows up
    in the dumped dict under "campaign-messages". Looking it up by the
    Python name would skip it and leave the nested `type` un-injected.
    Regression for cursor[bot] review on #27."""
    from pydantic import BaseModel, ConfigDict, Field
    from typing import Annotated, Literal
    from klaviyo_api._decorators import _inject_static_type_fields

    class Inner(BaseModel):
        type: Annotated[Literal["thing"], Field(title="X")] = "thing"
        attributes: dict[str, Any]

    class Outer(BaseModel):
        # populate_by_name lets us construct with the Python name; the
        # SDK's generated models set the same config so kwargs work even
        # when the field has an alias.
        model_config = ConfigDict(populate_by_name=True)
        my_inner: Annotated[Inner | None, Field(alias="my-inner")] = None

    # Mimic what `_serialize_request_body` produces: by_alias=True keys.
    outer = Outer(my_inner=Inner(attributes={"x": 1}))
    dumped = outer.model_dump(by_alias=True, exclude_unset=True)
    assert "my-inner" in dumped  # sanity: alias is the wire key
    assert "type" not in dumped["my-inner"]  # exclude_unset dropped the default

    _inject_static_type_fields(dumped, Outer)
    # After injection, the nested `type` is back.
    assert dumped["my-inner"]["type"] == "thing"


@pytest.mark.asyncio
async def test_static_literal_type_injected_into_list_items() -> None:
    """Bulk endpoints embed JSON:API resources as `list[XxxResource]`.
    Re-injection of static `type` defaults must walk into list items too,
    not just dict-valued fields. Regression for cursor[bot] review on #27."""
    from klaviyo_api.apis.profiles.models import (
        SuppressionCreateJobCreateQuery,
        SuppressionCreateJobCreateQueryResource,
        SuppressionCreateJobCreateQueryAttributes,
        SuppressionCreateJobCreateQueryProfiles,
        ProfileSuppressionCreateQueryResource,
        ProfileSuppressionCreateQueryAttributes,
    )

    captured: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(_json.loads(request.content))
        # SDK validates the response — give it a shape its model accepts.
        return httpx.Response(
            202,
            json={
                "data": {
                    "type": "profile-suppression-bulk-create-job",
                    "id": "J1",
                    "attributes": {
                        "profiles": {"emails": ["a@b.com"], "phone_numbers": []},
                        "status": "queued",
                        "created_at": "2026-01-01T00:00:00Z",
                        "total_count": 2,
                    },
                    "links": {"self": "https://a.klaviyo.com/api/x"},
                }
            },
        )

    client = _client(handler)
    body = SuppressionCreateJobCreateQuery(
        data=SuppressionCreateJobCreateQueryResource(
            attributes=SuppressionCreateJobCreateQueryAttributes(
                profiles=SuppressionCreateJobCreateQueryProfiles(
                    data=[
                        ProfileSuppressionCreateQueryResource(
                            attributes=ProfileSuppressionCreateQueryAttributes(
                                email="a@b.com"
                            ),
                        ),
                        ProfileSuppressionCreateQueryResource(
                            attributes=ProfileSuppressionCreateQueryAttributes(
                                email="c@d.com"
                            ),
                        ),
                    ],
                ),
            ),
        )
    )
    await client.Profiles.bulk_suppress_profiles(body=body)
    # Outer resource and every list item carry their type on the wire.
    sent = captured[0]
    assert sent["data"]["type"] == "profile-suppression-bulk-create-job"
    profiles = sent["data"]["attributes"]["profiles"]["data"]
    assert all(p["type"] == "profile" for p in profiles)
    await client.aclose()


def test_typed_body_serializes_datetime_to_json_safe_string() -> None:
    """Non-JSON-native scalars (datetime here) must come out of
    `_serialize_request_body` as JSON-safe values, not raw Python objects.
    Without `mode="json"`, `model_dump` leaves a `datetime` in the payload
    and httpx's stdlib `json.dumps` raises `TypeError: Object of type
    datetime is not JSON serializable` — the failure mode that took down
    `create_campaign` for scheduled (static send) campaigns."""
    import json as _json_mod
    from datetime import datetime, timezone

    from klaviyo_api._decorators import _serialize_request_body
    from klaviyo_api.apis.campaigns.models import (
        CampaignMessageScheduleQueryAttributes,
        CampaignMessageScheduleQueryStrategy,
    )

    body = CampaignMessageScheduleQueryAttributes(
        strategy=CampaignMessageScheduleQueryStrategy.static,
        send_time=datetime(2026, 6, 9, 12, 0, 0, tzinfo=timezone.utc),
    )
    dumped = _serialize_request_body(body)
    # The datetime field is now a string, not a `datetime` object ...
    assert isinstance(dumped["send_time"], str)
    # ... and the whole payload round-trips through stdlib json (what httpx
    # uses) without raising.
    assert "2026-06-09T12:00:00" in _json_mod.dumps(dumped)


@pytest.mark.asyncio
async def test_static_literal_type_field_omittable_at_construction() -> None:
    """Lock in the type-default behavior: JSON:API resource classes have a
    `type: Literal["X"]` field that defaults to "X" at the class level.
    `model_dump(exclude_unset=True)` drops the default; the SDK's
    serializer re-injects it so the wire payload always carries `type`."""
    captured: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(_json.loads(request.content))
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    # Construct without passing `type=` — relies on codegen default.
    body = ProfileCreateQuery(
        data=ProfileCreateQueryResource(
            attributes=ProfileCreateQueryAttributes(email="x@y.com"),
        )
    )
    await client.Profiles.create_profile(body=body)
    # Wire payload still includes `type: profile`.
    assert captured[0]["data"]["type"] == "profile"
    await client.aclose()


@pytest.mark.asyncio
async def test_meta_fills_data_meta() -> None:
    # `update_profile`'s patch operations live in `data.meta`, not attributes.
    sent: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    await client.Profiles.update_profile(
        "P1",
        attributes={"first_name": "Ada"},
        meta={"patch_properties": {"unset": ["old_field"]}},
    )
    body = _json.loads(sent[0].content)
    assert body["data"]["type"] == "profile" and body["data"]["id"] == "P1"
    assert body["data"]["attributes"] == {"first_name": "Ada"}
    assert body["data"]["meta"] == {"patch_properties": {"unset": ["old_field"]}}

    # `meta=` on its own, and a misspelled key is refused before sending.
    await client.Profiles.update_profile("P1", meta={"patch_properties": {"unset": ["x"]}})
    assert _json.loads(sent[1].content)["data"]["meta"] == {"patch_properties": {"unset": ["x"]}}
    with pytest.raises(Exception, match="patch_propertys|Extra inputs"):
        await client.Profiles.update_profile("P1", meta={"patch_propertys": {}})  # type: ignore[typeddict-unknown-key]
    with pytest.raises(TypeError, match="not both"):
        await client.Profiles.update_profile("P1", body={"data": {}}, meta={"patch_properties": {}})
    assert len(sent) == 2
