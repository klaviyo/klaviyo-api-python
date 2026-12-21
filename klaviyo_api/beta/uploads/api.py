# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    UploadCreateRequestRequest,
    UploadCreateRequestRequestDataWrapper,
    UploadResponseDataWrapper,
    UploadStatusResponseData,
    UploadStatusResponseDataListWrapper,
    UploadStatusResponseDataWrapper,
)

from .params import (
    CreateUploadAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_UploadFields = Literal[
    "claim_expires_at",
    "content_type",
    "created_at",
    "id",
    "rejection_reason",
    "size",
    "status",
    "upload_url_expires_at",
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncUploads(Generic[_D]):
    """Klaviyo Uploads endpoints (BETA). Accessed as `client.beta.Uploads` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_upload(
        self,
        body: UploadCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateUploadAttributes | UploadCreateRequestRequest | None = None,
        fields_upload: Annotated[
            list[
                Literal[
                    "claim_expires_at",
                    "content_type",
                    "id",
                    "size",
                    "status",
                    "upload_headers",
                    "upload_url",
                    "upload_url_expires_at",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> UploadResponseDataWrapper | _D | None:
        """Create Upload.

        Create an upload.

        Rate limit: Burst: 3/s · Steady: 100/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/uploads"
        params: dict[str, Any] = {}
        if fields_upload is not None:
            params["fields[upload]"] = ",".join(str(_x) for _x in fields_upload)
        payload = _build_body(
            UploadCreateRequestRequestDataWrapper,
            body,
            resource_type="upload",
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
            "UploadResponseDataWrapper | _D | None",
            _to_response(
                UploadResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_upload,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/uploads",
            summary="Create Upload",
            description="Create an upload.\n\nReturns an upload key and a presigned URL. Send the file to the URL with an HTTP PUT and the headers in `upload_headers`, then pass the upload key to an API that accepts files.\n\nNo scope is needed. The API that uses the upload key checks its own scopes.",
            scopes=(),
            rate_limits=("Burst: 3/s", "Steady: 100/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_upload(
        self,
        id: str,
        *,
        fields_upload: Annotated[
            list[_UploadFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> UploadStatusResponseDataWrapper | _D:
        """Get Upload.

        Retrieve the status of an upload.

        Scopes: `uploads:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/uploads/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_upload is not None:
            params["fields[upload]"] = ",".join(str(_x) for _x in fields_upload)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "UploadStatusResponseDataWrapper | _D",
            _to_response(
                UploadStatusResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_upload,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/uploads/{id}",
            summary="Get Upload",
            description="Retrieve the status of an upload.\n\nThe status of an expired upload is the status it had. Compare `claim_expires_at` with the current time.",
            scopes=("uploads:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_uploads(
        self,
        *,
        fields_upload: Annotated[
            list[_UploadFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> UploadStatusResponseDataListWrapper | _D:
        """Get Uploads.

        List uploads, newest first.

        Scopes: `uploads:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/uploads"
        params: dict[str, Any] = {}
        if fields_upload is not None:
            params["fields[upload]"] = ",".join(str(_x) for _x in fields_upload)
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
            "UploadStatusResponseDataListWrapper | _D",
            _to_response(
                UploadStatusResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_uploads(
        self,
        *,
        fields_upload: Annotated[
            list[_UploadFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[UploadStatusResponseDataListWrapper | _D]:
        """Iterate every page of `/api/uploads`, calling `get_uploads`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_uploads(
                fields_upload=fields_upload,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_uploads_items(
        self,
        *,
        fields_upload: Annotated[
            list[_UploadFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[UploadStatusResponseData | _D]:
        """Iterate every resource of `/api/uploads`, across pages: the
        items of each page `iter_uploads` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_uploads`).
        """
        async for page in self.iter_uploads(
            fields_upload=fields_upload,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_uploads,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/uploads",
            summary="Get Uploads",
            description="List uploads, newest first.\n\nUploads are listed until about a day after their upload key expires.",
            scopes=("uploads:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
