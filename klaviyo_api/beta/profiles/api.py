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
    GetProfileBulkExportDownloadListResponse,
    GetProfileBulkExportJobStatusRetrieveResponse,
    GetProfileTypeRelationshipResponseCollection,
    GetProfileTypesRelationshipsResponseCollection,
    GetRecordResponseCollection,
    PostProfileBulkExportJobCreateResponse,
    ProfileBulkExportJobCreateQuery,
    ProfileBulkExportJobCreateQueryAttributes,
    RecordResponseResource,
)

from .params import (
    CreateProfileBulkExportJobAttributes,
    CreateProfileBulkExportJobRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BETA_REVISION = "2026-10-15.pre"


class AsyncProfiles(Generic[_D]):
    """Klaviyo Profiles endpoints (BETA). Accessed as `client.beta.Profiles` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_profile_bulk_export_job(
        self,
        body: ProfileBulkExportJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateProfileBulkExportJobAttributes
        | ProfileBulkExportJobCreateQueryAttributes
        | None = None,
        relationships: CreateProfileBulkExportJobRelationships | None = None,
        fields_profile_bulk_export_job: Annotated[
            list[Literal["created_at", "id", "status"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostProfileBulkExportJobCreateResponse | _D | None:
        """Create Profile Bulk Export Job.

        Create a new bulk export job to export profiles from a given group (list or segment).

        Scopes: `lists:read`, `profiles:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-bulk-export-jobs"
        params: dict[str, Any] = {}
        if fields_profile_bulk_export_job is not None:
            params["fields[profile-bulk-export-job]"] = ",".join(
                str(_x) for _x in fields_profile_bulk_export_job
            )
        payload = _build_body(
            ProfileBulkExportJobCreateQuery,
            body,
            resource_type="profile-bulk-export-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "list": ("list", "list", False),
                "segment": ("segment", "segment", False),
            },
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
            "PostProfileBulkExportJobCreateResponse | _D | None",
            _to_response(
                PostProfileBulkExportJobCreateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_profile_bulk_export_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-bulk-export-jobs",
            summary="Create Profile Bulk Export Job",
            description="Create a new bulk export job to export profiles from a given group (list or segment).\n\nThis API is invite-only during beta: access is limited to allow-listed API keys and OAuth applications.\n\nThe export runs asynchronously. Use the returned job ID to check the status and retrieve the download URL when complete.",
            scopes=("lists:read", "profiles:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_download_for_profile_bulk_export_job(
        self,
        id: str,
        *,
        fields_download: Annotated[
            list[Literal["id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileBulkExportDownloadListResponse | _D | None:
        """Get Download for Profile Bulk Export Job.

        Download the completed export as a gzipped CSV file.

        Scopes: `lists:read`, `profiles:read`, `segments:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profile-bulk-export-jobs/{_path_segment(id)}/download"
        params: dict[str, Any] = {}
        if fields_download is not None:
            params["fields[download]"] = ",".join(str(_x) for _x in fields_download)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetProfileBulkExportDownloadListResponse | _D | None",
            _to_response(
                GetProfileBulkExportDownloadListResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_download_for_profile_bulk_export_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-export-jobs/{id}/download",
            summary="Get Download for Profile Bulk Export Job",
            description="Download the completed export as a gzipped CSV file.",
            scopes=("lists:read", "profiles:read", "segments:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_bulk_export_job_download = _deprecated_alias(
        "get_profile_bulk_export_job_download",
        "get_download_for_profile_bulk_export_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_records_for_profile(
        self,
        id: Annotated[str, Field(description="The ID of the profile.")],
        *,
        fields_object_record: Annotated[
            list[Literal["id", "record_properties"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string) `object_type_relationship_id`: `equals` (string)"
            ),
        ],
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
            Literal["date_added", "-date_added"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetRecordResponseCollection | _D:
        """Get Object Records for Profile.

        Get object records related to a profile.

        Scopes: `custom-objects:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/object-records"
        params: dict[str, Any] = {}
        if fields_object_record is not None:
            params["fields[object-record]"] = ",".join(
                str(_x) for _x in fields_object_record
            )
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
            "GetRecordResponseCollection | _D",
            _to_response(
                GetRecordResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_object_records_for_profile(
        self,
        id: Annotated[str, Field(description="The ID of the profile.")],
        *,
        fields_object_record: Annotated[
            list[Literal["id", "record_properties"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string) `object_type_relationship_id`: `equals` (string)"
            ),
        ],
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["date_added", "-date_added"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetRecordResponseCollection | _D]:
        """Iterate every page of `/api/profiles/{id}/object-records`, calling `get_object_records_for_profile`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_object_records_for_profile(
                id=id,
                fields_object_record=fields_object_record,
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

    async def iter_object_records_for_profile_items(
        self,
        id: Annotated[str, Field(description="The ID of the profile.")],
        *,
        fields_object_record: Annotated[
            list[Literal["id", "record_properties"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string) `object_type_relationship_id`: `equals` (string)"
            ),
        ],
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["date_added", "-date_added"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResponseResource | _D]:
        """Iterate every resource of `/api/profiles/{id}/object-records`, across pages: the
        items of each page `iter_object_records_for_profile` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_object_records_for_profile`).
        """
        async for page in self.iter_object_records_for_profile(
            id=id,
            fields_object_record=fields_object_record,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_object_records_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/object-records",
            summary="Get Object Records for Profile",
            description="Get object records related to a profile.\n\nBoth an `object_type_id` and an `object_type_relationship_id` filter are required, combined in a single `filter` parameter, e.g. `?filter=and(equals(object_type_id,'<object_type_id>'),equals(object_type_relationship_id,'<object_type_relationship_id>'))`.\n\nRetrieve these IDs from `GET /api/object-types/` and `GET /api/object-types/{id}/relationships/profile-object-types/`.\n\nRecords can be sorted by `date_added` in ascending and descending order, e.g. `?sort=date_added` or `?sort=-date_added`.",
            scopes=("custom-objects:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "object_type_id": {"operators": ["equals"]},
                "object_type_relationship_id": {"operators": ["equals"]},
            },
        ),
    )

    get_profile_object_records = _deprecated_alias(
        "get_profile_object_records", "get_object_records_for_profile"
    )

    async def get_object_type_ids_for_profile(
        self,
        id: Annotated[str, Field(description="The ID of the profile.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfileTypesRelationshipsResponseCollection | _D:
        """Get Object Type IDs for Profile.

        Get the object-type relationships available for a profile with the given profile ID.

        Scopes: `custom-objects:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/relationships/profile-object-types"
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "GetProfileTypesRelationshipsResponseCollection | _D",
            _to_response(
                GetProfileTypesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_type_ids_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/relationships/profile-object-types",
            summary="Get Object Type IDs for Profile",
            description="Get the object-type relationships available for a profile with the given profile ID.",
            scopes=("custom-objects:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_relationships_object_types = _deprecated_alias(
        "get_profile_relationships_object_types", "get_object_type_ids_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_types_for_profile(
        self,
        id: Annotated[str, Field(description="The ID of the profile.")],
        *,
        fields_profile_object_type: Annotated[
            list[Literal["id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileTypeRelationshipResponseCollection | _D:
        """Get Object Types for Profile.

        Get the object-type relationships available for a profile.

        Scopes: `custom-objects:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/profile-object-types"
        params: dict[str, Any] = {}
        if fields_profile_object_type is not None:
            params["fields[profile-object-type]"] = ",".join(
                str(_x) for _x in fields_profile_object_type
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetProfileTypeRelationshipResponseCollection | _D",
            _to_response(
                GetProfileTypeRelationshipResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_types_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/profile-object-types",
            summary="Get Object Types for Profile",
            description="Get the object-type relationships available for a profile.\n\nEach entry carries the `object_type_id` and `relationship_id` needed to fetch related records via `GET /api/profiles/{id}/object-records/`.",
            scopes=("custom-objects:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_object_types = _deprecated_alias(
        "get_profile_object_types", "get_object_types_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profile_bulk_export_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_profile_bulk_export_job: Annotated[
            list[Literal["error", "id", "result", "result.expires_at", "status"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileBulkExportJobStatusRetrieveResponse | _D:
        """Get Profile Bulk Export Job.

        Get the status and details of a profile bulk export job.

        Scopes: `lists:read`, `profiles:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profile-bulk-export-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_profile_bulk_export_job is not None:
            params["fields[profile-bulk-export-job]"] = ",".join(
                str(_x) for _x in fields_profile_bulk_export_job
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetProfileBulkExportJobStatusRetrieveResponse | _D",
            _to_response(
                GetProfileBulkExportJobStatusRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_profile_bulk_export_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-export-jobs/{job_id}",
            summary="Get Profile Bulk Export Job",
            description="Get the status and details of a profile bulk export job.\n\nWhen the job is complete, the response will include the expiration and file size of the exported profiles file.",
            scopes=("lists:read", "profiles:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
