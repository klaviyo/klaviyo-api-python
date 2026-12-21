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
    KsqlAskRequestRequest,
    KsqlAskRequestRequestDataWrapper,
    KsqlAskResponseDataWrapper,
    LocationSeriesReportQueryRequest,
    LocationSeriesReportQueryRequestDataWrapper,
    LocationSeriesReportResponseDataWrapper,
    LocationValuesReportQueryRequest,
    LocationValuesReportQueryRequestDataWrapper,
    LocationValuesReportResponseDataWrapper,
    SocialSeriesReportQueryRequest,
    SocialSeriesReportQueryRequestDataWrapper,
    SocialSeriesReportResponseDataWrapper,
    SocialValuesReportQueryRequest,
    SocialValuesReportQueryRequestDataWrapper,
    SocialValuesReportResponseDataWrapper,
)

from .params import (
    AskAnalyticsQuestionAttributes,
    QueryLocationSeriesAttributes,
    QueryLocationValuesAttributes,
    QuerySocialSeriesAttributes,
    QuerySocialValuesAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BETA_REVISION = "2026-10-15.pre"


class AsyncReporting(Generic[_D]):
    """Klaviyo Reporting endpoints (BETA). Accessed as `client.beta.Reporting` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def ask_analytics_question(
        self,
        body: KsqlAskRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: AskAnalyticsQuestionAttributes
        | KsqlAskRequestRequest
        | None = None,
        fields_ksql_ask: Annotated[
            list[Literal["answer", "id", "result_sets", "status", "warnings"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> KsqlAskResponseDataWrapper | _D | None:
        """Ask Analytics Question.

        Ask a question about your account data in plain language and get a plain-language answer.

        Scopes: `agents:read`, `campaigns:read`, `catalogs:read`, `events:read`, `forms:read`, `lists:read`, `metrics:read`, `profiles:read`, `segments:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/ksql-ask"
        params: dict[str, Any] = {}
        if fields_ksql_ask is not None:
            params["fields[ksql-ask]"] = ",".join(str(_x) for _x in fields_ksql_ask)
        payload = _build_body(
            KsqlAskRequestRequestDataWrapper,
            body,
            resource_type="ksql-ask",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "KsqlAskResponseDataWrapper | _D | None",
            _to_response(
                KsqlAskResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        ask_analytics_question,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/ksql-ask",
            summary="Ask Analytics Question",
            description="Ask a question about your account data in plain language and get a plain-language answer.\n\nK-SQL turns your question into read-only queries over your account's data, runs them, and summarizes the results. The result sets behind the answer are included so you can see how it was reached.\n\nIf the question is too ambiguous to answer, `status` is `clarification` and `answer` contains a question for you. Ask again with more detail.\n\nAn answer can only draw on data that your API key or OAuth token has scopes for. Each request uses Composer AI Credits. This API is available to accounts that have been enabled for it.\n\nAnswers can take several seconds, so allow for this in your client's request timeout.",
            scopes=(
                "agents:read",
                "campaigns:read",
                "catalogs:read",
                "events:read",
                "forms:read",
                "lists:read",
                "metrics:read",
                "profiles:read",
                "segments:read",
            ),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    create_ksql_ask = _deprecated_alias("create_ksql_ask", "ask_analytics_question")

    @requires_dict_responses_for_sparse_fields
    async def query_location_series(
        self,
        body: LocationSeriesReportQueryRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: QueryLocationSeriesAttributes
        | LocationSeriesReportQueryRequest
        | None = None,
        fields_location_series_report: Annotated[
            list[Literal["date_times", "id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationSeriesReportResponseDataWrapper | _D | None:
        """Query Location Series.

        Get daily in-store sales for a location.

        Scopes: `locations:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/location-series-reports"
        params: dict[str, Any] = {}
        if fields_location_series_report is not None:
            params["fields[location-series-report]"] = ",".join(
                str(_x) for _x in fields_location_series_report
            )
        payload = _build_body(
            LocationSeriesReportQueryRequestDataWrapper,
            body,
            resource_type="location-series-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "LocationSeriesReportResponseDataWrapper | _D | None",
            _to_response(
                LocationSeriesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_location_series,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/location-series-reports",
            summary="Query Location Series",
            description="Get daily in-store sales for a location.\n\nSet `filter.location_id` to the location. Sales come from the location's connected point-of-sale integration. If no integration is connected, each statistic returns an empty list.",
            scopes=("locations:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_location_series_report = _deprecated_alias(
        "create_location_series_report", "query_location_series"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_location_values(
        self,
        body: LocationValuesReportQueryRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: QueryLocationValuesAttributes
        | LocationValuesReportQueryRequest
        | None = None,
        fields_location_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationValuesReportResponseDataWrapper | _D | None:
        """Query Location Values.

        Get totals for a live event.

        Scopes: `locations:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/location-values-reports"
        params: dict[str, Any] = {}
        if fields_location_values_report is not None:
            params["fields[location-values-report]"] = ",".join(
                str(_x) for _x in fields_location_values_report
            )
        payload = _build_body(
            LocationValuesReportQueryRequestDataWrapper,
            body,
            resource_type="location-values-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "LocationValuesReportResponseDataWrapper | _D | None",
            _to_response(
                LocationValuesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_location_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/location-values-reports",
            summary="Query Location Values",
            description='Get totals for a live event.\n\nReturns how many people your campaigns for the event reached on each channel, and in-store sales during the event.\n\nSet `filter.live_event_id` to the event, and set the timeframe to `{"key": "all_time"}`. Other timeframes aren\'t supported: reach always counts every campaign sent for the event, and sales always cover the event\'s start and end time.\n\nTo get sales for one host location, also set `filter.location_id`. You can\'t combine this filter with reach statistics.',
            scopes=("locations:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_location_values_report = _deprecated_alias(
        "create_location_values_report", "query_location_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_social_series(
        self,
        body: SocialSeriesReportQueryRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: QuerySocialSeriesAttributes
        | SocialSeriesReportQueryRequest
        | None = None,
        fields_social_series_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SocialSeriesReportResponseDataWrapper | _D | None:
        """Query Social Series.

        Time-bucketed series for one or more statistics.

        Scopes: `social:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/social-series-reports"
        params: dict[str, Any] = {}
        if fields_social_series_report is not None:
            params["fields[social-series-report]"] = ",".join(
                str(_x) for _x in fields_social_series_report
            )
        payload = _build_body(
            SocialSeriesReportQueryRequestDataWrapper,
            body,
            resource_type="social-series-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "SocialSeriesReportResponseDataWrapper | _D | None",
            _to_response(
                SocialSeriesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_social_series,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/social-series-reports",
            summary="Query Social Series",
            description="Time-bucketed series for one or more statistics.\n\n``social_subscribers`` requires ``filter.channel``. The funnel statistics (``funnel_started``, ``funnel_submitted_identifier``, ``funnel_ended``) require ``filter.automation_id`` and can't be combined with ``social_subscribers`` in one request. A statistic that is not yet available returns ``422`` with code ``statistic_not_yet_available``.",
            scopes=("social:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_social_series_report = _deprecated_alias(
        "create_social_series_report", "query_social_series"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_social_values(
        self,
        body: SocialValuesReportQueryRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: QuerySocialValuesAttributes
        | SocialValuesReportQueryRequest
        | None = None,
        fields_social_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SocialValuesReportResponseDataWrapper | _D | None:
        """Query Social Values.

        Point-in-time aggregate statistics, optionally broken down by dimension.

        Scopes: `social:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/social-values-reports"
        params: dict[str, Any] = {}
        if fields_social_values_report is not None:
            params["fields[social-values-report]"] = ",".join(
                str(_x) for _x in fields_social_values_report
            )
        payload = _build_body(
            SocialValuesReportQueryRequestDataWrapper,
            body,
            resource_type="social-values-report",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "SocialValuesReportResponseDataWrapper | _D | None",
            _to_response(
                SocialValuesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_social_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/social-values-reports",
            summary="Query Social Values",
            description="Point-in-time aggregate statistics, optionally broken down by dimension.\n\nOmit ``dimension`` for a single account-level row, or set it to ``content``, ``creator``, or ``auto_reply`` for one row per item. The revenue statistics (``social_revenue``, ``auto_reply_revenue``, ``engagement_revenue``) can't be combined with a dimension. An invalid statistic / dimension combination returns ``422`` with code ``invalid_statistic``; a combination that is not yet available returns ``422`` with code ``statistic_not_yet_available``.",
            scopes=("social:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_social_values_report = _deprecated_alias(
        "create_social_values_report", "query_social_values"
    )
