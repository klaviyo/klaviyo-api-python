# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _deprecated_alias,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    EventBulkExportJobCreateQuery,
    EventBulkExportJobCreateQueryAttributes,
    GetEventBulkExportDownloadListResponse,
    GetEventBulkExportJobStatusRetrieveResponse,
    PostEventBulkExportJobCreateResponse,
)

from .params import (
    CreateEventBulkExportJobAttributes,
    CreateEventBulkExportJobRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BETA_REVISION = "2026-10-15.pre"


class AsyncEvents(Generic[_D]):
    """Klaviyo Events endpoints (BETA). Accessed as `client.beta.Events` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_event_bulk_export_job(
        self,
        body: EventBulkExportJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateEventBulkExportJobAttributes
        | EventBulkExportJobCreateQueryAttributes
        | None = None,
        relationships: CreateEventBulkExportJobRelationships | None = None,
        fields_event_bulk_export_job: Annotated[
            list[Literal["created_at", "id", "status"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostEventBulkExportJobCreateResponse | _D | None:
        """Create Event Bulk Export Job.

        Create a new bulk export job to export events for a given metric within a date range.

        Scopes: `events:read`, `metrics:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/event-bulk-export-jobs"
        params: dict[str, Any] = {}
        if fields_event_bulk_export_job is not None:
            params["fields[event-bulk-export-job]"] = ",".join(
                str(_x) for _x in fields_event_bulk_export_job
            )
        payload = _build_body(
            EventBulkExportJobCreateQuery,
            body,
            resource_type="event-bulk-export-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"metric": ("metric", "metric", False)},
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
            "PostEventBulkExportJobCreateResponse | _D | None",
            _to_response(
                PostEventBulkExportJobCreateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_event_bulk_export_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/event-bulk-export-jobs",
            summary="Create Event Bulk Export Job",
            description="Create a new bulk export job to export events for a given metric within a date range.\n\nThis API is invite-only during beta: access is limited to allow-listed API keys and OAuth applications.\n\nThe export runs asynchronously. Use the returned job ID to check the status and retrieve the download URL when complete.",
            scopes=("events:read", "metrics:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_download_for_event_bulk_export_job(
        self,
        id: str,
        *,
        fields_download: Annotated[
            list[Literal["id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetEventBulkExportDownloadListResponse | _D | None:
        """Get Download for Event Bulk Export Job.

        Download the completed export as a gzipped CSV file.

        Scopes: `events:read`, `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/event-bulk-export-jobs/{_path_segment(id)}/download"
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
            "GetEventBulkExportDownloadListResponse | _D | None",
            _to_response(
                GetEventBulkExportDownloadListResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_download_for_event_bulk_export_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/event-bulk-export-jobs/{id}/download",
            summary="Get Download for Event Bulk Export Job",
            description="Download the completed export as a gzipped CSV file.",
            scopes=("events:read", "metrics:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_event_bulk_export_job_download = _deprecated_alias(
        "get_event_bulk_export_job_download", "get_download_for_event_bulk_export_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_event_bulk_export_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_event_bulk_export_job: Annotated[
            list[Literal["error", "id", "result", "result.expires_at", "status"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetEventBulkExportJobStatusRetrieveResponse | _D:
        """Get Event Bulk Export Job.

        Get the status and details of an event bulk export job.

        Scopes: `events:read`, `metrics:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/event-bulk-export-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_event_bulk_export_job is not None:
            params["fields[event-bulk-export-job]"] = ",".join(
                str(_x) for _x in fields_event_bulk_export_job
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetEventBulkExportJobStatusRetrieveResponse | _D",
            _to_response(
                GetEventBulkExportJobStatusRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_event_bulk_export_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/event-bulk-export-jobs/{job_id}",
            summary="Get Event Bulk Export Job",
            description="Get the status and details of an event bulk export job.\n\nWhen the job is complete, the response will include the expiration and file size of the exported events file.",
            scopes=("events:read", "metrics:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
