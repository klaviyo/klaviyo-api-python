# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _deprecated_alias,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    CampaignValuesRequestDTO,
    CampaignValuesRequestDTOResourceAttributes,
    FlowSeriesRequestDTO,
    FlowSeriesRequestDTOResourceAttributes,
    FlowValuesRequestDTO,
    FlowValuesRequestDTOResourceAttributes,
    FormSeriesRequestDTO,
    FormSeriesRequestDTOResourceAttributes,
    FormValuesRequestDTO,
    FormValuesRequestDTOResourceAttributes,
    PostCampaignValuesResponseDTO,
    PostFlowSeriesResponseDTO,
    PostFlowValuesResponseDTO,
    PostFormSeriesResponseDTO,
    PostFormValuesResponseDTO,
    PostSegmentSeriesResponseDTO,
    PostSegmentValuesResponseDTO,
    SegmentSeriesRequestDTO,
    SegmentSeriesRequestDTOResourceAttributes,
    SegmentValuesRequestDTO,
    SegmentValuesRequestDTOResourceAttributes,
)

from .params import (
    QueryCampaignValuesAttributes,
    QueryFlowSeriesAttributes,
    QueryFlowValuesAttributes,
    QueryFormSeriesAttributes,
    QueryFormValuesAttributes,
    QuerySegmentSeriesAttributes,
    QuerySegmentValuesAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport


class AsyncReporting(Generic[_D]):
    """Klaviyo Reporting endpoints. Accessed as `client.Reporting` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def query_campaign_values(
        self,
        body: CampaignValuesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QueryCampaignValuesAttributes
        | CampaignValuesRequestDTOResourceAttributes
        | None = None,
        fields_campaign_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCampaignValuesResponseDTO | _D | None:
        """Query Campaign Values.

        Returns the requested campaign analytics values data

        Scopes: `campaigns:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-values-reports"
        params: dict[str, Any] = {}
        if fields_campaign_values_report is not None:
            params["fields[campaign-values-report]"] = ",".join(
                str(_x) for _x in fields_campaign_values_report
            )
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        payload = _build_body(
            CampaignValuesRequestDTO,
            body,
            resource_type="campaign-values-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCampaignValuesResponseDTO | _D | None",
            _to_response(
                PostCampaignValuesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_campaign_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-values-reports",
            summary="Query Campaign Values",
            description="Returns the requested campaign analytics values data",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_campaign_value_report = _deprecated_alias(
        "create_campaign_value_report", "query_campaign_values"
    )
    create_campaign_values_report = _deprecated_alias(
        "create_campaign_values_report", "query_campaign_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_flow_series(
        self,
        body: FlowSeriesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QueryFlowSeriesAttributes
        | FlowSeriesRequestDTOResourceAttributes
        | None = None,
        fields_flow_series_report: Annotated[
            list[Literal["date_times", "id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFlowSeriesResponseDTO | _D | None:
        """Query Flow Series.

        Returns the requested flow analytics series data

        Scopes: `flows:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/flow-series-reports"
        params: dict[str, Any] = {}
        if fields_flow_series_report is not None:
            params["fields[flow-series-report]"] = ",".join(
                str(_x) for _x in fields_flow_series_report
            )
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        payload = _build_body(
            FlowSeriesRequestDTO,
            body,
            resource_type="flow-series-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFlowSeriesResponseDTO | _D | None",
            _to_response(
                PostFlowSeriesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_flow_series,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/flow-series-reports",
            summary="Query Flow Series",
            description="Returns the requested flow analytics series data",
            scopes=("flows:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_flow_sery_report = _deprecated_alias(
        "create_flow_sery_report", "query_flow_series"
    )
    create_flow_series_report = _deprecated_alias(
        "create_flow_series_report", "query_flow_series"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_flow_values(
        self,
        body: FlowValuesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QueryFlowValuesAttributes
        | FlowValuesRequestDTOResourceAttributes
        | None = None,
        fields_flow_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFlowValuesResponseDTO | _D | None:
        """Query Flow Values.

        Returns the requested flow analytics values data

        Scopes: `flows:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/flow-values-reports"
        params: dict[str, Any] = {}
        if fields_flow_values_report is not None:
            params["fields[flow-values-report]"] = ",".join(
                str(_x) for _x in fields_flow_values_report
            )
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        payload = _build_body(
            FlowValuesRequestDTO,
            body,
            resource_type="flow-values-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFlowValuesResponseDTO | _D | None",
            _to_response(
                PostFlowValuesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_flow_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/flow-values-reports",
            summary="Query Flow Values",
            description="Returns the requested flow analytics values data",
            scopes=("flows:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_flow_value_report = _deprecated_alias(
        "create_flow_value_report", "query_flow_values"
    )
    create_flow_values_report = _deprecated_alias(
        "create_flow_values_report", "query_flow_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_form_series(
        self,
        body: FormSeriesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QueryFormSeriesAttributes
        | FormSeriesRequestDTOResourceAttributes
        | None = None,
        fields_form_series_report: Annotated[
            list[Literal["date_times", "id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFormSeriesResponseDTO | _D | None:
        """Query Form Series.

        Returns the requested form analytics series data.

        Scopes: `forms:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/form-series-reports"
        params: dict[str, Any] = {}
        if fields_form_series_report is not None:
            params["fields[form-series-report]"] = ",".join(
                str(_x) for _x in fields_form_series_report
            )
        payload = _build_body(
            FormSeriesRequestDTO,
            body,
            resource_type="form-series-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFormSeriesResponseDTO | _D | None",
            _to_response(
                PostFormSeriesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_form_series,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/form-series-reports",
            summary="Query Form Series",
            description="Returns the requested form analytics series data.",
            scopes=("forms:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_form_sery_report = _deprecated_alias(
        "create_form_sery_report", "query_form_series"
    )
    create_form_series_report = _deprecated_alias(
        "create_form_series_report", "query_form_series"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_form_values(
        self,
        body: FormValuesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QueryFormValuesAttributes
        | FormValuesRequestDTOResourceAttributes
        | None = None,
        fields_form_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFormValuesResponseDTO | _D | None:
        """Query Form Values.

        Returns the requested form analytics values data.

        Scopes: `forms:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/form-values-reports"
        params: dict[str, Any] = {}
        if fields_form_values_report is not None:
            params["fields[form-values-report]"] = ",".join(
                str(_x) for _x in fields_form_values_report
            )
        payload = _build_body(
            FormValuesRequestDTO,
            body,
            resource_type="form-values-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFormValuesResponseDTO | _D | None",
            _to_response(
                PostFormValuesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_form_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/form-values-reports",
            summary="Query Form Values",
            description="Returns the requested form analytics values data.",
            scopes=("forms:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_form_value_report = _deprecated_alias(
        "create_form_value_report", "query_form_values"
    )
    create_form_values_report = _deprecated_alias(
        "create_form_values_report", "query_form_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_segment_series(
        self,
        body: SegmentSeriesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QuerySegmentSeriesAttributes
        | SegmentSeriesRequestDTOResourceAttributes
        | None = None,
        fields_segment_series_report: Annotated[
            list[Literal["date_times", "id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSegmentSeriesResponseDTO | _D | None:
        """Query Segment Series.

        Returns the requested segment analytics series data.

        Scopes: `segments:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/segment-series-reports"
        params: dict[str, Any] = {}
        if fields_segment_series_report is not None:
            params["fields[segment-series-report]"] = ",".join(
                str(_x) for _x in fields_segment_series_report
            )
        payload = _build_body(
            SegmentSeriesRequestDTO,
            body,
            resource_type="segment-series-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostSegmentSeriesResponseDTO | _D | None",
            _to_response(
                PostSegmentSeriesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_segment_series,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/segment-series-reports",
            summary="Query Segment Series",
            description="Returns the requested segment analytics series data.",
            scopes=("segments:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_segment_sery_report = _deprecated_alias(
        "create_segment_sery_report", "query_segment_series"
    )
    create_segment_series_report = _deprecated_alias(
        "create_segment_series_report", "query_segment_series"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_segment_values(
        self,
        body: SegmentValuesRequestDTO | dict[str, Any] | None = None,
        *,
        attributes: QuerySegmentValuesAttributes
        | SegmentValuesRequestDTOResourceAttributes
        | None = None,
        fields_segment_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSegmentValuesResponseDTO | _D | None:
        """Query Segment Values.

        Returns the requested segment analytics values data.

        Scopes: `segments:read`.
        Rate limit: Burst: 1/s · Steady: 2/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/segment-values-reports"
        params: dict[str, Any] = {}
        if fields_segment_values_report is not None:
            params["fields[segment-values-report]"] = ",".join(
                str(_x) for _x in fields_segment_values_report
            )
        payload = _build_body(
            SegmentValuesRequestDTO,
            body,
            resource_type="segment-values-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostSegmentValuesResponseDTO | _D | None",
            _to_response(
                PostSegmentValuesResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_segment_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/segment-values-reports",
            summary="Query Segment Values",
            description="Returns the requested segment analytics values data.",
            scopes=("segments:read",),
            rate_limits=("Burst: 1/s", "Steady: 2/m"),
        ),
    )

    create_segment_value_report = _deprecated_alias(
        "create_segment_value_report", "query_segment_values"
    )
    create_segment_values_report = _deprecated_alias(
        "create_segment_values_report", "query_segment_values"
    )
