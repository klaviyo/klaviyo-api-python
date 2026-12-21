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
    LiveEventCreateRequestRequest,
    LiveEventCreateRequestRequestDataWrapper,
    LiveEventResponseData,
    LiveEventResponseDataListWrapper,
    LiveEventResponseDocument,
    LiveEventUpdateRequestRequest,
    LiveEventUpdateRequestRequestDataWrapper,
    LocationBulkCreateJobCreateRequestRequest,
    LocationBulkCreateJobCreateRequestRequestDataWrapper,
    LocationBulkCreateJobResponseDataListWrapper,
    LocationBulkCreateJobResponseDataWrapper,
    LocationCreateRequestRequest,
    LocationCreateRequestRequestDataWrapper,
    LocationHubSettingResponseDataWrapper,
    LocationHubSettingUpdateRequestRequest,
    LocationHubSettingUpdateRequestRequestDataWrapper,
    LocationImportErrorResponseDataListWrapper,
    LocationImportErrorResponseIdOnlyDataListWrapper,
    LocationResponseData,
    LocationResponseDataListWrapper,
    LocationResponseDocument,
    LocationResponseIdOnlyDataListWrapper,
    LocationUpdateRequestRequest,
    LocationUpdateRequestRequestDataWrapper,
    ProximitySegmentDefinitionQueryRequest,
    ProximitySegmentDefinitionQueryRequestDataWrapper,
    ProximitySegmentDefinitionResponseDataWrapper,
    SegmentIdentifierRequestDataListWrapper,
    SegmentResponseData,
    SegmentResponseDataListWrapper,
    SegmentResponseIdOnlyData,
    SegmentResponseIdOnlyDataListWrapper,
)

