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
    ApiLogDetailResponseDocument,
    ApiLogResponseData,
    ApiLogResponseDataList,
    ApiLogSeriesReportQueryRequest,
    ApiLogSeriesReportQueryRequestDataWrapper,
    ApiLogSeriesReportResponseDataWrapper,
    ApiLogValuesReportQueryRequest,
    ApiLogValuesReportQueryRequestDataWrapper,
    ApiLogValuesReportResponseDataWrapper,
    ApplicationResponseIdOnlyIdOnlyOrApplicationResponseIdOnlyDataWrapper,
    ApplicationResponseIdOnlyOrApplicationResponseDataWrapper,
)

from .params import (
    QueryApiLogSeriesAttributes,
    QueryApiLogValuesAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ApplicationFields = Literal[
    "articles",
    "banner_image_url",
    "categories",
    "client_id",
    "created_at",
    "description",
    "developed_by",
    "features",
    "gallery_items",
    "icon_url",
    "id",
    "install_url",
    "name",
    "oauth_callback_urls",
    "preferences_link",
    "pricing_information_link",
    "privacy_policy_link",
    "scopes",
    "short_description",
    "status",
    "support_link",
    "video",
    "video.video_id",
    "website_link",
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncActivityLogs(Generic[_D]):
    """Klaviyo ActivityLogs endpoints (BETA). Accessed as `client.beta.ActivityLogs` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_api_log(
        self,
        id: str,
        *,
        fields_api_log: Annotated[
            list[
                Literal[
                    "auth_type",
                    "client",
                    "client.ip",
                    "client.user_agent",
                    "created",
                    "id",
                    "method",
                    "path",
                    "request",
                    "request.body",
                    "request.headers",
                    "request.query",
                    "response",
                    "response.body",
                    "response.headers",
                    "revisions",
                    "revisions.release",
                    "revisions.request",
                    "route",
                    "status_code",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApiLogDetailResponseDocument | _D:
        """Get API Log.

        Get one API request log with its request and response.

        Scopes: `activity-logs:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/api-logs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_api_log is not None:
            params["fields[api-log]"] = ",".join(str(_x) for _x in fields_api_log)
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApiLogDetailResponseDocument | _D",
            _to_response(
                ApiLogDetailResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_api_log,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/api-logs/{id}",
            summary="Get API Log",
            description="Get one API request log with its request and response.\n\nLogs are kept for 14 days. OAuth apps can only read their own API logs.",
            scopes=("activity-logs:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_api_logs(
        self,
        *,
        fields_api_log: Annotated[
            list[
                Literal[
                    "auth_type",
                    "client",
                    "client.ip",
                    "client.user_agent",
                    "created",
                    "id",
                    "method",
                    "path",
                    "revisions",
                    "revisions.release",
                    "revisions.request",
                    "route",
                    "status_code",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `api_key.id`: `any`, `equals` (string) `auth_type`: `equals` (string) `application.id`: `any`, `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 1000.")
        ] = None,
        sort: Literal["created", "-created"] | None = None,
        request_options: RequestOptions | None = None,
    ) -> ApiLogResponseDataList | _D:
        """Get API Logs.

        List the account's API request logs, newest first by default.

        Scopes: `activity-logs:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/api-logs"
        params: dict[str, Any] = {}
        if fields_api_log is not None:
            params["fields[api-log]"] = ",".join(str(_x) for _x in fields_api_log)
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApiLogResponseDataList | _D",
            _to_response(
                ApiLogResponseDataList,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_api_logs(
        self,
        *,
        fields_api_log: Annotated[
            list[
                Literal[
                    "auth_type",
                    "client",
                    "client.ip",
                    "client.user_agent",
                    "created",
                    "id",
                    "method",
                    "path",
                    "revisions",
                    "revisions.release",
                    "revisions.request",
                    "route",
                    "status_code",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `api_key.id`: `any`, `equals` (string) `auth_type`: `equals` (string) `application.id`: `any`, `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 1000.")
        ] = None,
        sort: Literal["created", "-created"] | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApiLogResponseDataList | _D]:
        """Iterate every page of `/api/api-logs`, calling `get_api_logs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_api_logs(
                fields_api_log=fields_api_log,
                fields_application=fields_application,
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

    async def iter_api_logs_items(
        self,
        *,
        fields_api_log: Annotated[
            list[
                Literal[
                    "auth_type",
                    "client",
                    "client.ip",
                    "client.user_agent",
                    "created",
                    "id",
                    "method",
                    "path",
                    "revisions",
                    "revisions.release",
                    "revisions.request",
                    "route",
                    "status_code",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `api_key.id`: `any`, `equals` (string) `auth_type`: `equals` (string) `application.id`: `any`, `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 1000.")
        ] = None,
        sort: Literal["created", "-created"] | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApiLogResponseData | _D]:
        """Iterate every resource of `/api/api-logs`, across pages: the
        items of each page `iter_api_logs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_api_logs`).
        """
        async for page in self.iter_api_logs(
            fields_api_log=fields_api_log,
            fields_application=fields_application,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_api_logs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/api-logs",
            summary="Get API Logs",
            description="List the account's API request logs, newest first by default.\n\nLogs are kept for 14 days. OAuth apps can only read their own API logs.",
            scopes=("activity-logs:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "created": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
                "status_code": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "int",
                },
                "method": {"operators": ["equals"]},
                "revisions.request": {"operators": ["equals"]},
                "revisions.release": {"operators": ["equals"]},
                "route": {"operators": ["equals"]},
                "path": {"operators": ["contains"]},
                "api_key.id": {"operators": ["equals"]},
                "auth_type": {"operators": ["equals"]},
                "application.id": {"operators": ["equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_application_for_api_log(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseIdOnlyOrApplicationResponseDataWrapper | _D:
        """Get Application for API Log.

        Get the application whose OAuth token made the request.

        Scopes: `activity-logs:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/api-logs/{_path_segment(id)}/application"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApplicationResponseIdOnlyOrApplicationResponseDataWrapper | _D",
            _to_response(
                ApplicationResponseIdOnlyOrApplicationResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application_for_api_log,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/api-logs/{id}/application",
            summary="Get Application for API Log",
            description="Get the application whose OAuth token made the request.",
            scopes=("activity-logs:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_api_log_application = _deprecated_alias(
        "get_api_log_application", "get_application_for_api_log"
    )

    async def get_application_id_for_api_log(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseIdOnlyIdOnlyOrApplicationResponseIdOnlyDataWrapper | _D:
        """Get Application ID for API Log.

        Get the application whose OAuth token made the request.

        Scopes: `activity-logs:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/api-logs/{_path_segment(id)}/relationships/application"
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "ApplicationResponseIdOnlyIdOnlyOrApplicationResponseIdOnlyDataWrapper | _D",
            _to_response(
                ApplicationResponseIdOnlyIdOnlyOrApplicationResponseIdOnlyDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application_id_for_api_log,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/api-logs/{id}/relationships/application",
            summary="Get Application ID for API Log",
            description="Get the application whose OAuth token made the request.",
            scopes=("activity-logs:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_api_log_relationships_application = _deprecated_alias(
        "get_api_log_relationships_application", "get_application_id_for_api_log"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_api_log_series(
        self,
        body: ApiLogSeriesReportQueryRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: QueryApiLogSeriesAttributes
        | ApiLogSeriesReportQueryRequest
        | None = None,
        fields_api_log_series_report: Annotated[
            list[Literal["date_times", "id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApiLogSeriesReportResponseDataWrapper | _D | None:
        """Query API Log Series.

        Count the account's API requests per hour or day, optionally grouped.

        Scopes: `activity-logs:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/api-log-series-reports"
        params: dict[str, Any] = {}
        if fields_api_log_series_report is not None:
            params["fields[api-log-series-report]"] = ",".join(
                str(_x) for _x in fields_api_log_series_report
            )
        payload = _build_body(
            ApiLogSeriesReportQueryRequestDataWrapper,
            body,
            resource_type="api-log-series-report",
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
            "ApiLogSeriesReportResponseDataWrapper | _D | None",
            _to_response(
                ApiLogSeriesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_api_log_series,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/api-log-series-reports",
            summary="Query API Log Series",
            description="Count the account's API requests per hour or day, optionally grouped.\n\nIntervals are in UTC. A preset window ends at the end of the current interval, so the last interval is still filling. OAuth apps can only count their own API calls.",
            scopes=("activity-logs:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_api_log_series_report = _deprecated_alias(
        "create_api_log_series_report", "query_api_log_series"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_api_log_values(
        self,
        body: ApiLogValuesReportQueryRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: QueryApiLogValuesAttributes
        | ApiLogValuesReportQueryRequest
        | None = None,
        fields_api_log_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApiLogValuesReportResponseDataWrapper | _D | None:
        """Query API Log Values.

        Count the account's API requests over a window, optionally grouped.

        Scopes: `activity-logs:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/api-log-values-reports"
        params: dict[str, Any] = {}
        if fields_api_log_values_report is not None:
            params["fields[api-log-values-report]"] = ",".join(
                str(_x) for _x in fields_api_log_values_report
            )
        payload = _build_body(
            ApiLogValuesReportQueryRequestDataWrapper,
            body,
            resource_type="api-log-values-report",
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
            "ApiLogValuesReportResponseDataWrapper | _D | None",
            _to_response(
                ApiLogValuesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_api_log_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/api-log-values-reports",
            summary="Query API Log Values",
            description="Count the account's API requests over a window, optionally grouped.\n\nA preset window ends at the end of the current hour. OAuth apps can only count their own API calls.",
            scopes=("activity-logs:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_api_log_values_report = _deprecated_alias(
        "create_api_log_values_report", "query_api_log_values"
    )
