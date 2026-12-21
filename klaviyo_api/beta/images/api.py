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
    ImageCreateFromUploadQuery,
    ImageCreateFromUploadQueryAttributes,
    PostImageResponse,
)

from .params import (
    UploadImageFromUrlAttributes,
    UploadImageFromUrlRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BETA_REVISION = "2026-10-15.pre"


class AsyncImages(Generic[_D]):
    """Klaviyo Images endpoints (BETA). Accessed as `client.beta.Images` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def upload_image_from_url(
        self,
        body: ImageCreateFromUploadQuery | dict[str, Any] | None = None,
        *,
        attributes: UploadImageFromUrlAttributes
        | ImageCreateFromUploadQueryAttributes
        | None = None,
        relationships: UploadImageFromUrlRelationships | None = None,
        fields_image: Annotated[
            list[
                Literal[
                    "format", "hidden", "id", "image_url", "name", "size", "updated_at"
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostImageResponse | _D | None:
        """Upload Image From URL.

        Import an image from a url or data uri, or create it from an upload key.

        Scopes: `images:write`.
        Rate limit: Burst: 3/s · Steady: 100/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/images"
        params: dict[str, Any] = {}
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        payload = _build_body(
            ImageCreateFromUploadQuery,
            body,
            resource_type="image",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"upload": ("upload", "upload", False)},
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
            description="Import an image from a url or data uri, or create it from an upload key.\n\nIf you want to upload an image from a file, use the Upload Image From File endpoint instead.\n\nReturns 404 with the code `upload_not_found` if the `upload` does not exist.",
            scopes=("images:write",),
            rate_limits=("Burst: 3/s", "Steady: 100/m"),
        ),
    )

    create_image = _deprecated_alias("create_image", "upload_image_from_url")
