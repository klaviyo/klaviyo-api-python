"""How requests are checked before they're sent, and responses as they're
parsed: unknown fields, enum values, static `type` tags, response shapes."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Annotated, Any, Literal

import httpx
import pytest
from pydantic import Field, ValidationError

from klaviyo_api import (
    FilterBuilder,
    KlaviyoClient,
    KlaviyoResponseValidationError,
    UnknownVariant,
)
from klaviyo_api._compat import OpenStrEnum, accept_unknown_enum_values
from klaviyo_api._decorators import (
    _build_body,
    _dump_request_model,
    _partial,
    _to_response,
)
from klaviyo_api._models import KlaviyoModel
from klaviyo_api._types import RawResponse
from klaviyo_api.apis.brands.models import GetBrandEmailDefaultResponseCollection
from klaviyo_api.apis.flows.models import MetricTrigger
from klaviyo_api.apis.forms.models import Animation, FormCreateQuery
from klaviyo_api.apis.profiles.models import (
    BulkProfileSuppressionsCreateJobResponseStatus,
    ProfileCreateQuery,
    ProfileCreateQueryAttributes,
    ProfileCreateQueryResource,
    ProfileLocation,
    StatusDateFilter,
)
from klaviyo_api.apis.segments.models import NoEmailMarketing
from klaviyo_api.apis.templates.models import HeaderBlockV1

Handler = Callable[[httpx.Request], httpx.Response]


def _client(handler: Handler, **kwargs: Any) -> KlaviyoClient:
    client = KlaviyoClient(api_key="pk_test", max_retries=0, **kwargs)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    return client


def _replying(body: Any, seen: list[httpx.Request] | None = None) -> Handler:
    def handler(request: httpx.Request) -> httpx.Response:
        if seen is not None:
            seen.append(request)
        return httpx.Response(200, json=body)

    return handler


# ─── Enums ────────────────────────────────────────────────────────────────


def test_an_enum_is_closed_unless_a_response_needs_it_open() -> None:
    with pytest.raises(ValueError):
        BulkProfileSuppressionsCreateJobResponseStatus("added-later")
    with accept_unknown_enum_values():
        new = BulkProfileSuppressionsCreateJobResponseStatus("added-later")
    assert new == "added-later"
    assert isinstance(new, BulkProfileSuppressionsCreateJobResponseStatus)


class _Color(OpenStrEnum):
    red = "red"


class _Shape(OpenStrEnum):
    square = "square"


class _Painted(KlaviyoModel):
    kind: _Color


class _Drawn(KlaviyoModel):
    kind: _Shape


class _Doc(KlaviyoModel):
    data: _Painted | _Drawn


def _parse(body: dict[str, Any]) -> Any:
    raw = RawResponse(200, httpx.Headers(), body)
    return _to_response(_Doc, raw, return_dict=False, nullable=False)


def test_a_union_picks_the_member_whose_enum_knows_the_value() -> None:
    # With enums open, "square" would fit `_Painted` too, and it comes first.
    assert type(_parse({"data": {"kind": "square"}}).data) is _Drawn
    assert type(_parse({"data": {"kind": "red"}}).data) is _Painted


def test_a_value_no_member_knows_still_parses() -> None:
    doc = _parse({"data": {"kind": "added-later"}})
    assert doc.data.kind == "added-later"


# ─── Unknown request fields ───────────────────────────────────────────────


def test_a_model_refuses_a_misspelled_field_nested_inside_it() -> None:
    with pytest.raises(ValidationError, match="citty"):
        ProfileCreateQueryAttributes(email="a@b.c", location={"citty": "Boston"})  # type: ignore[arg-type]


def test_parsing_keeps_unknown_fields_at_every_level() -> None:
    location = ProfileLocation.model_validate({"city": "Boston", "added_later": 1})
    assert location.model_extra == {"added_later": 1}


def test_flattened_attributes_refuse_a_misspelled_nested_field_before_sending() -> None:
    seen: list[httpx.Request] = []
    with (
        _client(_replying({"data": None}, seen)) as client,
        pytest.raises(ValidationError, match="citty"),
    ):
        client.Profiles.create_profile(
            attributes={"email": "a@b.c", "location": {"citty": "Boston"}}  # type: ignore[typeddict-unknown-key]
        )
    assert seen == []


# ─── Request bodies ───────────────────────────────────────────────────────


def test_a_typed_body_sends_its_static_type_tags() -> None:
    # Defaults aren't "set", so `exclude_unset` alone would drop them.
    assert _dump_request_model(MetricTrigger(id="M1")) == {"type": "metric", "id": "M1"}
    body = ProfileCreateQuery(
        data=ProfileCreateQueryResource(
            attributes=ProfileCreateQueryAttributes(email="a@b.c")
        )
    )
    assert _dump_request_model(body) == {
        "data": {"type": "profile", "attributes": {"email": "a@b.c"}}
    }


def test_a_relationships_only_body_still_sends_attributes() -> None:
    seen: list[httpx.Request] = []
    reply = {"data": {"type": "profile-bulk-export-job", "id": "J1", "attributes": {}}}
    with _client(_replying(reply, seen), dict_responses=True) as client:
        client.beta.Profiles.create_profile_bulk_export_job(
            relationships={"list": "L1"}
        )
    sent = json.loads(seen[0].content)["data"]
    assert sent["attributes"] == {}
    assert sent["relationships"]["list"] == {"data": {"type": "list", "id": "L1"}}


# ─── Response shapes ──────────────────────────────────────────────────────


def test_a_body_that_isnt_an_object_raises() -> None:
    with (
        _client(_replying([1, 2])) as client,
        pytest.raises(KlaviyoResponseValidationError, match="isn't a JSON object"),
    ):
        client.Accounts.get_account("A1")


def test_a_collection_whose_data_isnt_a_list_raises() -> None:
    with (
        _client(_replying({"data": {"type": "account", "id": "A1"}})) as client,
        pytest.raises(KlaviyoResponseValidationError, match="isn't a list"),
    ):
        client.Accounts.get_accounts()


def test_an_endpoint_the_spec_says_can_return_nothing_returns_none() -> None:
    with _client(_replying({"data": None})) as client:
        assert client.Campaigns.get_template_for_campaign_message("M1") is None


# ─── Transport and helpers ────────────────────────────────────────────────


def test_filter_any_takes_any_sequence_but_not_a_string() -> None:
    emails: list[str] = ["a@b.c", "d@e.f"]
    assert str(FilterBuilder().any("email", emails)) == str(
        FilterBuilder().any("email", ("a@b.c", "d@e.f"))
    )
    with pytest.raises(TypeError):
        FilterBuilder().any("email", "a@b.c")


# ─── Behaving like the legacy SDK ─────────────────────────────────────────

_SEGMENT = {
    "data": {
        "type": "segment",
        "id": "S1",
        "attributes": {
            "name": "VIP",
            "definition": {
                "condition_groups": [
                    {
                        "conditions": [
                            {"type": "profile-added-later", "threshold": 3},
                            {
                                "type": "profile-marketing-consent",
                                "consent": {
                                    "channel": "email",
                                    "can_receive_marketing": True,
                                    "consent_status": {
                                        "subscription": "any",
                                        "filters": None,
                                    },
                                },
                            },
                        ]
                    }
                ]
            },
            "created": "2026-01-01T00:00:00Z",
            "updated": "2026-01-01T00:00:00Z",
            "is_active": True,
            "is_processing": False,
            "is_starred": False,
        },
        "links": {"self": "x"},
    },
    "links": {"self": "x"},
}


def test_a_kind_of_object_added_after_the_release_parses() -> None:
    with _client(_replying(_SEGMENT)) as client:
        segment = client.Segments.get_segment("S1")
    conditions = segment.data.attributes.definition.condition_groups[0].conditions
    new, known = conditions
    assert isinstance(new, UnknownVariant)
    assert (new.type, new.model_extra) == ("profile-added-later", {"threshold": 3})
    assert type(known).__name__ == "ProfileMarketingConsentCondition"


def test_a_discriminated_union_takes_a_new_kind_too() -> None:
    block = {
        "content_type": "block",
        "type": "header",
        "data": None,
        "subblocks": [
            {"type": "header_link_bar_button", "content": "x"},
            {"type": "header_new", "z": 1},
        ],
    }
    with accept_unknown_enum_values():
        parsed = HeaderBlockV1.model_validate(block)
    assert [type(b).__name__ for b in parsed.subblocks or []] == [
        "HeaderLinkSubBlock",
        "UnknownVariant",
    ]


def test_a_list_that_may_be_null_takes_a_new_kind_too() -> None:
    status = {
        "subscription": "any",
        "filters": [
            {
                "field": "bounce_date",
                "filter": {"type": "existence", "operator": "is-set"},
            },
            {
                "field": "added_later_date",
                "filter": {"type": "existence", "operator": "is-set"},
            },
        ],
    }
    with accept_unknown_enum_values():
        parsed = NoEmailMarketing.model_validate(status)
    assert [type(f).__name__ for f in parsed.filters or []] == [
        "BounceDateFilter",
        "UnknownVariant",
    ]


def test_a_known_kind_that_its_model_rejects_still_fails() -> None:
    # Not hidden as an `UnknownVariant`: the fallback refuses the union's
    # own kinds (`KnownKinds`), so only a new kind falls back.
    def included(logo_width: Any) -> dict[str, Any]:
        return {
            "data": [],
            "included": [
                {
                    "type": "brand-logo",
                    "id": "42",
                    "attributes": {"width": logo_width},
                    "links": {"self": "x"},
                },
                {"type": "brand-sticker", "id": "7"},
            ],
        }

    with accept_unknown_enum_values():
        parsed = GetBrandEmailDefaultResponseCollection.model_validate(included(None))
        assert [type(i).__name__ for i in parsed.included or []] == [
            "BrandLogoResponseResource",
            "UnknownVariant",
        ]
        with pytest.raises(ValidationError, match="doesn't match its model"):
            GetBrandEmailDefaultResponseCollection.model_validate(included([]))


class _Square(KlaviyoModel):
    type: Literal["square"]
    side: int
    color: str


class _Circle(KlaviyoModel):
    type: Literal["circle"]
    radius: int


# A bare fallback, which takes any object: `_partial` must try it last.
_SHAPE: Any = _Square | _Circle | UnknownVariant


def test_a_sparse_known_kind_comes_back_as_its_model_not_the_fallback() -> None:
    sparse = _partial(_SHAPE, {"type": "square", "side": 2})
    assert isinstance(sparse, _Square)
    assert sparse.side == 2
    new = _partial(_SHAPE, {"type": "triangle", "corners": 3})
    assert isinstance(new, UnknownVariant)


class _Filter(KlaviyoModel):
    type: Literal["string"]
    value: str


class _GenderCondition(KlaviyoModel):
    type: Literal["gender"]
    filter: _Filter


class _AgeCondition(KlaviyoModel):
    type: Literal["age"]
    years: int


class _AudienceAttributes(KlaviyoModel):
    condition: _GenderCondition | _AgeCondition


class _Audience(KlaviyoModel):
    type: Annotated[Literal["audience"], Field()] = "audience"
    attributes: _AudienceAttributes


class _AudienceQuery(KlaviyoModel):
    data: _Audience


def test_attributes_fill_a_one_value_type_inside_a_union_member() -> None:
    # The generated `TypedDict`s let a nested model's only `type` be left
    # out; the member of a union is chosen by the `type` the caller gives.
    attributes = {"condition": {"type": "gender", "filter": {"value": "likely_female"}}}
    payload = _build_body(
        _AudienceQuery, None, resource_type="audience", attributes=attributes
    )
    assert payload["data"]["attributes"]["condition"]["filter"] == {
        "type": "string",
        "value": "likely_female",
    }
    assert "type" not in attributes["condition"]["filter"]  # the caller's dict


def test_a_null_for_a_defaulted_property_named_type_parses() -> None:
    # `Animation.type` is a setting with several values, not a union's tag,
    # so a response may send `null` for it, as for any defaulted field.
    assert Animation.model_validate({"type": None}).type is None


def test_unknown_variant_is_only_a_fallback() -> None:
    # Outside the fallback pass it matches nothing, so it can't take an
    # object a known kind would match, or stand in for one in a request.
    with pytest.raises(ValidationError):
        UnknownVariant.model_validate({"type": "profile-marketing-consent"})


def test_page_cursor_takes_a_links_next_url() -> None:
    seen: list[httpx.Request] = []
    next_url = (
        "https://a.klaviyo.com/api/profiles?page%5Bcursor%5D=bmV4dA&page%5Bsize%5D=20"
    )
    with _client(_replying({"data": []}, seen), dict_responses=True) as client:
        client.Profiles.get_profiles(page_cursor=next_url)
        client.Profiles.get_profiles(page_cursor="bmV4dA")
    assert [r.url.params["page[cursor]"] for r in seen] == ["bmV4dA", "bmV4dA"]


def test_there_is_no_timeout_by_default() -> None:
    seen: list[httpx.Request] = []
    with _client(_replying({"data": []}, seen), dict_responses=True) as client:
        client.Accounts.get_accounts()
        client.Accounts.get_accounts(request_options={"timeout": 5.0})
    assert set(seen[0].extensions["timeout"].values()) == {None}
    assert seen[1].extensions["timeout"]["read"] == 5.0


def test_a_related_resource_the_spec_lets_be_null_comes_back_as_none() -> None:
    # The spec's `GetAudienceResponse` lets `data` be null (a message with no
    # audience); `title_inject.py` merges it into the compound document,
    # whose `data` can't be, so the generator reads the flag it leaves.
    with _client(_replying({"data": None})) as client:
        assert client.Campaigns.get_audience_for_campaign_message("M1") is None
        assert client.Metrics.get_custom_metric_for_mapped_metric("revenue") is None


def test_a_new_kind_that_shares_its_type_with_known_ones_parses() -> None:
    # The seven date filters are all `type: "date"`, so `type` can't tell a
    # new one from a malformed known one: the fallback takes it. (A new
    # operator alone still parses as a known filter: response enums are open.)
    new = {"type": "date", "period": "last-quarter"}
    with accept_unknown_enum_values():
        parsed = StatusDateFilter.model_validate({"field": "status_date", "filter": new})
    assert isinstance(parsed.filter, UnknownVariant)
    assert parsed.filter.model_extra == {"period": "last-quarter"}


def test_a_sparse_included_resource_of_a_known_kind_stays_typed() -> None:
    # The fieldset left out the logo's attributes and links: still the logo
    # model, from inside the discriminated union of known kinds.
    sparse = {"data": [], "included": [{"type": "brand-logo", "id": "42"}]}
    parsed = _partial(GetBrandEmailDefaultResponseCollection, sparse)
    (logo,) = parsed.included
    assert type(logo).__name__ == "BrandLogoResponseResource"
    assert logo.id == "42"


def test_a_tag_that_isnt_a_string_fails_as_a_validation_error() -> None:
    body = {"data": [], "included": [{"type": ["brand-logo"], "id": "42"}]}
    with accept_unknown_enum_values(), pytest.raises(ValidationError):
        GetBrandEmailDefaultResponseCollection.model_validate(body)


def test_attributes_fill_a_type_but_not_other_required_one_value_fields() -> None:
    # A new form's `status` can only be "draft", but the model requires it,
    # so the SDK doesn't fill it in the way it fills a `type`.
    attributes: dict[str, Any] = {"name": "Signup", "ab_test": False, "definition": {"versions": []}}
    with pytest.raises(ValidationError, match="status"):
        _build_body(FormCreateQuery, None, resource_type="form", attributes=attributes)
    payload = _build_body(
        FormCreateQuery, None, resource_type="form", attributes={**attributes, "status": "draft"}
    )
    assert payload["data"]["type"] == "form"
    assert payload["data"]["attributes"]["status"] == "draft"
