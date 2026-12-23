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
    EventCreateQueryV2,
    EventCreateQueryV2ResourceAttributes,
    EventResponseResource,
    EventsBulkCreateJob,
    EventsBulkCreateJobAttributes,
    GetEventMetricRelationshipResponse,
    GetEventProfileRelationshipResponse,
    GetEventResponse,
    GetEventResponseCollection,
    GetMetricResponse,
    GetProfileResponse,
)

from .params import (
    BulkCreateEventsAttributes,
    CreateEventAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_AttributionFields = Literal["id"]
_EventFields = Literal["datetime", "event_properties", "id", "timestamp", "uuid"]
_MetricFields = Literal[
    "created", "id", "integration", "metric_type", "name", "updated"
]
_ProfileFields = Literal[
    "created",
    "email",
    "external_id",
    "first_name",
    "id",
    "image",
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
    "properties",
    "title",
    "updated",
]


class AsyncEvents(Generic[_D]):
    """Klaviyo Events endpoints. Accessed as `client.Events` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def bulk_create_events(
        self,
        body: EventsBulkCreateJob | dict[str, Any] | None = None,
        *,
        attributes: BulkCreateEventsAttributes
        | EventsBulkCreateJobAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Bulk Create Events.

        Create a batch of events for one or more profiles.

        Scopes: `events:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/event-bulk-create-jobs"
        payload = _build_body(
            EventsBulkCreateJob,
            body,
            resource_type="event-bulk-create-job",
            attributes=attributes,
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        bulk_create_events,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/event-bulk-create-jobs",
            summary="Bulk Create Events",
            description="Create a batch of events for one or more profiles.\n\nNote that this endpoint allows you to create new profiles or update existing profile properties.\n\nAt a minimum, profile and metric objects should include at least one profile identifier (e.g., `id`, `email`, or `phone_number`) and the metric `name`, respectively.\n\nAccepts up to 1,000 events per request. The maximum allowed payload size is 5MB. A single string cannot exceed 100KB.",
            scopes=("events:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_event_bulk_create_job = _deprecated_alias(
        "create_event_bulk_create_job", "bulk_create_events"
    )

    async def create_event(
        self,
        body: EventCreateQueryV2 | dict[str, Any] | None = None,
        *,
        attributes: CreateEventAttributes
        | EventCreateQueryV2ResourceAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create Event.

        Create a new event to track a profile's activity.

        Scopes: `events:write`.
        Rate limit: Burst: 350/s · Steady: 3500/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/events"
        payload = _build_body(
            EventCreateQueryV2,
            body,
            resource_type="event",
            attributes=attributes,
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_event,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/events",
            summary="Create Event",
            description="Create a new event to track a profile's activity.\n\nNote that this endpoint allows you to create a new profile or update an existing profile's properties.\n\nAt a minimum, profile and metric objects should include at least one profile identifier (e.g., `id`, `email`, or `phone_number`) and the metric `name`, respectively.\n\nSuccessful response indicates that the event was validated and submitted for processing, but does not guarantee that processing is complete.",
            scopes=("events:write",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_event(
        self,
        id: Annotated[str, Field(description="ID of the event")],
        *,
        fields_attribution: Annotated[
            list[_AttributionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["attributions", "metric", "profile"]] | None,
            Field(description="Include related attributions, metric, or profile."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetEventResponse | _D:
        """Get Event.

        Get an event with the given event ID.

        Scopes: `events:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/events/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_attribution is not None:
            params["fields[attribution]"] = ",".join(
                str(_x) for _x in fields_attribution
            )
        if fields_event is not None:
            params["fields[event]"] = ",".join(str(_x) for _x in fields_event)
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetEventResponse | _D",
            _to_response(
                GetEventResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/events/{id}",
            summary="Get Event",
            description="Get an event with the given event ID.",
            scopes=("events:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_events(
        self,
        *,
        fields_attribution: Annotated[
            list[_AttributionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `metric_id`: `equals` (string) `profile_id`: `equals` (string) `profile`: `has` `metric`: `has` `properties.`: `equals` `datetime`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (number)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["attributions", "metric", "profile"]] | None,
            Field(description="Include related attributions, metric, or profile."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 200. Min: 1. Max: 1000.")
        ] = None,
        sort: Annotated[
            Literal["datetime", "-datetime", "timestamp", "-timestamp"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetEventResponseCollection | _D:
        """Get Events.

        Get all events in an account

        Scopes: `events:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/events"
        params: dict[str, Any] = {}
        if fields_attribution is not None:
            params["fields[attribution]"] = ",".join(
                str(_x) for _x in fields_attribution
            )
        if fields_event is not None:
            params["fields[event]"] = ",".join(str(_x) for _x in fields_event)
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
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
            "GetEventResponseCollection | _D",
            _to_response(
                GetEventResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_events(
        self,
        *,
        fields_attribution: Annotated[
            list[_AttributionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `metric_id`: `equals` (string) `profile_id`: `equals` (string) `profile`: `has` `metric`: `has` `properties.`: `equals` `datetime`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (number)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["attributions", "metric", "profile"]] | None,
            Field(description="Include related attributions, metric, or profile."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 200. Min: 1. Max: 1000.")
        ] = None,
        sort: Annotated[
            Literal["datetime", "-datetime", "timestamp", "-timestamp"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetEventResponseCollection | _D]:
        """Iterate every page of `/api/events`, calling `get_events`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_events(
                fields_attribution=fields_attribution,
                fields_event=fields_event,
                fields_metric=fields_metric,
                fields_profile=fields_profile,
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

    async def iter_events_items(
        self,
        *,
        fields_attribution: Annotated[
            list[_AttributionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `metric_id`: `equals` (string) `profile_id`: `equals` (string) `profile`: `has` `metric`: `has` `properties.`: `equals` `datetime`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (number)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["attributions", "metric", "profile"]] | None,
            Field(description="Include related attributions, metric, or profile."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 200. Min: 1. Max: 1000.")
        ] = None,
        sort: Annotated[
            Literal["datetime", "-datetime", "timestamp", "-timestamp"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[EventResponseResource | _D]:
        """Iterate every resource of `/api/events`, across pages: the
        items of each page `iter_events` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_events`).
        """
        async for page in self.iter_events(
            fields_attribution=fields_attribution,
            fields_event=fields_event,
            fields_metric=fields_metric,
            fields_profile=fields_profile,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_events,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/events",
            summary="Get Events",
            description="Get all events in an account\n\nRequests can be sorted by the following fields: `datetime`, `timestamp`\n\nCustom metrics are not supported in the `metric_id` filter.\n\nReturns 200 events per page by default, and up to 1000 with `page[size]`.",
            scopes=("events:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "metric_id": {"operators": ["equals"]},
                "profile_id": {"operators": ["equals"]},
                "profile": {"operators": ["has"]},
                "metric": {"operators": ["has"]},
                "properties": {"operators": ["equals"]},
                "datetime": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "timestamp": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "float",
                },
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metric_for_event(
        self,
        id: Annotated[str, Field(description="ID of the event")],
        *,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricResponse | _D | None:
        """Get Metric for Event.

        Get the metric for an event with the given event ID.

        Scopes: `events:read`, `metrics:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/events/{_path_segment(id)}/metric"
        params: dict[str, Any] = {}
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricResponse | _D | None",
            _to_response(
                GetMetricResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_metric_for_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/events/{id}/metric",
            summary="Get Metric for Event",
            description="Get the metric for an event with the given event ID.",
            scopes=("events:read", "metrics:read"),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_event_metric = _deprecated_alias("get_event_metric", "get_metric_for_event")

    async def get_metric_id_for_event(
        self,
        id: Annotated[str, Field(description="ID of the event")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetEventMetricRelationshipResponse | _D | None:
        """Get Metric ID for Event.

        Get a list of related Metrics for an Event

        Scopes: `events:read`, `metrics:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/events/{_path_segment(id)}/relationships/metric"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetEventMetricRelationshipResponse | _D | None",
            _to_response(
                GetEventMetricRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_metric_id_for_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/events/{id}/relationships/metric",
            summary="Get Metric ID for Event",
            description="Get a list of related Metrics for an Event",
            scopes=("events:read", "metrics:read"),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_event_relationships_metric = _deprecated_alias(
        "get_event_relationships_metric", "get_metric_id_for_event"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profile_for_event(
        self,
        id: Annotated[str, Field(description="ID of the event")],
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
        request_options: RequestOptions | None = None,
    ) -> GetProfileResponse | _D | None:
        """Get Profile for Event.

        Get the profile associated with an event with the given event ID.

        Scopes: `events:read`, `profiles:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/events/{_path_segment(id)}/profile"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileResponse | _D | None",
            _to_response(
                GetProfileResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_profile_for_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/events/{id}/profile",
            summary="Get Profile for Event",
            description="Get the profile associated with an event with the given event ID.",
            scopes=("events:read", "profiles:read"),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_event_profile = _deprecated_alias("get_event_profile", "get_profile_for_event")

    async def get_profile_id_for_event(
        self,
        id: Annotated[str, Field(description="ID of the event")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetEventProfileRelationshipResponse | _D | None:
        """Get Profile ID for Event.

        Get profile relationships for an event with the given event ID.

        Scopes: `events:read`, `profiles:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/events/{_path_segment(id)}/relationships/profile"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetEventProfileRelationshipResponse | _D | None",
            _to_response(
                GetEventProfileRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_profile_id_for_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/events/{id}/relationships/profile",
            summary="Get Profile ID for Event",
            description="Get profile relationships for an event with the given event ID.",
            scopes=("events:read", "profiles:read"),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_event_relationships_profile = _deprecated_alias(
        "get_event_relationships_profile", "get_profile_id_for_event"
    )
