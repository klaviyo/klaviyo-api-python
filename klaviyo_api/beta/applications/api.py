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
    ApiLogResponseData,
    ApiLogResponseDataList,
    ApiLogResponseIdOnlyData,
    ApiLogResponseIdOnlyDataListWrapper,
    ApplicationCreateRequestRequest,
    ApplicationCreateRequestRequestDataWrapper,
    ApplicationInstallResponseData,
    ApplicationInstallResponseDataList,
    ApplicationInstallResponseDocument,
    ApplicationInstallResponseIdOnlyData,
    ApplicationInstallResponseIdOnlyDataListWrapper,
    ApplicationInstallResponseIdOnlyDataWrapper,
    ApplicationManagementResponseDataWrapper,
    ApplicationResponseData,
    ApplicationResponseDataList,
    ApplicationResponseDataListWrapper,
    ApplicationResponseDataWrapper,
    ApplicationResponseDocument,
    ApplicationResponseIdOnlyDataWrapper,
    ApplicationUpdateRequestRequest,
    ApplicationUpdateRequestRequestDataWrapper,
)

from .params import (
    CreateApplicationAttributes,
    UpdateApplicationAttributes,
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
_ApplicationInstallFields = Literal["id", "installed_at"]

_BETA_REVISION = "2026-10-15.pre"


class AsyncApplications(Generic[_D]):
    """Klaviyo Applications endpoints (BETA). Accessed as `client.beta.Applications` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_application(
        self,
        body: ApplicationCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateApplicationAttributes
        | ApplicationCreateRequestRequest
        | None = None,
        fields_application: Annotated[
            list[
                Literal[
                    "client_id",
                    "client_secret_jwe",
                    "created_at",
                    "description",
                    "id",
                    "install_url",
                    "oauth_callback_urls",
                    "scopes",
                    "status",
                    "title",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationManagementResponseDataWrapper | _D | None:
        """Create Application.

        Create a draft application.

        Scopes: `applications:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/applications"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        payload = _build_body(
            ApplicationCreateRequestRequestDataWrapper,
            body,
            resource_type="application",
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
            "ApplicationManagementResponseDataWrapper | _D | None",
            _to_response(
                ApplicationManagementResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_application,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/applications",
            summary="Create Application",
            description="Create a draft application.\n\nThe response includes the client secret, which is only returned once. To set the application's config in the same call, send its values in an ``application-config`` attribute; they follow the same rules as ``PATCH /api/application-configs/{id}``. Invalid values are a 400 and create nothing. If the values can't be stored, the call is a 503 and no application is created, so the create can be retried; if the new application can't be removed either, the 503 says so, and the application must be deleted before the create is retried.",
            scopes=("applications:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    async def delete_application(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Application.

        Delete an application you own.

        Scopes: `applications:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/applications/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_application,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/applications/{id}",
            summary="Delete Application",
            description="Delete an application you own.\n\nPublished applications and applications installed by other accounts cannot be deleted. Unpublish the application and have those accounts uninstall it first.\n\nOAuth apps can delete only themselves, without ``applications:write``; one OAuth app cannot manage another.",
            scopes=("applications:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_application_install(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Application Install.

        Uninstall an application from your account.

        Scopes: `applications:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/application-installs/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_application_install,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/application-installs/{id}",
            summary="Delete Application Install",
            description="Uninstall an application from your account.\n\nOAuth apps can only uninstall themselves and do not need ``applications:write``.",
            scopes=("applications:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_api_log_ids_for_application(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `account.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 1000.")
        ] = None,
        sort: Literal["created", "-created"] | None = None,
        request_options: RequestOptions | None = None,
    ) -> ApiLogResponseIdOnlyDataListWrapper | _D:
        """Get API Log IDs for Application.

        List the API request logs of an application you own, from every account it is installed in, newest first by default.

        Scopes: `activity-logs:read`, `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/applications/{_path_segment(id)}/relationships/api-logs"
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApiLogResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ApiLogResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_api_log_ids_for_application(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `account.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 1000.")
        ] = None,
        sort: Literal["created", "-created"] | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApiLogResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/applications/{id}/relationships/api-logs`, calling `get_api_log_ids_for_application`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_api_log_ids_for_application(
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

    async def iter_api_log_ids_for_application_items(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `account.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 1000.")
        ] = None,
        sort: Literal["created", "-created"] | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApiLogResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/applications/{id}/relationships/api-logs`, across pages: the
        items of each page `iter_api_log_ids_for_application` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_api_log_ids_for_application`).
        """
        async for page in self.iter_api_log_ids_for_application(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_api_log_ids_for_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}/relationships/api-logs",
            summary="Get API Log IDs for Application",
            description="List the API request logs of an application you own, from every account it is installed in, newest first by default.\n\nA private key needs ``applications:read``. An OAuth app can list only its own logs, with a token from the account that owns it.",
            scopes=("activity-logs:read", "applications:read"),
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
                "account.id": {"operators": ["equals"]},
            },
        ),
    )

    get_application_relationships_api_logs = _deprecated_alias(
        "get_application_relationships_api_logs", "get_api_log_ids_for_application"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_api_logs_for_application(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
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
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `account.id`: `any`, `equals` (string)"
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
        """Get API Logs for Application.

        List the API request logs of an application you own, from every account it is installed in, newest first by default.

        Scopes: `activity-logs:read`, `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/applications/{_path_segment(id)}/api-logs"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if fields_api_log is not None:
            params["fields[api-log]"] = ",".join(str(_x) for _x in fields_api_log)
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

    async def iter_api_logs_for_application(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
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
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `account.id`: `any`, `equals` (string)"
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
        """Iterate every page of `/api/applications/{id}/api-logs`, calling `get_api_logs_for_application`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_api_logs_for_application(
                id=id,
                fields_application=fields_application,
                fields_api_log=fields_api_log,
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

    async def iter_api_logs_for_application_items(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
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
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `status_code`: `any`, `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `method`: `any`, `equals` (string) `revisions.request`: `any`, `equals` (string) `revisions.release`: `any`, `equals` (string) `route`: `equals` (string) `path`: `contains` (string) `account.id`: `any`, `equals` (string)"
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
        """Iterate every resource of `/api/applications/{id}/api-logs`, across pages: the
        items of each page `iter_api_logs_for_application` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_api_logs_for_application`).
        """
        async for page in self.iter_api_logs_for_application(
            id=id,
            fields_application=fields_application,
            fields_api_log=fields_api_log,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_api_logs_for_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}/api-logs",
            summary="Get API Logs for Application",
            description="List the API request logs of an application you own, from every account it is installed in, newest first by default.\n\nA private key needs ``applications:read``. An OAuth app can list only its own logs, with a token from the account that owns it.",
            scopes=("activity-logs:read", "applications:read"),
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
                "account.id": {"operators": ["equals"]},
            },
        ),
    )

    get_application_api_logs = _deprecated_alias(
        "get_application_api_logs", "get_api_logs_for_application"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_application(
        self,
        id: str,
        *,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application-install"]] | None,
            Field(description="Include related application-install."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseDocument | _D:
        """Get Application.

        Get an application.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/applications/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
            )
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
            "ApplicationResponseDocument | _D",
            _to_response(
                ApplicationResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}",
            summary="Get Application",
            description="Get an application.\n\nOwners see the latest saved version. Everyone else sees the published version, or only basic identifying fields if the application is not published.\n\nOAuth apps can read themselves without ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_application_for_application_install(
        self,
        id: str,
        *,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application-install"]] | None,
            Field(description="Include related application-install."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseDocument | _D:
        """Get Application for Application Install.

        Get the application for an install.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/application-installs/{_path_segment(id)}/application"
        params: dict[str, Any] = {}
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
            )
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
            "ApplicationResponseDocument | _D",
            _to_response(
                ApplicationResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application_for_application_install,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/application-installs/{id}/application",
            summary="Get Application for Application Install",
            description="Get the application for an install.\n\nOAuth apps only see their own application and do not need ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_application_install_application = _deprecated_alias(
        "get_application_install_application", "get_application_for_application_install"
    )

    async def get_application_id_for_application_install(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseIdOnlyDataWrapper | _D:
        """Get Application ID for Application Install.

        Get the application for an install.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = (
            f"/api/application-installs/{_path_segment(id)}/relationships/application"
        )
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "ApplicationResponseIdOnlyDataWrapper | _D",
            _to_response(
                ApplicationResponseIdOnlyDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application_id_for_application_install,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/application-installs/{id}/relationships/application",
            summary="Get Application ID for Application Install",
            description="Get the application for an install.\n\nOAuth apps only see their own application and do not need ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_application_install_relationships_application = _deprecated_alias(
        "get_application_install_relationships_application",
        "get_application_id_for_application_install",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_application_install(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationInstallResponseDocument | _D:
        """Get Application Install.

        Get details for an application install.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/application-installs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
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
            "ApplicationInstallResponseDocument | _D",
            _to_response(
                ApplicationInstallResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application_install,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/application-installs/{id}",
            summary="Get Application Install",
            description="Get details for an application install.\n\nOAuth apps only see their own install and do not need ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_application_installs(
        self,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationInstallResponseDataList | _D:
        """Get Application Installs.

        List application installs for your account.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/application-installs"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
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
            "ApplicationInstallResponseDataList | _D",
            _to_response(
                ApplicationInstallResponseDataList,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_application_installs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/application-installs",
            summary="Get Application Installs",
            description="List application installs for your account.\n\nOAuth apps only see their own install and do not need ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_applications(
        self,
        *,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `categories`: `equals` (allowed values: `'accounting'`, `'advertising'`, `'cdp'`, `'crm'`, `'data_warehouse'`, `'design_and_content'`, `'direct_mail'`, `'donations'`, `'ecommerce_platform'`, `'email_service_provider'`, `'event_management'`, `'fundraising'`, `'health_and_wellness'`, `'journey_optimization'`, `'landing_pages_and_forms'`, `'payments'`, `'personalization'`, `'pos'`, `'project_management'`, `'quizzes_and_surveys'`, `'restaurants'`, `'reviews'`, `'rewards'`, `'shipping'`, `'smtp'`, `'subscriptions'`, `'support_and_help_desk'`, `'travel'`, `'workflow_automation'`) `developed_by`: `equals` (string) (supports `not()`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["application-install"]] | None,
            Field(description="Include related application-install."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseDataList | _D:
        """Get Applications.

        List marketplace applications, newest first.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/applications"
        params: dict[str, Any] = {}
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
            )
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
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApplicationResponseDataList | _D",
            _to_response(
                ApplicationResponseDataList,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_applications(
        self,
        *,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `categories`: `equals` (allowed values: `'accounting'`, `'advertising'`, `'cdp'`, `'crm'`, `'data_warehouse'`, `'design_and_content'`, `'direct_mail'`, `'donations'`, `'ecommerce_platform'`, `'email_service_provider'`, `'event_management'`, `'fundraising'`, `'health_and_wellness'`, `'journey_optimization'`, `'landing_pages_and_forms'`, `'payments'`, `'personalization'`, `'pos'`, `'project_management'`, `'quizzes_and_surveys'`, `'restaurants'`, `'reviews'`, `'rewards'`, `'shipping'`, `'smtp'`, `'subscriptions'`, `'support_and_help_desk'`, `'travel'`, `'workflow_automation'`) `developed_by`: `equals` (string) (supports `not()`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["application-install"]] | None,
            Field(description="Include related application-install."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationResponseDataList | _D]:
        """Iterate every page of `/api/applications`, calling `get_applications`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_applications(
                fields_application_install=fields_application_install,
                fields_application=fields_application,
                filter=filter,
                include=include,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_applications_items(
        self,
        *,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `categories`: `equals` (allowed values: `'accounting'`, `'advertising'`, `'cdp'`, `'crm'`, `'data_warehouse'`, `'design_and_content'`, `'direct_mail'`, `'donations'`, `'ecommerce_platform'`, `'email_service_provider'`, `'event_management'`, `'fundraising'`, `'health_and_wellness'`, `'journey_optimization'`, `'landing_pages_and_forms'`, `'payments'`, `'personalization'`, `'pos'`, `'project_management'`, `'quizzes_and_surveys'`, `'restaurants'`, `'reviews'`, `'rewards'`, `'shipping'`, `'smtp'`, `'subscriptions'`, `'support_and_help_desk'`, `'travel'`, `'workflow_automation'`) `developed_by`: `equals` (string) (supports `not()`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["application-install"]] | None,
            Field(description="Include related application-install."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationResponseData | _D]:
        """Iterate every resource of `/api/applications`, across pages: the
        items of each page `iter_applications` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_applications`).
        """
        async for page in self.iter_applications(
            fields_application_install=fields_application_install,
            fields_application=fields_application,
            filter=filter,
            include=include,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_applications,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications",
            summary="Get Applications",
            description="List marketplace applications, newest first.\n\nIncludes the published version of every published application. Private-key callers also see their own applications at any status. OAuth apps instead see only themselves at any status, and do not need ``applications:read``.\n\nFilter by ``name``, ``categories``, or ``developed_by``. Wrap a ``developed_by`` filter in ``not()`` to exclude a developer.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "name": {"operators": ["contains"]},
                "categories": {
                    "operators": ["equals"],
                    "enum": [
                        "accounting",
                        "advertising",
                        "cdp",
                        "crm",
                        "data_warehouse",
                        "design_and_content",
                        "direct_mail",
                        "donations",
                        "ecommerce_platform",
                        "email_service_provider",
                        "event_management",
                        "fundraising",
                        "health_and_wellness",
                        "journey_optimization",
                        "landing_pages_and_forms",
                        "payments",
                        "personalization",
                        "pos",
                        "project_management",
                        "quizzes_and_surveys",
                        "restaurants",
                        "reviews",
                        "rewards",
                        "shipping",
                        "smtp",
                        "subscriptions",
                        "support_and_help_desk",
                        "travel",
                        "workflow_automation",
                    ],
                },
                "developed_by": {"operators": ["equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_client_application(
        self,
        id: str,
        *,
        company_id: Annotated[
            str,
            Field(
                description="Your Public API Key / Site ID. See [this article](https://help.klaviyo.com/hc/en-us/articles/115005062267) for more details."
            ),
        ],
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseDataWrapper | _D:
        """Get Client Application.

        Get a published marketplace application.

        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/client/applications/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if company_id is not None:
            params["company_id"] = company_id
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
            "ApplicationResponseDataWrapper | _D",
            _to_response(
                ApplicationResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_client_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/client/applications/{id}",
            summary="Get Client Application",
            description="Get a published marketplace application.",
            scopes=(),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_client_applications(
        self,
        *,
        company_id: Annotated[
            str,
            Field(
                description="Your Public API Key / Site ID. See [this article](https://help.klaviyo.com/hc/en-us/articles/115005062267) for more details."
            ),
        ],
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `categories`: `equals` (allowed values: `'accounting'`, `'advertising'`, `'cdp'`, `'crm'`, `'data_warehouse'`, `'design_and_content'`, `'direct_mail'`, `'donations'`, `'ecommerce_platform'`, `'email_service_provider'`, `'event_management'`, `'fundraising'`, `'health_and_wellness'`, `'journey_optimization'`, `'landing_pages_and_forms'`, `'payments'`, `'personalization'`, `'pos'`, `'project_management'`, `'quizzes_and_surveys'`, `'restaurants'`, `'reviews'`, `'rewards'`, `'shipping'`, `'smtp'`, `'subscriptions'`, `'support_and_help_desk'`, `'travel'`, `'workflow_automation'`) `developed_by`: `equals` (string) (supports `not()`)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationResponseDataListWrapper | _D:
        """Get Client Applications.

        List published marketplace applications, newest first.

        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/client/applications"
        params: dict[str, Any] = {}
        if company_id is not None:
            params["company_id"] = company_id
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApplicationResponseDataListWrapper | _D",
            _to_response(
                ApplicationResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_client_applications(
        self,
        *,
        company_id: Annotated[
            str,
            Field(
                description="Your Public API Key / Site ID. See [this article](https://help.klaviyo.com/hc/en-us/articles/115005062267) for more details."
            ),
        ],
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `categories`: `equals` (allowed values: `'accounting'`, `'advertising'`, `'cdp'`, `'crm'`, `'data_warehouse'`, `'design_and_content'`, `'direct_mail'`, `'donations'`, `'ecommerce_platform'`, `'email_service_provider'`, `'event_management'`, `'fundraising'`, `'health_and_wellness'`, `'journey_optimization'`, `'landing_pages_and_forms'`, `'payments'`, `'personalization'`, `'pos'`, `'project_management'`, `'quizzes_and_surveys'`, `'restaurants'`, `'reviews'`, `'rewards'`, `'shipping'`, `'smtp'`, `'subscriptions'`, `'support_and_help_desk'`, `'travel'`, `'workflow_automation'`) `developed_by`: `equals` (string) (supports `not()`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationResponseDataListWrapper | _D]:
        """Iterate every page of `/client/applications`, calling `get_client_applications`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_client_applications(
                company_id=company_id,
                fields_application=fields_application,
                filter=filter,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_client_applications_items(
        self,
        *,
        company_id: Annotated[
            str,
            Field(
                description="Your Public API Key / Site ID. See [this article](https://help.klaviyo.com/hc/en-us/articles/115005062267) for more details."
            ),
        ],
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `categories`: `equals` (allowed values: `'accounting'`, `'advertising'`, `'cdp'`, `'crm'`, `'data_warehouse'`, `'design_and_content'`, `'direct_mail'`, `'donations'`, `'ecommerce_platform'`, `'email_service_provider'`, `'event_management'`, `'fundraising'`, `'health_and_wellness'`, `'journey_optimization'`, `'landing_pages_and_forms'`, `'payments'`, `'personalization'`, `'pos'`, `'project_management'`, `'quizzes_and_surveys'`, `'restaurants'`, `'reviews'`, `'rewards'`, `'shipping'`, `'smtp'`, `'subscriptions'`, `'support_and_help_desk'`, `'travel'`, `'workflow_automation'`) `developed_by`: `equals` (string) (supports `not()`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationResponseData | _D]:
        """Iterate every resource of `/client/applications`, across pages: the
        items of each page `iter_client_applications` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_client_applications`).
        """
        async for page in self.iter_client_applications(
            company_id=company_id,
            fields_application=fields_application,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_client_applications,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/client/applications",
            summary="Get Client Applications",
            description="List published marketplace applications, newest first.\n\nFilter by ``name``, ``categories``, or ``developed_by``. Wrap a ``developed_by`` filter in ``not()`` to exclude a developer.",
            scopes=(),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "name": {"operators": ["contains"]},
                "categories": {
                    "operators": ["equals"],
                    "enum": [
                        "accounting",
                        "advertising",
                        "cdp",
                        "crm",
                        "data_warehouse",
                        "design_and_content",
                        "direct_mail",
                        "donations",
                        "ecommerce_platform",
                        "email_service_provider",
                        "event_management",
                        "fundraising",
                        "health_and_wellness",
                        "journey_optimization",
                        "landing_pages_and_forms",
                        "payments",
                        "personalization",
                        "pos",
                        "project_management",
                        "quizzes_and_surveys",
                        "restaurants",
                        "reviews",
                        "rewards",
                        "shipping",
                        "smtp",
                        "subscriptions",
                        "support_and_help_desk",
                        "travel",
                        "workflow_automation",
                    ],
                },
                "developed_by": {"operators": ["equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_install_for_application(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationInstallResponseDocument | _D:
        """Get Install for Application.

        Get your account's install of an application.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/applications/{_path_segment(id)}/application-install"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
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
            "ApplicationInstallResponseDocument | _D",
            _to_response(
                ApplicationInstallResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_install_for_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}/application-install",
            summary="Get Install for Application",
            description="Get your account's install of an application.\n\nOAuth apps only see their own install and do not need ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_install_id_for_application(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> ApplicationInstallResponseIdOnlyDataWrapper | _D:
        """Get Install ID for Application.

        Get your account's install of an application.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = (
            f"/api/applications/{_path_segment(id)}/relationships/application-install"
        )
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "ApplicationInstallResponseIdOnlyDataWrapper | _D",
            _to_response(
                ApplicationInstallResponseIdOnlyDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_install_id_for_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}/relationships/application-install",
            summary="Get Install ID for Application",
            description="Get your account's install of an application.\n\nOAuth apps only see their own install and do not need ``applications:read``.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_application_relationships_install = _deprecated_alias(
        "get_application_relationships_install", "get_install_id_for_application"
    )

    async def get_install_ids_for_application(
        self,
        id: str,
        *,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationInstallResponseIdOnlyDataListWrapper | _D:
        """Get Install IDs for Application.

        List installs of an application you own, newest first.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = (
            f"/api/applications/{_path_segment(id)}/relationships/application-installs"
        )
        params: dict[str, Any] = {}
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApplicationInstallResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ApplicationInstallResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_install_ids_for_application(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationInstallResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/applications/{id}/relationships/application-installs`, calling `get_install_ids_for_application`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_install_ids_for_application(
                id=id,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_install_ids_for_application_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationInstallResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/applications/{id}/relationships/application-installs`, across pages: the
        items of each page `iter_install_ids_for_application` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_install_ids_for_application`).
        """
        async for page in self.iter_install_ids_for_application(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_install_ids_for_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}/relationships/application-installs",
            summary="Get Install IDs for Application",
            description="List installs of an application you own, newest first.\n\nOAuth apps can list only their own installs, without ``applications:read``; one OAuth app cannot manage another.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_application_relationships_installs = _deprecated_alias(
        "get_application_relationships_installs", "get_install_ids_for_application"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_installs_for_application(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationInstallResponseDataList | _D:
        """Get Installs for Application.

        List installs of an application you own, newest first.

        Scopes: `applications:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/applications/{_path_segment(id)}/application-installs"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        if fields_application_install is not None:
            params["fields[application-install]"] = ",".join(
                str(_x) for _x in fields_application_install
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApplicationInstallResponseDataList | _D",
            _to_response(
                ApplicationInstallResponseDataList,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_installs_for_application(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationInstallResponseDataList | _D]:
        """Iterate every page of `/api/applications/{id}/application-installs`, calling `get_installs_for_application`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_installs_for_application(
                id=id,
                fields_application=fields_application,
                fields_application_install=fields_application_install,
                include=include,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_installs_for_application_items(
        self,
        id: str,
        *,
        fields_application: Annotated[
            list[_ApplicationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_application_install: Annotated[
            list[_ApplicationInstallFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["application"]] | None,
            Field(description="Include related application."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ApplicationInstallResponseData | _D]:
        """Iterate every resource of `/api/applications/{id}/application-installs`, across pages: the
        items of each page `iter_installs_for_application` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_installs_for_application`).
        """
        async for page in self.iter_installs_for_application(
            id=id,
            fields_application=fields_application,
            fields_application_install=fields_application_install,
            include=include,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_installs_for_application,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/applications/{id}/application-installs",
            summary="Get Installs for Application",
            description="List installs of an application you own, newest first.\n\nOAuth apps can list only their own installs, without ``applications:read``; one OAuth app cannot manage another.",
            scopes=("applications:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_application(
        self,
        id: str,
        body: ApplicationUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateApplicationAttributes
        | ApplicationUpdateRequestRequest
        | None = None,
        fields_application: Annotated[
            list[
                Literal[
                    "client_id",
                    "client_secret_jwe",
                    "created_at",
                    "description",
                    "id",
                    "install_url",
                    "oauth_callback_urls",
                    "scopes",
                    "status",
                    "title",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ApplicationManagementResponseDataWrapper | _D | None:
        """Update Application.

        Update an application you own.

        Scopes: `applications:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/applications/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_application is not None:
            params["fields[application]"] = ",".join(
                str(_x) for _x in fields_application
            )
        payload = _build_body(
            ApplicationUpdateRequestRequestDataWrapper,
            body,
            resource_type="application",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ApplicationManagementResponseDataWrapper | _D | None",
            _to_response(
                ApplicationManagementResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_application,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/applications/{id}",
            summary="Update Application",
            description="Update an application you own.\n\nUse this to update application details, such as the application's marketplace listing. Also use this to submit an application for review, withdraw it from review, or unpublish it.\n\nOAuth apps can update only themselves, without ``applications:write``; one OAuth app cannot manage another.",
            scopes=("applications:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
