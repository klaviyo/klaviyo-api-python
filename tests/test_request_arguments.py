"""The flattened request-body arguments (`attributes=`, `relationships=`,
`id=`, `ids=`), the `body=` dict path, and `request_options=`."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any, Callable

import httpx
import pytest
from pydantic import ValidationError

from klaviyo_api import AsyncKlaviyoClient, KlaviyoClient
from klaviyo_api.apis.profiles.models import ProfileCreateQueryAttributes

Handler = Callable[[httpx.Request], httpx.Response]


def _sync(handler: Handler, **kwargs: Any) -> KlaviyoClient[dict[str, Any]]:
    client = KlaviyoClient(api_key="pk_test", max_retries=0, dict_responses=True, **kwargs)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    return client


def _async(handler: Handler) -> AsyncKlaviyoClient[dict[str, Any]]:
    client = AsyncKlaviyoClient(api_key="pk_test", max_retries=0, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    return client


def _recorder() -> tuple[list[httpx.Request], Handler]:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"data": {"type": "x", "id": "1"}})

    return seen, handler


def _sent(request: httpx.Request) -> Any:
    return json.loads(request.content)


# ─── attributes= ──────────────────────────────────────────────────────────


def test_attributes_builds_the_document_with_its_type() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Profiles.create_profile(attributes={"email": "ada@example.com"})
    assert _sent(seen[0]) == {
        "data": {"type": "profile", "attributes": {"email": "ada@example.com"}}
    }
    assert seen[0].headers["content-type"] == "application/vnd.api+json"


def test_attributes_takes_the_pydantic_model_too() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Profiles.create_profile(
            attributes=ProfileCreateQueryAttributes(email="ada@example.com")
        )
    assert _sent(seen[0])["data"]["attributes"] == {"email": "ada@example.com"}


def test_attributes_renders_datetimes() -> None:
    seen, handler = _recorder()
    when = datetime(2026, 12, 9, 12, 0, tzinfo=timezone.utc)
    with _sync(handler) as client:
        client.Events.create_event(
            attributes={
                "properties": {},
                "time": when,
                "metric": {"data": {"attributes": {"name": "Viewed"}}},
                "profile": {"data": {"attributes": {"email": "ada@example.com"}}},
            }
        )
    sent = _sent(seen[0])["data"]["attributes"]
    assert sent["time"].startswith("2026-12-09T12:00:00")
    # Nested resources get their `type` too.
    assert sent["metric"]["data"]["type"] == "metric"
    assert sent["profile"]["data"]["type"] == "profile"


def test_a_misspelled_attribute_raises_before_sending() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client, pytest.raises(ValidationError, match="emial"):
        client.Profiles.create_profile(attributes={"emial": "ada@example.com"})  # type: ignore[typeddict-unknown-key]
    assert seen == []


def test_a_missing_required_body_raises() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client, pytest.raises(TypeError, match="needs a request body"):
        client.Profiles.create_profile()
    assert seen == []


def test_body_and_attributes_together_raise() -> None:
    _, handler = _recorder()
    with _sync(handler) as client, pytest.raises(TypeError, match="not both"):
        client.Profiles.create_profile(
            {"data": {"type": "profile", "attributes": {}}},
            attributes={"email": "ada@example.com"},
        )


# ─── Updates by ID ────────────────────────────────────────────────────────


def test_update_fills_data_id_from_the_path() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Profiles.update_profile("P1", attributes={"first_name": "Ada"})
    assert seen[0].method == "PATCH"
    assert seen[0].url.path == "/api/profiles/P1"
    assert _sent(seen[0]) == {
        "data": {"type": "profile", "id": "P1", "attributes": {"first_name": "Ada"}}
    }


def test_update_sends_an_explicit_none_to_clear_a_field() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Profiles.update_profile("P1", attributes={"first_name": None})
    assert _sent(seen[0])["data"]["attributes"] == {"first_name": None}


def test_update_fills_data_id_in_a_dict_body() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Profiles.update_profile("P1", {"data": {"attributes": {"first_name": "Ada"}}})
    assert _sent(seen[0]) == {
        "data": {"type": "profile", "id": "P1", "attributes": {"first_name": "Ada"}}
    }


def test_update_refuses_a_body_for_another_resource() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client, pytest.raises(ValueError, match="doesn't match"):
        client.Profiles.update_profile(
            "P1", {"data": {"type": "profile", "id": "P2", "attributes": {}}}
        )
    assert seen == []


# ─── relationships=, id= and ids= ─────────────────────────────────────────


def test_relationships_take_plain_ids() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Tags.create_tag(
            attributes={"name": "VIP"}, relationships={"tag-group": "G1"}
        )
    assert _sent(seen[0])["data"]["relationships"] == {
        "tag-group": {"data": {"type": "tag-group", "id": "G1"}}
    }


def test_to_many_relationships_take_a_list() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Campaigns.create_campaign(
            attributes={"definition": {"name": "Spring sale"}},
            relationships={"tags": ["t1", "t2"]},
        )
    assert _sent(seen[0])["data"]["relationships"] == {
        "tags": {"data": [{"type": "tag", "id": "t1"}, {"type": "tag", "id": "t2"}]}
    }


def test_an_unknown_relationship_raises() -> None:
    _, handler = _recorder()
    with _sync(handler) as client, pytest.raises(TypeError, match="unknown relationship"):
        client.Tags.create_tag(attributes={"name": "VIP"}, relationships={"tag-groups": "G1"})  # type: ignore[typeddict-unknown-key]


def test_id_for_a_body_that_names_its_resource() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Campaigns.send_campaign(id="C1")
    assert seen[0].url.path == "/api/campaign-send-jobs"
    assert _sent(seen[0]) == {"data": {"type": "campaign-send-job", "id": "C1"}}


def test_ids_for_a_relationship_endpoint() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Lists.add_profiles_to_list("L1", ids=["p1", "p2"])
    assert _sent(seen[0]) == {
        "data": [{"type": "profile", "id": "p1"}, {"type": "profile", "id": "p2"}]
    }


def test_ids_refuses_a_bare_string() -> None:
    _, handler = _recorder()
    with _sync(handler) as client, pytest.raises(TypeError, match="list of IDs"):
        client.Lists.add_profiles_to_list("L1", ids="p1")


# ─── body= ────────────────────────────────────────────────────────────────


def test_dict_body_gets_missing_types_and_keeps_unknown_fields() -> None:
    seen, handler = _recorder()
    body = {"data": {"attributes": {"email": "ada@example.com", "brand_new_field": 1}}}
    with _sync(handler) as client:
        client.Profiles.create_profile(body)
    assert _sent(seen[0]) == {
        "data": {
            "type": "profile",
            "attributes": {"email": "ada@example.com", "brand_new_field": 1},
        }
    }
    # The caller's dict is left alone.
    assert "type" not in body["data"]


def test_dict_body_renders_datetimes() -> None:
    seen, handler = _recorder()
    when = datetime(2026, 12, 9, tzinfo=timezone.utc)
    with _sync(handler) as client:
        client.Profiles.create_profile(
            {"data": {"attributes": {"email": "a@b.c", "properties": {"seen": when}}}}
        )
    assert _sent(seen[0])["data"]["attributes"]["properties"]["seen"].startswith("2026-12-09")


# ─── request_options= ─────────────────────────────────────────────────────


def test_request_options_headers_and_timeout() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client:
        client.Accounts.get_account(
            "1",
            request_options={"headers": {"X-Trace": "abc", "Authorization": "nope"}, "timeout": 5.0},
        )
    assert seen[0].headers["x-trace"] == "abc"
    # Auth and revision can't be overridden per call.
    assert seen[0].headers["authorization"] == "Klaviyo-API-Key pk_test"
    assert seen[0].extensions["timeout"]["read"] == 5.0


def test_request_options_header_replaces_a_default_header_of_another_case() -> None:
    seen, handler = _recorder()
    with _sync(handler, default_headers={"x-trace": "default"}) as client:
        client.Accounts.get_account("1", request_options={"headers": {"X-Trace": "call"}})
    assert seen[0].headers.get_list("x-trace") == ["call"]


def test_request_options_max_retries() -> None:
    calls: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        return httpx.Response(503, json={"errors": []})

    with _sync(handler) as client:
        client._transport._sleep_for = lambda *_a: 0.0  # type: ignore[method-assign]
        with pytest.raises(Exception):
            client.Accounts.get_accounts(request_options={"max_retries": 2})
    assert len(calls) == 3


# ─── async ────────────────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_async_client_builds_the_same_documents() -> None:
    seen, handler = _recorder()
    async with _async(handler) as client:
        await client.Profiles.update_profile("P1", attributes={"first_name": "Ada"})
        await client.Lists.add_profiles_to_list("L1", ids=["p1"])
    assert _sent(seen[0]) == {
        "data": {"type": "profile", "id": "P1", "attributes": {"first_name": "Ada"}}
    }
    assert _sent(seen[1]) == {"data": [{"type": "profile", "id": "p1"}]}


def test_upload_refuses_a_path_string() -> None:
    seen, handler = _recorder()
    with _sync(handler) as client, pytest.raises(TypeError, match="not a path"):
        client.Images.upload_image_from_file(file="logo.png", name="logo")  # type: ignore[arg-type]
    assert seen == []
