# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    BrandFontCreateQuery,
    BrandFontCreateQueryAttributes,
    BrandFontPartialUpdateQuery,
    BrandFontPartialUpdateQueryAttributes,
    BrandFormDefaultPartialUpdateQuery,
    BrandFormDefaultPartialUpdateQueryAttributes,
    GetBrandFontResponse,
    GetBrandFontResponseCollection,
    GetBrandFormDefaultResponse,
    GetBrandFormDefaultResponseCollection,
    PatchBrandFontResponse,
    PatchBrandFormDefaultResponse,
    PostBrandFontResponse,
)

from .params import (
    CreateBrandFontAttributes,
    UpdateBrandFontAttributes,
    UpdateBrandFormDefaultAttributes,
    UpdateBrandFormDefaultRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BrandButtonFields = Literal[
    "border",
    "border.border_color",
    "border.border_style",
    "border.border_width",
    "border.is_border_active",
    "id",
    "is_primary",
    "name",
    "preview_page_hex",
    "spacing",
    "spacing.padding_bottom",
    "spacing.padding_left",
    "spacing.padding_right",
    "spacing.padding_top",
    "style",
    "style.background_color",
    "style.border_radius",
    "style.box_shadow",
    "style.is_shadow_active",
    "text",
    "text.color",
    "text.font_family",
    "text.font_size",
    "text.font_style",
    "text.font_weight",
    "text.letter_spacing",
    "text.text_decoration",
]
_BrandFontFields = Literal[
    "fallback", "family", "font_family", "font_type", "id", "name", "variants"
]
_BrandFormDefaultFields = Literal[
    "background_color",
    "body_text",
    "body_text.color",
    "body_text.font_family",
    "body_text.font_size",
    "body_text.font_style",
    "body_text.font_weight",
    "body_text.letter_spacing",
    "body_text.text_decoration",
    "corner_radius",
    "heading_text",
    "heading_text.color",
    "heading_text.font_family",
    "heading_text.font_size",
    "heading_text.font_style",
    "heading_text.font_weight",
    "heading_text.letter_spacing",
    "heading_text.text_decoration",
    "id",
    "input",
    "input.background_color",
    "input.border_color",
    "input.corner_radius",
    "input.focus_border_color",
    "input.input_field_height",
    "input.input_text",
    "input.input_text.color",
    "input.input_text.font_family",
    "input.input_text.font_size",
    "input.input_text.font_style",
    "input.input_text.font_weight",
    "input.input_text.letter_spacing",
    "input.input_text.text_decoration",
    "input.label_text",
    "input.label_text.color",
    "input.label_text.font_family",
    "input.label_text.font_size",
    "input.label_text.font_style",
    "input.label_text.font_weight",
    "input.label_text.letter_spacing",
    "input.label_text.text_decoration",
    "input.placeholder_text",
    "input.placeholder_text.color",
    "input.placeholder_text.font_family",
    "input.placeholder_text.font_size",
    "input.placeholder_text.font_style",
    "input.placeholder_text.font_weight",
    "input.placeholder_text.letter_spacing",
    "input.placeholder_text.text_decoration",
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncBrands(Generic[_D]):
    """Klaviyo Brands endpoints (BETA). Accessed as `client.beta.Brands` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_brand_font(
        self,
        body: BrandFontCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateBrandFontAttributes
        | BrandFontCreateQueryAttributes
        | None = None,
        fields_brand_font: Annotated[
            list[_BrandFontFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBrandFontResponse | _D | None:
        """Create Brand Font.

        Add a Google or web-safe font to the brand font library.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/brand-fonts"
        params: dict[str, Any] = {}
        if fields_brand_font is not None:
            params["fields[brand-font]"] = ",".join(str(_x) for _x in fields_brand_font)
        payload = _build_body(
            BrandFontCreateQuery,
            body,
            resource_type="brand-font",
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
            "PostBrandFontResponse | _D | None",
            _to_response(
                PostBrandFontResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_brand_font,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/brand-fonts",
            summary="Create Brand Font",
            description="Add a Google or web-safe font to the brand font library.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_brand_font(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the Google or web-safe brand font to delete."),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Brand Font.

        Remove a Google or web-safe font from the brand font library.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/brand-fonts/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_brand_font,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/brand-fonts/{id}",
            summary="Delete Brand Font",
            description="Remove a Google or web-safe font from the brand font library.\n\nUploaded and Adobe fonts cannot be deleted through this API.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_font(
        self,
        id: Annotated[str, Field(description="The ID of the brand font.")],
        *,
        fields_brand_font: Annotated[
            list[_BrandFontFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandFontResponse | _D:
        """Get Brand Font.

        Get the brand font with the given ID.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-fonts/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_font is not None:
            params["fields[brand-font]"] = ",".join(str(_x) for _x in fields_brand_font)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetBrandFontResponse | _D",
            _to_response(
                GetBrandFontResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_brand_font,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-fonts/{id}",
            summary="Get Brand Font",
            description="Get the brand font with the given ID.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_fonts(
        self,
        *,
        fields_brand_font: Annotated[
            list[_BrandFontFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandFontResponseCollection | _D:
        """Get Brand Fonts.

        Get all fonts in the brand font library for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-fonts"
        params: dict[str, Any] = {}
        if fields_brand_font is not None:
            params["fields[brand-font]"] = ",".join(str(_x) for _x in fields_brand_font)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetBrandFontResponseCollection | _D",
            _to_response(
                GetBrandFontResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_fonts,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-fonts",
            summary="Get Brand Fonts",
            description="Get all fonts in the brand font library for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_form_default(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the brand form defaults (must equal the account ID)."
            ),
        ],
        *,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_form_default: Annotated[
            list[_BrandFormDefaultFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["brand-button", "secondary-brand-button"]] | None,
            Field(
                description="Include related brand-button or secondary-brand-button."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandFormDefaultResponse | _D:
        """Get Brand Form Default.

        Get the brand form defaults for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-form-defaults/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        if fields_brand_form_default is not None:
            params["fields[brand-form-default]"] = ",".join(
                str(_x) for _x in fields_brand_form_default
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
            "GetBrandFormDefaultResponse | _D",
            _to_response(
                GetBrandFormDefaultResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_form_default,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-form-defaults/{id}",
            summary="Get Brand Form Default",
            description="Get the brand form defaults for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_form_defaults(
        self,
        *,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_form_default: Annotated[
            list[_BrandFormDefaultFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["brand-button", "secondary-brand-button"]] | None,
            Field(
                description="Include related brand-button or secondary-brand-button."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandFormDefaultResponseCollection | _D:
        """Get Brand Form Defaults.

        List the brand form defaults for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-form-defaults"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        if fields_brand_form_default is not None:
            params["fields[brand-form-default]"] = ",".join(
                str(_x) for _x in fields_brand_form_default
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
            "GetBrandFormDefaultResponseCollection | _D",
            _to_response(
                GetBrandFormDefaultResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_form_defaults,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-form-defaults",
            summary="Get Brand Form Defaults",
            description="List the brand form defaults for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_font(
        self,
        id: Annotated[str, Field(description="The ID of the brand font.")],
        body: BrandFontPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandFontAttributes
        | BrandFontPartialUpdateQueryAttributes
        | None = None,
        fields_brand_font: Annotated[
            list[_BrandFontFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandFontResponse | _D | None:
        """Update Brand Font.

        Update a Google or web-safe font in the brand font library.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/brand-fonts/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_font is not None:
            params["fields[brand-font]"] = ",".join(str(_x) for _x in fields_brand_font)
        payload = _build_body(
            BrandFontPartialUpdateQuery,
            body,
            resource_type="brand-font",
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
            "PatchBrandFontResponse | _D | None",
            _to_response(
                PatchBrandFontResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_font,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-fonts/{id}",
            summary="Update Brand Font",
            description="Update a Google or web-safe font in the brand font library.\n\nUploaded and Adobe fonts cannot be updated through this API.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_form_default(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the brand form defaults (must equal the account ID)."
            ),
        ],
        body: BrandFormDefaultPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandFormDefaultAttributes
        | BrandFormDefaultPartialUpdateQueryAttributes
        | None = None,
        relationships: UpdateBrandFormDefaultRelationships | None = None,
        fields_brand_form_default: Annotated[
            list[_BrandFormDefaultFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandFormDefaultResponse | _D | None:
        """Update Brand Form Default.

        Partial update of the brand form defaults for the authenticated account.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/brand-form-defaults/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_form_default is not None:
            params["fields[brand-form-default]"] = ",".join(
                str(_x) for _x in fields_brand_form_default
            )
        payload = _build_body(
            BrandFormDefaultPartialUpdateQuery,
            body,
            resource_type="brand-form-default",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "brand-button": ("brand-button", "brand-button", False),
                "secondary-brand-button": (
                    "secondary-brand-button",
                    "brand-button",
                    False,
                ),
            },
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
            "PatchBrandFormDefaultResponse | _D | None",
            _to_response(
                PatchBrandFormDefaultResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_form_default,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-form-defaults/{id}",
            summary="Update Brand Form Default",
            description="Partial update of the brand form defaults for the authenticated account.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