from .params import (
    CreateLocationAttributes,
    CreateLocationBulkCreateJobAttributes,
    CreateLocationLiveEventAttributes,
    CreateLocationLiveEventRelationships,
    QueryProximitySegmentDefinitionAttributes,
    QueryProximitySegmentDefinitionRelationships,
    UpdateLocationAttributes,
    UpdateLocationHubSettingAttributes,
    UpdateLocationLiveEventAttributes,
    UpdateLocationLiveEventRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_LocationBulkCreateJobFields = Literal[
    "completed_at",
    "completed_count",
    "created_at",
    "failed_count",
    "id",
    "started_at",
    "status",
    "total_count",
]
_LocationFields = Literal[
    "address1",
    "address2",
    "city",
    "country",
    "description",
    "email",
    "features",
    "geocode_status",
    "id",
    "latitude",
    "longitude",
    "manager_email",
    "manager_name",
    "name",
    "phone_number",
    "profile_count",
    "profile_property_value",
    "region",
    "segment_count",
    "type_label",
    "url",
    "zip",
]
_LocationHubSettingFields = Literal["id", "profile_property_key_name"]
_LocationLiveEventFields = Literal[
    "address1",
    "address2",
    "city",
    "country",
    "description",
    "ends_at",
    "event_type",
    "geocode_status",
    "id",
    "latitude",
    "longitude",
    "name",
    "profile_count",
    "profile_property_value",
    "region",
    "segment_count",
    "starts_at",
    "timezone",
    "url",
    "zip",
]
_SegmentFields = Literal["created", "definition", "id", "linked_at", "name", "updated"]

_BETA_REVISION = "2026-10-15.pre"


class AsyncLocationHub(Generic[_D]):
    """Klaviyo LocationHub endpoints (BETA). Accessed as `client.beta.LocationHub` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def add_segments_to_location(
        self,
        id: str,
        body: SegmentIdentifierRequestDataListWrapper | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Add Segments to Location.

        Link existing segments to a location.

        Scopes: `locations:write`, `segments:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/locations/{_path_segment(id)}/relationships/segments"
        payload = _build_body(
            SegmentIdentifierRequestDataListWrapper,
            body,
            resource_type="segment",
            ids=ids,
            required=True,
        )
        await self._t.request(
            "POST", path, json=payload, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        add_segments_to_location,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/locations/{id}/relationships/segments",
            summary="Add Segments to Location",
            description="Link existing segments to a location.\n\nSegments already linked to this location are left alone, so sending the same request twice changes nothing. A segment linked to a *different* location moves to this one.\n\nTo create a new segment first, use `POST /api/segments`.",
            scopes=("locations:write", "segments:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_location_relationships_segments = _deprecated_alias(
        "create_location_relationships_segments", "add_segments_to_location"
    )

    async def add_segments_to_location_live_event(
        self,
        id: str,
        body: SegmentIdentifierRequestDataListWrapper | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Add Segments to Location Live Event.

        Link existing segments to a live event.

        Scopes: `locations:write`, `segments:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/location-live-events/{_path_segment(id)}/relationships/segments"
        payload = _build_body(
            SegmentIdentifierRequestDataListWrapper,
            body,
            resource_type="segment",
            ids=ids,
            required=True,
        )
        await self._t.request(
            "POST", path, json=payload, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        add_segments_to_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/location-live-events/{id}/relationships/segments",
            summary="Add Segments to Location Live Event",
            description="Link existing segments to a live event.\n\nSegments already linked to this event are left alone, so sending the same request twice changes nothing. A segment linked to a *different* live event or location moves to this one.\n\nTo create a new segment first, use `POST /api/segments`.",
            scopes=("locations:write", "segments:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_location_live_event_relationships_segments = _deprecated_alias(
        "create_location_live_event_relationships_segments",
        "add_segments_to_location_live_event",
    )

    @requires_dict_responses_for_sparse_fields
    async def create_location(
        self,
        body: LocationCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateLocationAttributes
        | LocationCreateRequestRequest
        | None = None,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["segments"]] | None,
            Field(description="Include related segments."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationResponseDocument | _D | None:
        """Create Location.

        Create a physical location.

        Scopes: `locations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/locations"
        params: dict[str, Any] = {}
        if fields_location is not None:
            params["fields[location]"] = ",".join(str(_x) for _x in fields_location)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            LocationCreateRequestRequestDataWrapper,
            body,
            resource_type="location",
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
            "LocationResponseDocument | _D | None",
            _to_response(
                LocationResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_location,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/locations",
            summary="Create Location",
            description="Create a physical location.\n\nThe location has to be placeable on a map: supply either a full address (`address1`, `city`, `zip`, and `country`, plus `region` in countries that have states or provinces, such as the US, Canada, and Australia), or both `latitude` and `longitude`. Klaviyo geocodes whatever is supplied and fills in the remaining address fields it can resolve, so `latitude` and `longitude` may be absent from the response until geocoding finishes — check `geocode_status`.",
            scopes=("locations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_location_bulk_create_job(
        self,
        body: LocationBulkCreateJobCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateLocationBulkCreateJobAttributes
        | LocationBulkCreateJobCreateRequestRequest
        | None = None,
        fields_location_bulk_create_job: Annotated[
            list[_LocationBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationBulkCreateJobResponseDataWrapper | _D | None:
        """Create Location Bulk Create Job.

        Create locations and proximity segments in the background.

        Scopes: `locations:write`, `segments:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/location-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_location_bulk_create_job is not None:
            params["fields[location-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_location_bulk_create_job
            )
        payload = _build_body(
            LocationBulkCreateJobCreateRequestRequestDataWrapper,
            body,
            resource_type="location-bulk-create-job",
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
            "LocationBulkCreateJobResponseDataWrapper | _D | None",
            _to_response(
                LocationBulkCreateJobResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_location_bulk_create_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/location-bulk-create-jobs",
            summary="Create Location Bulk Create Job",
            description="Create locations and proximity segments in the background.\n\nSend 1 to 500 embedded `location` resources. Poll the returned job, then follow its `locations` and `import-errors` relationships for the result.",
            scopes=("locations:write", "segments:write"),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_location_live_event(
        self,
        body: LiveEventCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateLocationLiveEventAttributes
        | LiveEventCreateRequestRequest
        | None = None,
        relationships: CreateLocationLiveEventRelationships | None = None,
        fields_location_live_event: Annotated[
            list[_LocationLiveEventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["segments"]] | None,
            Field(description="Include related segments."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LiveEventResponseDocument | _D | None:
        """Create Location Live Event.

        Create an in-person event.

        Scopes: `locations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/location-live-events"
        params: dict[str, Any] = {}
        if fields_location_live_event is not None:
            params["fields[location-live-event]"] = ",".join(
                str(_x) for _x in fields_location_live_event
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            LiveEventCreateRequestRequestDataWrapper,
            body,
            resource_type="location-live-event",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"host-locations": ("host-locations", "location", True)},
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
            "LiveEventResponseDocument | _D | None",
            _to_response(
                LiveEventResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/location-live-events",
            summary="Create Location Live Event",
            description="Create an in-person event.\n\nThe event has to be placeable on a map: supply either a full address (`address1`, `city`, `zip`, and `country`, plus `region` in countries that have states or provinces, such as the US, Canada, and Australia), or both `latitude` and `longitude`. Klaviyo geocodes whatever is supplied and fills in the remaining address fields it can resolve, so `latitude` and `longitude` may be absent from the response until geocoding finishes — check `geocode_status`.",
            scopes=("locations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_location(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Location.

        Delete a physical location.

        Scopes: `locations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/locations/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_location,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/locations/{id}",
            summary="Delete Location",
            description="Delete a physical location.\n\nSegments defined by proximity to this location stop matching new profiles, and the location profile property is no longer written for it.",
            scopes=("locations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_location_live_event(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Location Live Event.

        Delete an in-person event.

        Scopes: `locations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-live-events/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/location-live-events/{id}",
            summary="Delete Location Live Event",
            description="Delete an in-person event.\n\nSegments linked to this event stop matching new profiles, and the location profile property is no longer written for it.",
            scopes=("locations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_import_error_ids_for_location_bulk_create_job(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> LocationImportErrorResponseIdOnlyDataListWrapper | _D:
        """Get Import Error IDs for Location Bulk Create Job.

        Get row-level errors for a completed bulk create job.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-bulk-create-jobs/{_path_segment(id)}/relationships/import-errors"
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "LocationImportErrorResponseIdOnlyDataListWrapper | _D",
            _to_response(
                LocationImportErrorResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_import_error_ids_for_location_bulk_create_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-bulk-create-jobs/{id}/relationships/import-errors",
            summary="Get Import Error IDs for Location Bulk Create Job",
            description="Get row-level errors for a completed bulk create job.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_bulk_create_job_relationships_import_errors = _deprecated_alias(
        "get_location_bulk_create_job_relationships_import_errors",
        "get_import_error_ids_for_location_bulk_create_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_import_errors_for_location_bulk_create_job(
        self,
        id: str,
        *,
        fields_import_error: Annotated[
            list[Literal["code", "detail", "id", "original_payload", "source", "title"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationImportErrorResponseDataListWrapper | _D:
        """Get Import Errors for Location Bulk Create Job.

        Get row-level errors for a completed bulk create job.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-bulk-create-jobs/{_path_segment(id)}/import-errors"
        params: dict[str, Any] = {}
        if fields_import_error is not None:
            params["fields[import-error]"] = ",".join(
                str(_x) for _x in fields_import_error
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "LocationImportErrorResponseDataListWrapper | _D",
            _to_response(
                LocationImportErrorResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_import_errors_for_location_bulk_create_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-bulk-create-jobs/{id}/import-errors",
            summary="Get Import Errors for Location Bulk Create Job",
            description="Get row-level errors for a completed bulk create job.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_bulk_create_job_import_errors = _deprecated_alias(
        "get_location_bulk_create_job_import_errors",
        "get_import_errors_for_location_bulk_create_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_location(
        self,
        id: str,
        *,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["segments"]] | None,
            Field(description="Include related segments."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationResponseDocument | _D:
        """Get Location.

        Get a physical location by id.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/locations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location is not None:
            params["fields[location]"] = ",".join(str(_x) for _x in fields_location)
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
            "LocationResponseDocument | _D",
            _to_response(
                LocationResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_location,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/locations/{id}",
            summary="Get Location",
            description="Get a physical location by id.\n\nReturns `404` if the id belongs to an in-person event rather than a physical location. Pass `?include=segments` to populate the linked segment ids and count; included segments carry their id only, no attributes.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_location_bulk_create_job(
        self,
        id: str,
        *,
        fields_location_bulk_create_job: Annotated[
            list[_LocationBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationBulkCreateJobResponseDataWrapper | _D:
        """Get Location Bulk Create Job.

        Get a bulk create job and its progress.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-bulk-create-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location_bulk_create_job is not None:
            params["fields[location-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_location_bulk_create_job
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "LocationBulkCreateJobResponseDataWrapper | _D",
            _to_response(
                LocationBulkCreateJobResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_location_bulk_create_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-bulk-create-jobs/{id}",
            summary="Get Location Bulk Create Job",
            description="Get a bulk create job and its progress.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_location_bulk_create_jobs(
        self,
        *,
        fields_location_bulk_create_job: Annotated[
            list[_LocationBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created_at`: `greater-or-equal` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationBulkCreateJobResponseDataListWrapper | _D:
        """Get Location Bulk Create Jobs.

        Get API bulk location creation jobs, newest first.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/location-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_location_bulk_create_job is not None:
            params["fields[location-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_location_bulk_create_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "LocationBulkCreateJobResponseDataListWrapper | _D",
            _to_response(
                LocationBulkCreateJobResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_location_bulk_create_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-bulk-create-jobs",
            summary="Get Location Bulk Create Jobs",
            description="Get API bulk location creation jobs, newest first.\n\nDefaults to jobs created in the last 7 days. Filter on `created_at` to look back up to 90 days.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "created_at": {"operators": ["greater-or-equal"], "type": "datetime"}
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_location_hub_setting(
        self,
        id: str,
        *,
        fields_location_hub_setting: Annotated[
            list[_LocationHubSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationHubSettingResponseDataWrapper | _D:
        """Get Location Hub Setting.

        Get Location Hub settings for an account.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-hub-settings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location_hub_setting is not None:
            params["fields[location-hub-setting]"] = ",".join(
                str(_x) for _x in fields_location_hub_setting
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "LocationHubSettingResponseDataWrapper | _D",
            _to_response(
                LocationHubSettingResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_location_hub_setting,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-hub-settings/{id}",
            summary="Get Location Hub Setting",
            description="Get Location Hub settings for an account.\n\nThe resource id is the account id. Returns the effective profile property key name Location Hub uses when linking profiles to locations.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_location_ids_for_location_bulk_create_job(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> LocationResponseIdOnlyDataListWrapper | _D:
        """Get Location IDs for Location Bulk Create Job.

        Get the locations successfully created by a job.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-bulk-create-jobs/{_path_segment(id)}/relationships/locations"
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "LocationResponseIdOnlyDataListWrapper | _D",
            _to_response(
                LocationResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_location_ids_for_location_bulk_create_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-bulk-create-jobs/{id}/relationships/locations",
            summary="Get Location IDs for Location Bulk Create Job",
            description="Get the locations successfully created by a job.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_bulk_create_job_relationships_locations = _deprecated_alias(
        "get_location_bulk_create_job_relationships_locations",
        "get_location_ids_for_location_bulk_create_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_location_live_event(
        self,
        id: str,
        *,
        fields_location_live_event: Annotated[
            list[_LocationLiveEventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["segments"]] | None,
            Field(description="Include related segments."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LiveEventResponseDocument | _D:
        """Get Location Live Event.

        Get an in-person event by id.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-live-events/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location_live_event is not None:
            params["fields[location-live-event]"] = ",".join(
                str(_x) for _x in fields_location_live_event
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
            "LiveEventResponseDocument | _D",
            _to_response(
                LiveEventResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-live-events/{id}",
            summary="Get Location Live Event",
            description="Get an in-person event by id.\n\nReturns `404` if the id belongs to a physical location rather than a live event. Pass `?include=segments` to populate the linked segment ids and count; included segments carry their id only, no attributes.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_location_live_events(
        self,
        *,
        fields_location_live_event: Annotated[
            list[_LocationLiveEventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        sort: Literal[
            "name",
            "-name",
            "created_at",
            "-created_at",
            "updated_at",
            "-updated_at",
            "starts_at",
            "-starts_at",
        ]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> LiveEventResponseDataListWrapper | _D:
        """Get Location Live Events.

        Get the in-person events in an account.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/location-live-events"
        params: dict[str, Any] = {}
        if fields_location_live_event is not None:
            params["fields[location-live-event]"] = ",".join(
                str(_x) for _x in fields_location_live_event
            )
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
            "LiveEventResponseDataListWrapper | _D",
            _to_response(
                LiveEventResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_location_live_events(
        self,
        *,
        fields_location_live_event: Annotated[
            list[_LocationLiveEventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        sort: Literal[
            "name",
            "-name",
            "created_at",
            "-created_at",
            "updated_at",
            "-updated_at",
            "starts_at",
            "-starts_at",
        ]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[LiveEventResponseDataListWrapper | _D]:
        """Iterate every page of `/api/location-live-events`, calling `get_location_live_events`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_location_live_events(
                fields_location_live_event=fields_location_live_event,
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

    async def iter_location_live_events_items(
        self,
        *,
        fields_location_live_event: Annotated[
            list[_LocationLiveEventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        sort: Literal[
            "name",
            "-name",
            "created_at",
            "-created_at",
            "updated_at",
            "-updated_at",
            "starts_at",
            "-starts_at",
        ]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[LiveEventResponseData | _D]:
        """Iterate every resource of `/api/location-live-events`, across pages: the
        items of each page `iter_location_live_events` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_location_live_events`).
        """
        async for page in self.iter_location_live_events(
            fields_location_live_event=fields_location_live_event,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_location_live_events,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-live-events",
            summary="Get Location Live Events",
            description="Get the in-person events in an account.\n\nReturns pop-ups, conferences, and other in-person events. Physical locations are a separate resource and are not returned here.\n\nReturns a maximum of 100 events per page (default 25), newest first unless another `sort` is requested.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_locations(
        self,
        *,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        sort: Literal[
            "name", "-name", "created_at", "-created_at", "updated_at", "-updated_at"
        ]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> LocationResponseDataListWrapper | _D:
        """Get Locations.

        Get the physical locations in an account.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/locations"
        params: dict[str, Any] = {}
        if fields_location is not None:
            params["fields[location]"] = ",".join(str(_x) for _x in fields_location)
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
            "LocationResponseDataListWrapper | _D",
            _to_response(
                LocationResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_locations(
        self,
        *,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        sort: Literal[
            "name", "-name", "created_at", "-created_at", "updated_at", "-updated_at"
        ]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[LocationResponseDataListWrapper | _D]:
        """Iterate every page of `/api/locations`, calling `get_locations`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_locations(
                fields_location=fields_location,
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

    async def iter_locations_items(
        self,
        *,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        sort: Literal[
            "name", "-name", "created_at", "-created_at", "updated_at", "-updated_at"
        ]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[LocationResponseData | _D]:
        """Iterate every resource of `/api/locations`, across pages: the
        items of each page `iter_locations` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_locations`).
        """
        async for page in self.iter_locations(
            fields_location=fields_location,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_locations,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/locations",
            summary="Get Locations",
            description="Get the physical locations in an account.\n\nReturns stores, venues, and other physical places. In-person events are a separate resource and are not returned here.\n\nReturns a maximum of 100 locations per page (default 25), newest first unless another `sort` is requested.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_locations_for_location_bulk_create_job(
        self,
        id: str,
        *,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationResponseDataListWrapper | _D:
        """Get Locations for Location Bulk Create Job.

        Get the locations successfully created by a job.

        Scopes: `locations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-bulk-create-jobs/{_path_segment(id)}/locations"
        params: dict[str, Any] = {}
        if fields_location is not None:
            params["fields[location]"] = ",".join(str(_x) for _x in fields_location)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "LocationResponseDataListWrapper | _D",
            _to_response(
                LocationResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_locations_for_location_bulk_create_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-bulk-create-jobs/{id}/locations",
            summary="Get Locations for Location Bulk Create Job",
            description="Get the locations successfully created by a job.",
            scopes=("locations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_bulk_create_job_locations = _deprecated_alias(
        "get_location_bulk_create_job_locations",
        "get_locations_for_location_bulk_create_job",
    )

    async def get_segment_ids_for_location(
        self,
        id: str,
        *,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SegmentResponseIdOnlyDataListWrapper | _D:
        """Get Segment IDs for Location.

        Get the segments linked to a location.

        Scopes: `locations:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/locations/{_path_segment(id)}/relationships/segments"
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
            "SegmentResponseIdOnlyDataListWrapper | _D",
            _to_response(
                SegmentResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_segment_ids_for_location(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/locations/{id}/relationships/segments`, calling `get_segment_ids_for_location`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_segment_ids_for_location(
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

    async def iter_segment_ids_for_location_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/locations/{id}/relationships/segments`, across pages: the
        items of each page `iter_segment_ids_for_location` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_segment_ids_for_location`).
        """
        async for page in self.iter_segment_ids_for_location(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_segment_ids_for_location,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/locations/{id}/relationships/segments",
            summary="Get Segment IDs for Location",
            description="Get the segments linked to a location.\n\nA segment is linked to at most one physical location, so a location's segments are the ones that target it.\n\nSegment details are read from the segments service and cached for five minutes, so a segment renamed moments ago may still report its old name.",
            scopes=("locations:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_relationships_segments = _deprecated_alias(
        "get_location_relationships_segments", "get_segment_ids_for_location"
    )

    async def get_segment_ids_for_location_live_event(
        self,
        id: str,
        *,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SegmentResponseIdOnlyDataListWrapper | _D:
        """Get Segment IDs for Location Live Event.

        Get the segments linked to a live event.

        Scopes: `locations:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-live-events/{_path_segment(id)}/relationships/segments"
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
            "SegmentResponseIdOnlyDataListWrapper | _D",
            _to_response(
                SegmentResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_segment_ids_for_location_live_event(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/location-live-events/{id}/relationships/segments`, calling `get_segment_ids_for_location_live_event`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_segment_ids_for_location_live_event(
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

    async def iter_segment_ids_for_location_live_event_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/location-live-events/{id}/relationships/segments`, across pages: the
        items of each page `iter_segment_ids_for_location_live_event` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_segment_ids_for_location_live_event`).
        """
        async for page in self.iter_segment_ids_for_location_live_event(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_segment_ids_for_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-live-events/{id}/relationships/segments",
            summary="Get Segment IDs for Location Live Event",
            description="Get the segments linked to a live event.\n\nA segment is linked to at most one live event or physical location, so an event's segments are the ones that target it.\n\nSegment details are read from the segments service and cached for five minutes, so a segment renamed moments ago may still report its old name.",
            scopes=("locations:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_live_event_relationships_segments = _deprecated_alias(
        "get_location_live_event_relationships_segments",
        "get_segment_ids_for_location_live_event",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_segments_for_location(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SegmentResponseDataListWrapper | _D:
        """Get Segments for Location.

        Get the segments linked to a location.

        Scopes: `locations:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/locations/{_path_segment(id)}/segments"
        params: dict[str, Any] = {}
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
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
            "SegmentResponseDataListWrapper | _D",
            _to_response(
                SegmentResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_segments_for_location(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseDataListWrapper | _D]:
        """Iterate every page of `/api/locations/{id}/segments`, calling `get_segments_for_location`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_segments_for_location(
                id=id,
                fields_segment=fields_segment,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_segments_for_location_items(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseData | _D]:
        """Iterate every resource of `/api/locations/{id}/segments`, across pages: the
        items of each page `iter_segments_for_location` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_segments_for_location`).
        """
        async for page in self.iter_segments_for_location(
            id=id,
            fields_segment=fields_segment,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_segments_for_location,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/locations/{id}/segments",
            summary="Get Segments for Location",
            description="Get the segments linked to a location.\n\nA segment is linked to at most one physical location, so a location's segments are the ones that target it.\n\nSegment details are read from the segments service and cached for five minutes, so a segment renamed moments ago may still report its old name.",
            scopes=("locations:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_segments = _deprecated_alias(
        "get_location_segments", "get_segments_for_location"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_segments_for_location_live_event(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SegmentResponseDataListWrapper | _D:
        """Get Segments for Location Live Event.

        Get the segments linked to a live event.

        Scopes: `locations:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/location-live-events/{_path_segment(id)}/segments"
        params: dict[str, Any] = {}
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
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
            "SegmentResponseDataListWrapper | _D",
            _to_response(
                SegmentResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_segments_for_location_live_event(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseDataListWrapper | _D]:
        """Iterate every page of `/api/location-live-events/{id}/segments`, calling `get_segments_for_location_live_event`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_segments_for_location_live_event(
                id=id,
                fields_segment=fields_segment,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_segments_for_location_live_event_items(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SegmentResponseData | _D]:
        """Iterate every resource of `/api/location-live-events/{id}/segments`, across pages: the
        items of each page `iter_segments_for_location_live_event` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_segments_for_location_live_event`).
        """
        async for page in self.iter_segments_for_location_live_event(
            id=id,
            fields_segment=fields_segment,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_segments_for_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/location-live-events/{id}/segments",
            summary="Get Segments for Location Live Event",
            description="Get the segments linked to a live event.\n\nA segment is linked to at most one live event or physical location, so an event's segments are the ones that target it.\n\nSegment details are read from the segments service and cached for five minutes, so a segment renamed moments ago may still report its old name.",
            scopes=("locations:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_location_live_event_segments = _deprecated_alias(
        "get_location_live_event_segments", "get_segments_for_location_live_event"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_proximity_segment_definition(
        self,
        body: ProximitySegmentDefinitionQueryRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: QueryProximitySegmentDefinitionAttributes
        | ProximitySegmentDefinitionQueryRequest
        | None = None,
        relationships: QueryProximitySegmentDefinitionRelationships | None = None,
        fields_proximity_segment_definition: Annotated[
            list[Literal["definition", "id", "name"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ProximitySegmentDefinitionResponseDataWrapper | _D | None:
        """Create Proximity Segment Definition.

        Build a segment definition that targets profiles near a location.

        Scopes: `locations:read`, `segments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/proximity-segment-definitions"
        params: dict[str, Any] = {}
        if fields_proximity_segment_definition is not None:
            params["fields[proximity-segment-definition]"] = ",".join(
                str(_x) for _x in fields_proximity_segment_definition
            )
        payload = _build_body(
            ProximitySegmentDefinitionQueryRequestDataWrapper,
            body,
            resource_type="proximity-segment-definition",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"location": ("location", "location", False)},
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
            "ProximitySegmentDefinitionResponseDataWrapper | _D | None",
            _to_response(
                ProximitySegmentDefinitionResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_proximity_segment_definition,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/proximity-segment-definitions",
            summary="Create Proximity Segment Definition",
            description="Build a segment definition that targets profiles near a location.\n\nNothing is created or stored. Pass the returned `name` and `definition` to `POST /api/segments`, then link the result with `POST /api/locations/{id}/relationships/segments`.\n\nThe definition matches on the location's postal code and country, so a location missing either cannot produce one.",
            scopes=("locations:read", "segments:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_proximity_segment_definition = _deprecated_alias(
        "create_proximity_segment_definition", "query_proximity_segment_definition"
    )

    async def remove_segments_from_location(
        self,
        id: str,
        body: SegmentIdentifierRequestDataListWrapper | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Segments from Location.

        Unlink segments from a location.

        Scopes: `locations:write`, `segments:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/locations/{_path_segment(id)}/relationships/segments"
        payload = _build_body(
            SegmentIdentifierRequestDataListWrapper,
            body,
            resource_type="segment",
            ids=ids,
            required=True,
        )
        await self._t.request(
            "DELETE",
            path,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return None

    setattr(
        remove_segments_from_location,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/locations/{id}/relationships/segments",
            summary="Remove Segments from Location",
            description="Unlink segments from a location.\n\nThe segments themselves are not deleted; they stop targeting this location. Ids that aren't linked are ignored, so sending the same request twice changes nothing.",
            scopes=("locations:write", "segments:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_location_relationships_segments = _deprecated_alias(
        "delete_location_relationships_segments", "remove_segments_from_location"
    )

    async def remove_segments_from_location_live_event(
        self,
        id: str,
        body: SegmentIdentifierRequestDataListWrapper | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Segments from Location Live Event.

        Unlink segments from a live event.

        Scopes: `locations:write`, `segments:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/location-live-events/{_path_segment(id)}/relationships/segments"
        payload = _build_body(
            SegmentIdentifierRequestDataListWrapper,
            body,
            resource_type="segment",
            ids=ids,
            required=True,
        )
        await self._t.request(
            "DELETE",
            path,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return None

    setattr(
        remove_segments_from_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/location-live-events/{id}/relationships/segments",
            summary="Remove Segments from Location Live Event",
            description="Unlink segments from a live event.\n\nThe segments themselves are not deleted; they stop targeting this event. Ids that aren't linked are ignored, so sending the same request twice changes nothing.",
            scopes=("locations:write", "segments:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_location_live_event_relationships_segments = _deprecated_alias(
        "delete_location_live_event_relationships_segments",
        "remove_segments_from_location_live_event",
    )

    @requires_dict_responses_for_sparse_fields
    async def update_location(
        self,
        id: str,
        body: LocationUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateLocationAttributes
        | LocationUpdateRequestRequest
        | None = None,
        fields_location: Annotated[
            list[_LocationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["segments"]] | None,
            Field(description="Include related segments."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationResponseDocument | _D | None:
        """Update Location.

        Update a physical location.

        Scopes: `locations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/locations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location is not None:
            params["fields[location]"] = ",".join(str(_x) for _x in fields_location)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            LocationUpdateRequestRequestDataWrapper,
            body,
            resource_type="location",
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
            "LocationResponseDocument | _D | None",
            _to_response(
                LocationResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_location,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/locations/{id}",
            summary="Update Location",
            description="Update a physical location.\n\nOnly the fields present in the request body change. Sending any address or coordinate field re-geocodes the location, which resets `geocode_status` and can change `latitude` and `longitude`.",
            scopes=("locations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_location_hub_setting(
        self,
        id: str,
        body: LocationHubSettingUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateLocationHubSettingAttributes
        | LocationHubSettingUpdateRequestRequest
        | None = None,
        fields_location_hub_setting: Annotated[
            list[_LocationHubSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LocationHubSettingResponseDataWrapper | _D | None:
        """Update Location Hub Setting.

        Update Location Hub settings for an account.

        Scopes: `locations:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/location-hub-settings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location_hub_setting is not None:
            params["fields[location-hub-setting]"] = ",".join(
                str(_x) for _x in fields_location_hub_setting
            )
        payload = _build_body(
            LocationHubSettingUpdateRequestRequestDataWrapper,
            body,
            resource_type="location-hub-setting",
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
            "LocationHubSettingResponseDataWrapper | _D | None",
            _to_response(
                LocationHubSettingResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_location_hub_setting,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/location-hub-settings/{id}",
            summary="Update Location Hub Setting",
            description="Update Location Hub settings for an account.\n\nThe resource id is the account id. Only ``profile_property_key_name`` can be changed today.",
            scopes=("locations:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_location_live_event(
        self,
        id: str,
        body: LiveEventUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateLocationLiveEventAttributes
        | LiveEventUpdateRequestRequest
        | None = None,
        relationships: UpdateLocationLiveEventRelationships | None = None,
        fields_location_live_event: Annotated[
            list[_LocationLiveEventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["segments"]] | None,
            Field(description="Include related segments."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> LiveEventResponseDocument | _D | None:
        """Update Location Live Event.

        Update an in-person event.

        Scopes: `locations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/location-live-events/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_location_live_event is not None:
            params["fields[location-live-event]"] = ",".join(
                str(_x) for _x in fields_location_live_event
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            LiveEventUpdateRequestRequestDataWrapper,
            body,
            resource_type="location-live-event",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"host-locations": ("host-locations", "location", True)},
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
            "LiveEventResponseDocument | _D | None",
            _to_response(
                LiveEventResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_location_live_event,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/location-live-events/{id}",
            summary="Update Location Live Event",
            description="Update an in-person event.\n\nOnly the fields present in the request body change. Sending any address or coordinate field re-geocodes the event, which resets `geocode_status` and can change `latitude` and `longitude`.",
            scopes=("locations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
