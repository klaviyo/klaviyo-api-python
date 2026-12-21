# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, BinaryIO, Generic, Literal, TYPE_CHECKING, cast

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
    GetImageResponse,
    GetImageResponseCollection,
    ImageCreateQuery,
    ImageCreateQueryAttributes,
    ImagePartialUpdateQuery,
    ImagePartialUpdateQueryAttributes,
    ImageResponseResource,
    PatchImageResponse,
    PostImageResponse,
)

from .params import (
    UpdateImageAttributes,
    UploadImageFromUrlAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ImageFields = Literal[
    "format", "hidden", "id", "image_url", "name", "size", "updated_at"
]


class AsyncImages(Generic[_D]):
    """Klaviyo Images endpoints. Accessed as `client.Images` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_image(
        self,
        id: Annotated[str, Field(description="The ID of the image")],
        *,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetImageResponse | _D | None:
        """Get Image.

        Get the image with the given image ID.

        Scopes: `images:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/images/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetImageResponse | _D | None",
            _to_response(
                GetImageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_image,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/images/{id}",
            summary="Get Image",
            description="Get the image with the given image ID.",
            scopes=("images:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_images(
        self,
        *,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `format`: `any`, `equals` (string) `name`: `any`, `contains`, `ends-with`, `equals`, `starts-with` (string) `size`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `hidden`: `any`, `equals` (boolean)"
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
            Literal[
                "format",
                "-format",
                "id",
                "-id",
                "name",
                "-name",
                "size",
                "-size",
                "updated_at",
                "-updated_at",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetImageResponseCollection | _D:
        """Get Images.

        Get all images in an account.

        Scopes: `images:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/images"
        params: dict[str, Any] = {}
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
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
            "GetImageResponseCollection | _D",
            _to_response(
                GetImageResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_images(
        self,
        *,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `format`: `any`, `equals` (string) `name`: `any`, `contains`, `ends-with`, `equals`, `starts-with` (string) `size`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `hidden`: `any`, `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "format",
                "-format",
                "id",
                "-id",
                "name",
                "-name",
                "size",
                "-size",
                "updated_at",
                "-updated_at",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetImageResponseCollection | _D]:
        """Iterate every page of `/api/images`, calling `get_images`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_images(
                fields_image=fields_image,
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

    async def iter_images_items(
        self,
        *,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `format`: `any`, `equals` (string) `name`: `any`, `contains`, `ends-with`, `equals`, `starts-with` (string) `size`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (integer) `hidden`: `any`, `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "format",
                "-format",
                "id",
                "-id",
                "name",
                "-name",
                "size",
                "-size",
                "updated_at",
                "-updated_at",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ImageResponseResource | _D]:
        """Iterate every resource of `/api/images`, across pages: the
        items of each page `iter_images` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_images`).
        """
        async for page in self.iter_images(
            fields_image=fields_image,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_images,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/images",
            summary="Get Images",
            description="Get all images in an account.",
            scopes=("images:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "updated_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "format": {"operators": ["any", "equals"]},
                "name": {
                    "operators": [
                        "any",
                        "contains",
                        "ends-with",
                        "equals",
                        "starts-with",
                    ]
                },
                "size": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "int",
                },
                "hidden": {"operators": ["any", "equals"], "type": "bool"},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_image(
        self,
        id: Annotated[str, Field(description="The ID of the image")],
        body: ImagePartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateImageAttributes
        | ImagePartialUpdateQueryAttributes
        | None = None,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchImageResponse | _D | None:
        """Update Image.

        Update the image with the given image ID.

        Scopes: `images:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/images/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        payload = _build_body(
            ImagePartialUpdateQuery,
            body,
            resource_type="image",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchImageResponse | _D | None",
            _to_response(
                PatchImageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_image,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/images/{id}",
            summary="Update Image",
            description="Update the image with the given image ID.",
            scopes=("images:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def upload_image_from_file(
        self,
        *,
        file: Annotated[
            bytes | BinaryIO,
            Field(
                description="The image file to upload. Supported image formats: jpeg,png,gif. Maximum image size: 5MB."
            ),
        ],
        name: Annotated[
            str | None,
            Field(
                description="A name for the image. Defaults to the filename if not provided. If the name matches an existing image, a suffix will be added."
            ),
        ] = None,
        hidden: Annotated[
            bool | None,
            Field(description="If true, this image is not shown in the asset library."),
        ] = None,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostImageResponse | _D | None:
        """Upload Image From File.

        Upload an image from a file.

        Scopes: `images:write`.
        Rate limit: Burst: 3/s · Steady: 100/m.
        """
        path = "/api/image-upload"
        params: dict[str, Any] = {}
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        form_data: dict[str, Any] = {}
        form_files: dict[str, Any] = {}
        if isinstance(file, str):
            raise TypeError(
                'file takes bytes or a binary file, not a path: pass open(path, "rb")'
            )
        form_files["file"] = file
        if name is not None:
            form_data["name"] = name
        if hidden is not None:
            form_data["hidden"] = "true" if hidden else "false"
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            data=form_data or None,
            files=form_files or None,
            options=request_options,
        )
        return cast(
            "PostImageResponse | _D | None",
            _to_response(
                PostImageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        upload_image_from_file,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/image-upload",
            summary="Upload Image From File",
            description="Upload an image from a file.\n\nIf you want to import an image from an existing url or a data uri, use the Upload Image From URL endpoint instead.",
            scopes=("images:write",),
            rate_limits=("Burst: 3/s", "Steady: 100/m"),
        ),
    )

    create_image_upload = _deprecated_alias(
        "create_image_upload", "upload_image_from_file"
    )

    @requires_dict_responses_for_sparse_fields
    async def upload_image_from_url(
        self,
        body: ImageCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: UploadImageFromUrlAttributes
        | ImageCreateQueryAttributes
        | None = None,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostImageResponse | _D | None:
        """Upload Image From URL.

        Import an image from a url or data uri.

        Scopes: `images:write`.
        Rate limit: Burst: 3/s · Steady: 100/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/images"
        params: dict[str, Any] = {}
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        payload = _build_body(
            ImageCreateQuery,
            body,
            resource_type="image",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostImageResponse | _D | None",
            _to_response(
                PostImageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        upload_image_from_url,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/images",
            summary="Upload Image From URL",
            description="Import an image from a url or data uri.\n\nIf you want to upload an image from a file, use the Upload Image From File endpoint instead.",
            scopes=("images:write",),
            rate_limits=("Burst: 3/s", "Steady: 100/m"),
        ),
    )

    create_image = _deprecated_alias("create_image", "upload_image_from_url")
