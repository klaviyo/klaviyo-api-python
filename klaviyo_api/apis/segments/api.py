# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _deprecated_alias,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    GetFlowResponseCollection,
    GetSegmentFlowTriggersRelationshipsResponseCollection,
    GetSegmentListResponseCollection,
    GetSegmentMemberResponseCollection,
    GetSegmentMemberResponseCollectionItem,
    GetSegmentProfilesRelationshipsResponseCollection,
    GetSegmentRetrieveResponse,
    GetSegmentTagsRelationshipsResponseCollection,
    GetTagResponseCollection,
    PatchSegmentPartialUpdateResponse,
    PostSegmentCreateResponse,
    ProfileResourceIdentifier,
    SegmentCreateQuery,
    SegmentCreateQueryAttributes,
    SegmentListResponseResource,
    SegmentPartialUpdateQuery,
    SegmentPartialUpdateQueryAttributes,
)

from .params import (
    CreateSegmentAttributes,
    UpdateSegmentAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_FlowFields = Literal[
    "archived", "created", "id", "name", "status", "trigger_type", "updated"
]
_SegmentFields = Literal[
    "created",
    "definition",
    "definition.condition_groups",
    "id",
    "is_active",
    "is_processing",
    "is_starred",
    "name",
    "updated",
]
_TagFields = Literal["id", "name"]


class AsyncSegments(Generic[_D]):
    """Klaviyo Segments endpoints. Accessed as `client.Segments` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_segment(
        self,
        body: SegmentCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateSegmentAttributes
        | SegmentCreateQueryAttributes
        | None = None,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSegmentCreateResponse | _D | None:
        """Create Segment.

        Create a segment.

        Scopes: `segments:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/segments"
        params: dict[str, Any] = {}
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
        payload = _build_body(
            SegmentCreateQuery,
            body,
            resource_type="segment",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostSegmentCreateResponse | _D | None",
            _to_response(
                PostSegmentCreateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_segment,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/segments",
            summary="Create Segment",
            description="Create a segment.",
            scopes=("segments:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    async def delete_segment(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Segment.

        Delete a segment with the given segment ID.

        Scopes: `segments:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/segments/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_segment,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/segments/{id}",
            summary="Delete Segment",
            description="Delete a segment with the given segment ID.",
            scopes=("segments:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flows_triggered_by_segment(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowResponseCollection | _D:
        """Get Flows Triggered by Segment.

        Get all flows where the given segment ID is being used as the trigger.

        Scopes: `flows:read`, `segments:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/segments/{_path_segment(id)}/flow-triggers"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowResponseCollection | _D",
            _to_response(
                GetFlowResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_flows_triggered_by_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}/flow-triggers",
            summary="Get Flows Triggered by Segment",
            description="Get all flows where the given segment ID is being used as the trigger.",
            scopes=("flows:read", "segments:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_triggers_for_segment = _deprecated_alias(
        "get_flow_triggers_for_segment", "get_flows_triggered_by_segment"
    )
    get_segment_flow_triggers = _deprecated_alias(
        "get_segment_flow_triggers", "get_flows_triggered_by_segment"
    )

    async def get_ids_for_flows_triggered_by_segment(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentFlowTriggersRelationshipsResponseCollection | _D:
        """Get IDs for Flows Triggered by Segment.

        Get the IDs of all flows where the given segment is being used as the trigger.

        Scopes: `flows:read`, `segments:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/segments/{_path_segment(id)}/relationships/flow-triggers"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetSegmentFlowTriggersRelationshipsResponseCollection | _D",
            _to_response(
                GetSegmentFlowTriggersRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_ids_for_flows_triggered_by_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}/relationships/flow-triggers",
            summary="Get IDs for Flows Triggered by Segment",
            description="Get the IDs of all flows where the given segment is being used as the trigger.",
            scopes=("flows:read", "segments:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_trigger_ids_for_segment = _deprecated_alias(
        "get_flow_trigger_ids_for_segment", "get_ids_for_flows_triggered_by_segment"
    )
    get_segment_relationships_flow_triggers = _deprecated_alias(
        "get_segment_relationships_flow_triggers",
        "get_ids_for_flows_triggered_by_segment",
    )

    async def get_profile_ids_for_segment(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile_id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentProfilesRelationshipsResponseCollection | _D:
        """Get Profile IDs for Segment.

        Get all profile membership relationships for the given segment ID.

        Scopes: `profiles:read`, `segments:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/segments/{_path_segment(id)}/relationships/profiles"
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSegmentProfilesRelationshipsResponseCollection | _D",
            _to_response(
                GetSegmentProfilesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profile_ids_for_segment(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile_id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetSegmentProfilesRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/segments/{id}/relationships/profiles`, calling `get_profile_ids_for_segment`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profile_ids_for_segment(
                id=id,
                filter=filter,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_profile_ids_for_segment_items(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile_id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileResourceIdentifier | _D]:
        """Iterate every resource of `/api/segments/{id}/relationships/profiles`, across pages: the
        items of each page `iter_profile_ids_for_segment` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profile_ids_for_segment`).
        """
        async for page in self.iter_profile_ids_for_segment(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profile_ids_for_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}/relationships/profiles",
            summary="Get Profile IDs for Segment",
            description="Get all profile membership relationships for the given segment ID.",
            scopes=("profiles:read", "segments:read"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "profile_id": {"operators": ["any", "equals"]},
                "email": {"operators": ["any", "equals"]},
                "phone_number": {"operators": ["any", "equals"]},
                "push_token": {"operators": ["any", "equals"]},
                "_kx": {"operators": ["equals"]},
                "joined_group_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_segment_relationships_profiles = _deprecated_alias(
        "get_segment_relationships_profiles", "get_profile_ids_for_segment"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profiles_for_segment(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "hashed_email",
                    "hashed_phone_number",
                    "id",
                    "image",
                    "joined_group_at",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "predictive_analytics",
                    "predictive_analytics.average_days_between_orders",
                    "predictive_analytics.average_order_value",
                    "predictive_analytics.churn_probability",
                    "predictive_analytics.discount_affinity",
                    "predictive_analytics.discount_affinity.is_control",
                    "predictive_analytics.discount_affinity.predicted_rank",
                    "predictive_analytics.expected_date_of_next_order",
                    "predictive_analytics.historic_clv",
                    "predictive_analytics.historic_number_of_orders",
                    "predictive_analytics.predicted_clv",
                    "predictive_analytics.predicted_number_of_orders",
                    "predictive_analytics.ranked_channel_affinity",
                    "predictive_analytics.total_clv",
                    "properties",
                    "subscriptions",
                    "subscriptions.data_sharing_and_selling",
                    "subscriptions.data_sharing_and_selling.can_receive",
                    "subscriptions.data_sharing_and_selling.consent",
                    "subscriptions.data_sharing_and_selling.consent_timestamp",
                    "subscriptions.data_sharing_and_selling.created_timestamp",
                    "subscriptions.data_sharing_and_selling.last_updated",
                    "subscriptions.data_sharing_and_selling.metadata",
                    "subscriptions.data_sharing_and_selling.valid_until",
                    "subscriptions.email",
                    "subscriptions.email.click_tracking",
                    "subscriptions.email.click_tracking.can_receive",
                    "subscriptions.email.click_tracking.consent",
                    "subscriptions.email.click_tracking.consent_timestamp",
                    "subscriptions.email.click_tracking.created_timestamp",
                    "subscriptions.email.click_tracking.last_updated",
                    "subscriptions.email.click_tracking.metadata",
                    "subscriptions.email.click_tracking.valid_until",
                    "subscriptions.email.marketing",
                    "subscriptions.email.marketing.can_receive_email_marketing",
                    "subscriptions.email.marketing.consent",
                    "subscriptions.email.marketing.consent_timestamp",
                    "subscriptions.email.marketing.custom_method_detail",
                    "subscriptions.email.marketing.double_optin",
                    "subscriptions.email.marketing.last_updated",
                    "subscriptions.email.marketing.list_suppressions",
                    "subscriptions.email.marketing.method",
                    "subscriptions.email.marketing.method_detail",
                    "subscriptions.email.marketing.suppression",
                    "subscriptions.email.open_tracking",
                    "subscriptions.email.open_tracking.can_receive",
                    "subscriptions.email.open_tracking.consent",
                    "subscriptions.email.open_tracking.consent_timestamp",
                    "subscriptions.email.open_tracking.created_timestamp",
                    "subscriptions.email.open_tracking.last_updated",
                    "subscriptions.email.open_tracking.metadata",
                    "subscriptions.email.open_tracking.valid_until",
                    "subscriptions.mobile_push",
                    "subscriptions.mobile_push.marketing",
                    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
                    "subscriptions.mobile_push.marketing.consent",
                    "subscriptions.mobile_push.marketing.consent_timestamp",
                    "subscriptions.sms",
                    "subscriptions.sms.marketing",
                    "subscriptions.sms.marketing.can_receive_sms_marketing",
                    "subscriptions.sms.marketing.consent",
                    "subscriptions.sms.marketing.consent_timestamp",
                    "subscriptions.sms.marketing.last_updated",
                    "subscriptions.sms.marketing.method",
                    "subscriptions.sms.marketing.method_detail",
                    "subscriptions.sms.transactional",
                    "subscriptions.sms.transactional.can_receive_sms_transactional",
                    "subscriptions.sms.transactional.consent",
                    "subscriptions.sms.transactional.consent_timestamp",
                    "subscriptions.sms.transactional.last_updated",
                    "subscriptions.sms.transactional.method",
                    "subscriptions.sms.transactional.method_detail",
                    "subscriptions.whatsapp",
                    "subscriptions.whatsapp.conversational",
                    "subscriptions.whatsapp.conversational.can_receive",
                    "subscriptions.whatsapp.conversational.consent",
                    "subscriptions.whatsapp.conversational.consent_timestamp",
                    "subscriptions.whatsapp.conversational.created_timestamp",
                    "subscriptions.whatsapp.conversational.last_updated",
                    "subscriptions.whatsapp.conversational.metadata",
                    "subscriptions.whatsapp.conversational.phone_number",
                    "subscriptions.whatsapp.conversational.valid_until",
                    "subscriptions.whatsapp.marketing",
                    "subscriptions.whatsapp.marketing.can_receive",
                    "subscriptions.whatsapp.marketing.consent",
                    "subscriptions.whatsapp.marketing.consent_timestamp",
                    "subscriptions.whatsapp.marketing.created_timestamp",
                    "subscriptions.whatsapp.marketing.last_updated",
                    "subscriptions.whatsapp.marketing.metadata",
                    "subscriptions.whatsapp.marketing.phone_number",
                    "subscriptions.whatsapp.marketing.valid_until",
                    "subscriptions.whatsapp.transactional",
                    "subscriptions.whatsapp.transactional.can_receive",
                    "subscriptions.whatsapp.transactional.consent",
                    "subscriptions.whatsapp.transactional.consent_timestamp",
                    "subscriptions.whatsapp.transactional.created_timestamp",
                    "subscriptions.whatsapp.transactional.last_updated",
                    "subscriptions.whatsapp.transactional.metadata",
                    "subscriptions.whatsapp.transactional.phone_number",
                    "subscriptions.whatsapp.transactional.valid_until",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile_id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentMemberResponseCollection | _D:
        """Get Profiles for Segment.

        Get all profiles within a segment with the given segment ID.

        Scopes: `profiles:read`, `segments:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/segments/{_path_segment(id)}/profiles"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSegmentMemberResponseCollection | _D",
            _to_response(
                GetSegmentMemberResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profiles_for_segment(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "hashed_email",
                    "hashed_phone_number",
                    "id",
                    "image",
                    "joined_group_at",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "predictive_analytics",
                    "predictive_analytics.average_days_between_orders",
                    "predictive_analytics.average_order_value",
                    "predictive_analytics.churn_probability",
                    "predictive_analytics.discount_affinity",
                    "predictive_analytics.discount_affinity.is_control",
                    "predictive_analytics.discount_affinity.predicted_rank",
                    "predictive_analytics.expected_date_of_next_order",
                    "predictive_analytics.historic_clv",
                    "predictive_analytics.historic_number_of_orders",
                    "predictive_analytics.predicted_clv",
                    "predictive_analytics.predicted_number_of_orders",
                    "predictive_analytics.ranked_channel_affinity",
                    "predictive_analytics.total_clv",
                    "properties",
                    "subscriptions",
                    "subscriptions.data_sharing_and_selling",
                    "subscriptions.data_sharing_and_selling.can_receive",
                    "subscriptions.data_sharing_and_selling.consent",
                    "subscriptions.data_sharing_and_selling.consent_timestamp",
                    "subscriptions.data_sharing_and_selling.created_timestamp",
                    "subscriptions.data_sharing_and_selling.last_updated",
                    "subscriptions.data_sharing_and_selling.metadata",
                    "subscriptions.data_sharing_and_selling.valid_until",
                    "subscriptions.email",
                    "subscriptions.email.click_tracking",
                    "subscriptions.email.click_tracking.can_receive",
                    "subscriptions.email.click_tracking.consent",
                    "subscriptions.email.click_tracking.consent_timestamp",
                    "subscriptions.email.click_tracking.created_timestamp",
                    "subscriptions.email.click_tracking.last_updated",
                    "subscriptions.email.click_tracking.metadata",
                    "subscriptions.email.click_tracking.valid_until",
                    "subscriptions.email.marketing",
                    "subscriptions.email.marketing.can_receive_email_marketing",
                    "subscriptions.email.marketing.consent",
                    "subscriptions.email.marketing.consent_timestamp",
                    "subscriptions.email.marketing.custom_method_detail",
                    "subscriptions.email.marketing.double_optin",
                    "subscriptions.email.marketing.last_updated",
                    "subscriptions.email.marketing.list_suppressions",
                    "subscriptions.email.marketing.method",
                    "subscriptions.email.marketing.method_detail",
                    "subscriptions.email.marketing.suppression",
                    "subscriptions.email.open_tracking",
                    "subscriptions.email.open_tracking.can_receive",
                    "subscriptions.email.open_tracking.consent",
                    "subscriptions.email.open_tracking.consent_timestamp",
                    "subscriptions.email.open_tracking.created_timestamp",
                    "subscriptions.email.open_tracking.last_updated",
                    "subscriptions.email.open_tracking.metadata",
                    "subscriptions.email.open_tracking.valid_until",
                    "subscriptions.mobile_push",
                    "subscriptions.mobile_push.marketing",
                    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
                    "subscriptions.mobile_push.marketing.consent",
                    "subscriptions.mobile_push.marketing.consent_timestamp",
                    "subscriptions.sms",
                    "subscriptions.sms.marketing",
                    "subscriptions.sms.marketing.can_receive_sms_marketing",
                    "subscriptions.sms.marketing.consent",
                    "subscriptions.sms.marketing.consent_timestamp",
                    "subscriptions.sms.marketing.last_updated",
                    "subscriptions.sms.marketing.method",
                    "subscriptions.sms.marketing.method_detail",
                    "subscriptions.sms.transactional",
                    "subscriptions.sms.transactional.can_receive_sms_transactional",
                    "subscriptions.sms.transactional.consent",
                    "subscriptions.sms.transactional.consent_timestamp",
                    "subscriptions.sms.transactional.last_updated",
                    "subscriptions.sms.transactional.method",
                    "subscriptions.sms.transactional.method_detail",
                    "subscriptions.whatsapp",
                    "subscriptions.whatsapp.conversational",
                    "subscriptions.whatsapp.conversational.can_receive",
                    "subscriptions.whatsapp.conversational.consent",
                    "subscriptions.whatsapp.conversational.consent_timestamp",
                    "subscriptions.whatsapp.conversational.created_timestamp",
                    "subscriptions.whatsapp.conversational.last_updated",
                    "subscriptions.whatsapp.conversational.metadata",
                    "subscriptions.whatsapp.conversational.phone_number",
                    "subscriptions.whatsapp.conversational.valid_until",
                    "subscriptions.whatsapp.marketing",
                    "subscriptions.whatsapp.marketing.can_receive",
                    "subscriptions.whatsapp.marketing.consent",
                    "subscriptions.whatsapp.marketing.consent_timestamp",
                    "subscriptions.whatsapp.marketing.created_timestamp",
                    "subscriptions.whatsapp.marketing.last_updated",
                    "subscriptions.whatsapp.marketing.metadata",
                    "subscriptions.whatsapp.marketing.phone_number",
                    "subscriptions.whatsapp.marketing.valid_until",
                    "subscriptions.whatsapp.transactional",
                    "subscriptions.whatsapp.transactional.can_receive",
                    "subscriptions.whatsapp.transactional.consent",
                    "subscriptions.whatsapp.transactional.consent_timestamp",
                    "subscriptions.whatsapp.transactional.created_timestamp",
                    "subscriptions.whatsapp.transactional.last_updated",
                    "subscriptions.whatsapp.transactional.metadata",
                    "subscriptions.whatsapp.transactional.phone_number",
                    "subscriptions.whatsapp.transactional.valid_until",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile_id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetSegmentMemberResponseCollection | _D]:
        """Iterate every page of `/api/segments/{id}/profiles`, calling `get_profiles_for_segment`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profiles_for_segment(
                id=id,
                additional_fields_profile=additional_fields_profile,
                fields_profile=fields_profile,
                filter=filter,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_profiles_for_segment_items(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this segment. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "hashed_email",
                    "hashed_phone_number",
                    "id",
                    "image",
                    "joined_group_at",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "predictive_analytics",
                    "predictive_analytics.average_days_between_orders",
                    "predictive_analytics.average_order_value",
                    "predictive_analytics.churn_probability",
                    "predictive_analytics.discount_affinity",
                    "predictive_analytics.discount_affinity.is_control",
                    "predictive_analytics.discount_affinity.predicted_rank",
                    "predictive_analytics.expected_date_of_next_order",
                    "predictive_analytics.historic_clv",
                    "predictive_analytics.historic_number_of_orders",
                    "predictive_analytics.predicted_clv",
                    "predictive_analytics.predicted_number_of_orders",
                    "predictive_analytics.ranked_channel_affinity",
                    "predictive_analytics.total_clv",
                    "properties",
                    "subscriptions",
                    "subscriptions.data_sharing_and_selling",
                    "subscriptions.data_sharing_and_selling.can_receive",
                    "subscriptions.data_sharing_and_selling.consent",
                    "subscriptions.data_sharing_and_selling.consent_timestamp",
                    "subscriptions.data_sharing_and_selling.created_timestamp",
                    "subscriptions.data_sharing_and_selling.last_updated",
                    "subscriptions.data_sharing_and_selling.metadata",
                    "subscriptions.data_sharing_and_selling.valid_until",
                    "subscriptions.email",
                    "subscriptions.email.click_tracking",
                    "subscriptions.email.click_tracking.can_receive",
                    "subscriptions.email.click_tracking.consent",
                    "subscriptions.email.click_tracking.consent_timestamp",
                    "subscriptions.email.click_tracking.created_timestamp",
                    "subscriptions.email.click_tracking.last_updated",
                    "subscriptions.email.click_tracking.metadata",
                    "subscriptions.email.click_tracking.valid_until",
                    "subscriptions.email.marketing",
                    "subscriptions.email.marketing.can_receive_email_marketing",
                    "subscriptions.email.marketing.consent",
                    "subscriptions.email.marketing.consent_timestamp",
                    "subscriptions.email.marketing.custom_method_detail",
                    "subscriptions.email.marketing.double_optin",
                    "subscriptions.email.marketing.last_updated",
                    "subscriptions.email.marketing.list_suppressions",
                    "subscriptions.email.marketing.method",
                    "subscriptions.email.marketing.method_detail",
                    "subscriptions.email.marketing.suppression",
                    "subscriptions.email.open_tracking",
                    "subscriptions.email.open_tracking.can_receive",
                    "subscriptions.email.open_tracking.consent",
                    "subscriptions.email.open_tracking.consent_timestamp",
                    "subscriptions.email.open_tracking.created_timestamp",
                    "subscriptions.email.open_tracking.last_updated",
                    "subscriptions.email.open_tracking.metadata",
                    "subscriptions.email.open_tracking.valid_until",
                    "subscriptions.mobile_push",
                    "subscriptions.mobile_push.marketing",
                    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
                    "subscriptions.mobile_push.marketing.consent",
                    "subscriptions.mobile_push.marketing.consent_timestamp",
                    "subscriptions.sms",
                    "subscriptions.sms.marketing",
                    "subscriptions.sms.marketing.can_receive_sms_marketing",
                    "subscriptions.sms.marketing.consent",
                    "subscriptions.sms.marketing.consent_timestamp",
                    "subscriptions.sms.marketing.last_updated",
                    "subscriptions.sms.marketing.method",
                    "subscriptions.sms.marketing.method_detail",
                    "subscriptions.sms.transactional",
                    "subscriptions.sms.transactional.can_receive_sms_transactional",
                    "subscriptions.sms.transactional.consent",
                    "subscriptions.sms.transactional.consent_timestamp",
                    "subscriptions.sms.transactional.last_updated",
                    "subscriptions.sms.transactional.method",
                    "subscriptions.sms.transactional.method_detail",
                    "subscriptions.whatsapp",
                    "subscriptions.whatsapp.conversational",
                    "subscriptions.whatsapp.conversational.can_receive",
                    "subscriptions.whatsapp.conversational.consent",
                    "subscriptions.whatsapp.conversational.consent_timestamp",
                    "subscriptions.whatsapp.conversational.created_timestamp",
                    "subscriptions.whatsapp.conversational.last_updated",
                    "subscriptions.whatsapp.conversational.metadata",
                    "subscriptions.whatsapp.conversational.phone_number",
                    "subscriptions.whatsapp.conversational.valid_until",
                    "subscriptions.whatsapp.marketing",
                    "subscriptions.whatsapp.marketing.can_receive",
                    "subscriptions.whatsapp.marketing.consent",
                    "subscriptions.whatsapp.marketing.consent_timestamp",
                    "subscriptions.whatsapp.marketing.created_timestamp",
                    "subscriptions.whatsapp.marketing.last_updated",
                    "subscriptions.whatsapp.marketing.metadata",
                    "subscriptions.whatsapp.marketing.phone_number",
                    "subscriptions.whatsapp.marketing.valid_until",
                    "subscriptions.whatsapp.transactional",
                    "subscriptions.whatsapp.transactional.can_receive",
                    "subscriptions.whatsapp.transactional.consent",
                    "subscriptions.whatsapp.transactional.consent_timestamp",
                    "subscriptions.whatsapp.transactional.created_timestamp",
                    "subscriptions.whatsapp.transactional.last_updated",
                    "subscriptions.whatsapp.transactional.metadata",
                    "subscriptions.whatsapp.transactional.phone_number",
                    "subscriptions.whatsapp.transactional.valid_until",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile_id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetSegmentMemberResponseCollectionItem | _D]:
        """Iterate every resource of `/api/segments/{id}/profiles`, across pages: the
        items of each page `iter_profiles_for_segment` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profiles_for_segment`).
        """
        async for page in self.iter_profiles_for_segment(
            id=id,
            additional_fields_profile=additional_fields_profile,
            fields_profile=fields_profile,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profiles_for_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}/profiles",
            summary="Get Profiles for Segment",
            description="Get all profiles within a segment with the given segment ID.\n\nFilter to request a subset of all profiles. Profiles can be filtered by `email`, `phone_number`, `push_token`, and `joined_group_at` fields. Profiles can be sorted by the following fields, in ascending and descending order: `joined_group_at`",
            scopes=("profiles:read", "segments:read"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "profile_id": {"operators": ["any", "equals"]},
                "email": {"operators": ["any", "equals"]},
                "phone_number": {"operators": ["any", "equals"]},
                "push_token": {"operators": ["any", "equals"]},
                "_kx": {"operators": ["equals"]},
                "joined_group_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_segment_profiles = _deprecated_alias(
        "get_segment_profiles", "get_profiles_for_segment"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_segment(
        self,
        id: str,
        *,
        additional_fields_segment: Annotated[
            list[Literal["profile_count"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'profile_count'"
            ),
        ] = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_segment: Annotated[
            list[
                Literal[
                    "created",
                    "definition",
                    "definition.condition_groups",
                    "id",
                    "is_active",
                    "is_processing",
                    "is_starred",
                    "name",
                    "profile_count",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentRetrieveResponse | _D:
        """Get Segment.

        Get a segment with the given segment ID.

        Scopes: `segments:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/segments/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_segment is not None:
            params["additional-fields[segment]"] = ",".join(
                str(_x) for _x in additional_fields_segment
            )
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSegmentRetrieveResponse | _D",
            _to_response(
                GetSegmentRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}",
            summary="Get Segment",
            description="Get a segment with the given segment ID.",
            scopes=("segments:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_segments(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `equals` (string) `id`: `any`, `equals` (string) `created`: `greater-than` (date-time) `updated`: `greater-than` (date-time) `is_active`: `any`, `equals` (boolean) `is_starred`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentListResponseCollection | _D:
        """Get Segments.

        Get all segments in an account.

        Scopes: `segments:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/segments"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSegmentListResponseCollection | _D",
            _to_response(
                GetSegmentListResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_segments(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `equals` (string) `id`: `any`, `equals` (string) `created`: `greater-than` (date-time) `updated`: `greater-than` (date-time) `is_active`: `any`, `equals` (boolean) `is_starred`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetSegmentListResponseCollection | _D]:
        """Iterate every page of `/api/segments`, calling `get_segments`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_segments(
                fields_flow=fields_flow,
                fields_segment=fields_segment,
                fields_tag=fields_tag,
                filter=filter,
                include=include,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_segments_items(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `equals` (string) `id`: `any`, `equals` (string) `created`: `greater-than` (date-time) `updated`: `greater-than` (date-time) `is_active`: `any`, `equals` (boolean) `is_starred`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentListResponseResource | _D]:
        """Iterate every resource of `/api/segments`, across pages: the
        items of each page `iter_segments` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_segments`).
        """
        async for page in self.iter_segments(
            fields_flow=fields_flow,
            fields_segment=fields_segment,
            fields_tag=fields_tag,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_segments,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments",
            summary="Get Segments",
            description="Get all segments in an account.\n\nFilter to request a subset of all segments. Segments can be filtered by `name`, `created`, and `updated` fields.\n\nReturns a maximum of 10 results per page.",
            scopes=("segments:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "name": {"operators": ["any", "equals"]},
                "id": {"operators": ["any", "equals"]},
                "created": {"operators": ["greater-than"], "type": "datetime"},
                "updated": {"operators": ["greater-than"], "type": "datetime"},
                "is_active": {"operators": ["any", "equals"], "type": "bool"},
                "is_starred": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    async def get_tag_ids_for_segment(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentTagsRelationshipsResponseCollection | _D:
        """Get Tag IDs for Segment.

        If `related_resource` is `tags`, returns the tag IDs of all tags associated with the given segment ID.

        Scopes: `segments:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/segments/{_path_segment(id)}/relationships/tags"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetSegmentTagsRelationshipsResponseCollection | _D",
            _to_response(
                GetSegmentTagsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tag_ids_for_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}/relationships/tags",
            summary="Get Tag IDs for Segment",
            description="If `related_resource` is `tags`, returns the tag IDs of all tags associated with the given segment ID.",
            scopes=("segments:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_segment_relationships_tags = _deprecated_alias(
        "get_segment_relationships_tags", "get_tag_ids_for_segment"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tags_for_segment(
        self,
        id: str,
        *,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags for Segment.

        Return all tags associated with the given segment ID.

        Scopes: `segments:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/segments/{_path_segment(id)}/tags"
        params: dict[str, Any] = {}
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagResponseCollection | _D",
            _to_response(
                GetTagResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tags_for_segment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/segments/{id}/tags",
            summary="Get Tags for Segment",
            description="Return all tags associated with the given segment ID.",
            scopes=("segments:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_segment_tags = _deprecated_alias("get_segment_tags", "get_tags_for_segment")

    @requires_dict_responses_for_sparse_fields
    async def update_segment(
        self,
        id: str,
        body: SegmentPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateSegmentAttributes
        | SegmentPartialUpdateQueryAttributes
        | None = None,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchSegmentPartialUpdateResponse | _D | None:
        """Update Segment.

        Update a segment with the given segment ID.

        Scopes: `segments:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/segments/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
        payload = _build_body(
            SegmentPartialUpdateQuery,
            body,
            resource_type="segment",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchSegmentPartialUpdateResponse | _D | None",
            _to_response(
                PatchSegmentPartialUpdateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_segment,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/segments/{id}",
            summary="Update Segment",
            description="Update a segment with the given segment ID.",
            scopes=("segments:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
