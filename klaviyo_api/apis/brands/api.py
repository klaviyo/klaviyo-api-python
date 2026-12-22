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
    BrandButtonCreateQuery,
    BrandButtonCreateQueryAttributes,
    BrandButtonPartialUpdateQuery,
    BrandButtonPartialUpdateQueryAttributes,
    BrandColorCreateQuery,
    BrandColorCreateQueryAttributes,
    BrandColorPartialUpdateQuery,
    BrandColorPartialUpdateQueryAttributes,
    BrandEmailDefaultPartialUpdateQuery,
    BrandEmailDefaultPartialUpdateQueryAttributes,
    BrandLogoCreateQuery,
    BrandLogoCreateQueryAttributes,
    BrandLogoPartialUpdateQuery,
    BrandLogoPartialUpdateQueryAttributes,
    BrandSocialGroupCreateQuery,
    BrandSocialGroupCreateQueryAttributes,
    BrandSocialGroupPartialUpdateQuery,
    BrandSocialGroupPartialUpdateQueryAttributes,
    BrandVoicePartialUpdateQuery,
    BrandVoicePartialUpdateQueryAttributes,
    GetBrandButtonResponse,
    GetBrandButtonResponseCollection,
    GetBrandColorResponse,
    GetBrandColorResponseCollection,
    GetBrandEmailDefaultResponse,
    GetBrandEmailDefaultResponseCollection,
    GetBrandLogoResponse,
    GetBrandLogoResponseCollection,
    GetBrandSocialGroupResponse,
    GetBrandSocialGroupResponseCollection,
    GetBrandVoiceResponse,
    PatchBrandButtonResponse,
    PatchBrandColorResponse,
    PatchBrandEmailDefaultResponse,
    PatchBrandLogoResponse,
    PatchBrandSocialGroupResponse,
    PatchBrandVoiceResponse,
    PostBrandButtonResponse,
    PostBrandColorResponse,
    PostBrandLogoResponse,
    PostBrandSocialGroupResponse,
)

from .params import (
    CreateBrandButtonAttributes,
    CreateBrandColorAttributes,
    CreateBrandLogoAttributes,
    CreateBrandLogoRelationships,
    CreateBrandSocialGroupAttributes,
    UpdateBrandButtonAttributes,
    UpdateBrandColorAttributes,
    UpdateBrandEmailDefaultAttributes,
    UpdateBrandEmailDefaultRelationships,
    UpdateBrandLogoAttributes,
    UpdateBrandLogoRelationships,
    UpdateBrandSocialGroupAttributes,
    UpdateBrandVoiceAttributes,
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
_BrandColorFields = Literal["colors", "id", "name"]
_BrandEmailDefaultFields = Literal[
    "body",
    "body.background_color",
    "body.body_background_color",
    "body.h1_text",
    "body.h1_text.color",
    "body.h1_text.font_family",
    "body.h1_text.font_size",
    "body.h1_text.font_style",
    "body.h1_text.font_weight",
    "body.h1_text.letter_spacing",
    "body.h1_text.text_decoration",
    "body.h2_text",
    "body.h2_text.color",
    "body.h2_text.font_family",
    "body.h2_text.font_size",
    "body.h2_text.font_style",
    "body.h2_text.font_weight",
    "body.h2_text.letter_spacing",
    "body.h2_text.text_decoration",
    "body.h3_text",
    "body.h3_text.color",
    "body.h3_text.font_family",
    "body.h3_text.font_size",
    "body.h3_text.font_style",
    "body.h3_text.font_weight",
    "body.h3_text.letter_spacing",
    "body.h3_text.text_decoration",
    "body.h4_text",
    "body.h4_text.color",
    "body.h4_text.font_family",
    "body.h4_text.font_size",
    "body.h4_text.font_style",
    "body.h4_text.font_weight",
    "body.h4_text.letter_spacing",
    "body.h4_text.text_decoration",
    "body.link_text",
    "body.link_text.color",
    "body.link_text.font_family",
    "body.link_text.font_size",
    "body.link_text.font_style",
    "body.link_text.font_weight",
    "body.link_text.letter_spacing",
    "body.link_text.text_decoration",
    "body.text",
    "body.text.color",
    "body.text.font_family",
    "body.text.font_size",
    "body.text.font_style",
    "body.text.font_weight",
    "body.text.letter_spacing",
    "body.text.text_decoration",
    "footer",
    "footer.background_color",
    "footer.link_text",
    "footer.link_text.color",
    "footer.link_text.font_family",
    "footer.link_text.font_size",
    "footer.link_text.font_style",
    "footer.link_text.font_weight",
    "footer.link_text.letter_spacing",
    "footer.link_text.text_decoration",
    "footer.social_group_color",
    "footer.text",
    "footer.text.color",
    "footer.text.font_family",
    "footer.text.font_size",
    "footer.text.font_style",
    "footer.text.font_weight",
    "footer.text.letter_spacing",
    "footer.text.text_decoration",
    "header",
    "header.background_color",
    "header.link_text",
    "header.link_text.color",
    "header.link_text.font_family",
    "header.link_text.font_size",
    "header.link_text.font_style",
    "header.link_text.font_weight",
    "header.link_text.letter_spacing",
    "header.link_text.text_decoration",
    "header.links",
    "header.logo_max_width",
    "id",
]
_BrandLogoFields = Literal["alt_text", "height", "id", "link_url", "name", "width"]
_BrandSocialGroupFields = Literal["id", "name", "social_links"]
_BrandVoiceFields = Literal["id", "language_patterns", "tone_descriptors", "version"]
_ImageFields = Literal[
    "format", "hidden", "id", "image_url", "name", "size", "updated_at"
]


class AsyncBrands(Generic[_D]):
    """Klaviyo Brands endpoints. Accessed as `client.Brands` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_brand_button(
        self,
        body: BrandButtonCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateBrandButtonAttributes
        | BrandButtonCreateQueryAttributes
        | None = None,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBrandButtonResponse | _D | None:
        """Create Brand Button.

        Create a new brand button.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/brand-buttons"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        payload = _build_body(
            BrandButtonCreateQuery,
            body,
            resource_type="brand-button",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostBrandButtonResponse | _D | None",
            _to_response(
                PostBrandButtonResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_brand_button,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/brand-buttons",
            summary="Create Brand Button",
            description="Create a new brand button.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_brand_color(
        self,
        body: BrandColorCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateBrandColorAttributes
        | BrandColorCreateQueryAttributes
        | None = None,
        fields_brand_color: Annotated[
            list[_BrandColorFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBrandColorResponse | _D | None:
        """Create Brand Color.

        Create a new brand color group.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/brand-colors"
        params: dict[str, Any] = {}
        if fields_brand_color is not None:
            params["fields[brand-color]"] = ",".join(
                str(_x) for _x in fields_brand_color
            )
        payload = _build_body(
            BrandColorCreateQuery,
            body,
            resource_type="brand-color",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostBrandColorResponse | _D | None",
            _to_response(
                PostBrandColorResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_brand_color,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/brand-colors",
            summary="Create Brand Color",
            description="Create a new brand color group.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_brand_logo(
        self,
        body: BrandLogoCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateBrandLogoAttributes
        | BrandLogoCreateQueryAttributes
        | None = None,
        relationships: CreateBrandLogoRelationships | None = None,
        fields_brand_logo: Annotated[
            list[_BrandLogoFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBrandLogoResponse | _D | None:
        """Create Brand Logo.

        Create a new brand logo.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/brand-logos"
        params: dict[str, Any] = {}
        if fields_brand_logo is not None:
            params["fields[brand-logo]"] = ",".join(str(_x) for _x in fields_brand_logo)
        payload = _build_body(
            BrandLogoCreateQuery,
            body,
            resource_type="brand-logo",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"image": ("image", "image", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostBrandLogoResponse | _D | None",
            _to_response(
                PostBrandLogoResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_brand_logo,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/brand-logos",
            summary="Create Brand Logo",
            description="Create a new brand logo.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_brand_social_group(
        self,
        body: BrandSocialGroupCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateBrandSocialGroupAttributes
        | BrandSocialGroupCreateQueryAttributes
        | None = None,
        fields_brand_social_group: Annotated[
            list[_BrandSocialGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBrandSocialGroupResponse | _D | None:
        """Create Brand Social Group.

        Create a new brand social group.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/brand-social-groups"
        params: dict[str, Any] = {}
        if fields_brand_social_group is not None:
            params["fields[brand-social-group]"] = ",".join(
                str(_x) for _x in fields_brand_social_group
            )
        payload = _build_body(
            BrandSocialGroupCreateQuery,
            body,
            resource_type="brand-social-group",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostBrandSocialGroupResponse | _D | None",
            _to_response(
                PostBrandSocialGroupResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_brand_social_group,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/brand-social-groups",
            summary="Create Brand Social Group",
            description="Create a new brand social group.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_brand_button(
        self,
        id: Annotated[str, Field(description="The ID of the brand button.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Brand Button.

        Delete the brand button with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/brand-buttons/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_brand_button,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/brand-buttons/{id}",
            summary="Delete Brand Button",
            description="Delete the brand button with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_brand_color(
        self,
        id: Annotated[str, Field(description="The ID of the brand color group.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Brand Color.

        Delete the brand color group with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/brand-colors/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_brand_color,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/brand-colors/{id}",
            summary="Delete Brand Color",
            description="Delete the brand color group with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_brand_logo(
        self,
        id: Annotated[str, Field(description="The ID of the brand logo.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Brand Logo.

        Delete the brand logo with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/brand-logos/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_brand_logo,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/brand-logos/{id}",
            summary="Delete Brand Logo",
            description="Delete the brand logo with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_brand_social_group(
        self,
        id: Annotated[str, Field(description="The ID of the brand social group.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Brand Social Group.

        Delete the brand social group with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/brand-social-groups/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_brand_social_group,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/brand-social-groups/{id}",
            summary="Delete Brand Social Group",
            description="Delete the brand social group with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_button(
        self,
        id: Annotated[str, Field(description="The ID of the brand button.")],
        *,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandButtonResponse | _D:
        """Get Brand Button.

        Get the brand button with the given ID.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-buttons/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandButtonResponse | _D",
            _to_response(
                GetBrandButtonResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_button,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-buttons/{id}",
            summary="Get Brand Button",
            description="Get the brand button with the given ID.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_buttons(
        self,
        *,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandButtonResponseCollection | _D:
        """Get Brand Buttons.

        Get all brand buttons for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-buttons"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandButtonResponseCollection | _D",
            _to_response(
                GetBrandButtonResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_buttons,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-buttons",
            summary="Get Brand Buttons",
            description="Get all brand buttons for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_color(
        self,
        id: Annotated[str, Field(description="The ID of the brand color group.")],
        *,
        fields_brand_color: Annotated[
            list[_BrandColorFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandColorResponse | _D:
        """Get Brand Color.

        Get the brand color group with the given ID.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-colors/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_color is not None:
            params["fields[brand-color]"] = ",".join(
                str(_x) for _x in fields_brand_color
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandColorResponse | _D",
            _to_response(
                GetBrandColorResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_color,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-colors/{id}",
            summary="Get Brand Color",
            description="Get the brand color group with the given ID.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_colors(
        self,
        *,
        fields_brand_color: Annotated[
            list[_BrandColorFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandColorResponseCollection | _D:
        """Get Brand Colors.

        Get all brand color groups for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-colors"
        params: dict[str, Any] = {}
        if fields_brand_color is not None:
            params["fields[brand-color]"] = ",".join(
                str(_x) for _x in fields_brand_color
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandColorResponseCollection | _D",
            _to_response(
                GetBrandColorResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_colors,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-colors",
            summary="Get Brand Colors",
            description="Get all brand color groups for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_email_default(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the brand email defaults (must equal the account ID)."
            ),
        ],
        *,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_email_default: Annotated[
            list[_BrandEmailDefaultFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_logo: Annotated[
            list[_BrandLogoFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_social_group: Annotated[
            list[_BrandSocialGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["brand-button", "brand-logo", "brand-social-group"]] | None,
            Field(
                description="Include related brand-button, brand-logo, or brand-social-group."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandEmailDefaultResponse | _D:
        """Get Brand Email Default.

        Get the brand email defaults for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-email-defaults/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        if fields_brand_email_default is not None:
            params["fields[brand-email-default]"] = ",".join(
                str(_x) for _x in fields_brand_email_default
            )
        if fields_brand_logo is not None:
            params["fields[brand-logo]"] = ",".join(str(_x) for _x in fields_brand_logo)
        if fields_brand_social_group is not None:
            params["fields[brand-social-group]"] = ",".join(
                str(_x) for _x in fields_brand_social_group
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandEmailDefaultResponse | _D",
            _to_response(
                GetBrandEmailDefaultResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_email_default,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-email-defaults/{id}",
            summary="Get Brand Email Default",
            description="Get the brand email defaults for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_email_defaults(
        self,
        *,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_email_default: Annotated[
            list[_BrandEmailDefaultFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_logo: Annotated[
            list[_BrandLogoFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_brand_social_group: Annotated[
            list[_BrandSocialGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["brand-button", "brand-logo", "brand-social-group"]] | None,
            Field(
                description="Include related brand-button, brand-logo, or brand-social-group."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandEmailDefaultResponseCollection | _D:
        """Get Brand Email Defaults.

        List the brand email defaults for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-email-defaults"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        if fields_brand_email_default is not None:
            params["fields[brand-email-default]"] = ",".join(
                str(_x) for _x in fields_brand_email_default
            )
        if fields_brand_logo is not None:
            params["fields[brand-logo]"] = ",".join(str(_x) for _x in fields_brand_logo)
        if fields_brand_social_group is not None:
            params["fields[brand-social-group]"] = ",".join(
                str(_x) for _x in fields_brand_social_group
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandEmailDefaultResponseCollection | _D",
            _to_response(
                GetBrandEmailDefaultResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_email_defaults,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-email-defaults",
            summary="Get Brand Email Defaults",
            description="List the brand email defaults for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_logo(
        self,
        id: Annotated[str, Field(description="The ID of the brand logo.")],
        *,
        fields_brand_logo: Annotated[
            list[_BrandLogoFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["image"]] | None, Field(description="Include related image.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandLogoResponse | _D:
        """Get Brand Logo.

        Get the brand logo with the given ID.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-logos/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_logo is not None:
            params["fields[brand-logo]"] = ",".join(str(_x) for _x in fields_brand_logo)
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandLogoResponse | _D",
            _to_response(
                GetBrandLogoResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_brand_logo,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-logos/{id}",
            summary="Get Brand Logo",
            description="Get the brand logo with the given ID.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_logos(
        self,
        *,
        fields_brand_logo: Annotated[
            list[_BrandLogoFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["image"]] | None, Field(description="Include related image.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandLogoResponseCollection | _D:
        """Get Brand Logos.

        Get all brand logos for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-logos"
        params: dict[str, Any] = {}
        if fields_brand_logo is not None:
            params["fields[brand-logo]"] = ",".join(str(_x) for _x in fields_brand_logo)
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandLogoResponseCollection | _D",
            _to_response(
                GetBrandLogoResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_logos,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-logos",
            summary="Get Brand Logos",
            description="Get all brand logos for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_social_group(
        self,
        id: Annotated[str, Field(description="The ID of the brand social group.")],
        *,
        fields_brand_social_group: Annotated[
            list[_BrandSocialGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandSocialGroupResponse | _D:
        """Get Brand Social Group.

        Get the brand social group with the given ID.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-social-groups/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_social_group is not None:
            params["fields[brand-social-group]"] = ",".join(
                str(_x) for _x in fields_brand_social_group
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandSocialGroupResponse | _D",
            _to_response(
                GetBrandSocialGroupResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_social_group,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-social-groups/{id}",
            summary="Get Brand Social Group",
            description="Get the brand social group with the given ID.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_social_groups(
        self,
        *,
        fields_brand_social_group: Annotated[
            list[_BrandSocialGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandSocialGroupResponseCollection | _D:
        """Get Brand Social Groups.

        Get all brand social groups for the authenticated account.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/brand-social-groups"
        params: dict[str, Any] = {}
        if fields_brand_social_group is not None:
            params["fields[brand-social-group]"] = ",".join(
                str(_x) for _x in fields_brand_social_group
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandSocialGroupResponseCollection | _D",
            _to_response(
                GetBrandSocialGroupResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_social_groups,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-social-groups",
            summary="Get Brand Social Groups",
            description="Get all brand social groups for the authenticated account.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_brand_voice(
        self,
        id: Annotated[
            str,
            Field(description="The company ID. Must match the authenticated account."),
        ],
        *,
        fields_brand_voice: Annotated[
            list[_BrandVoiceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBrandVoiceResponse | _D:
        """Get Brand Voice.

        Get the brand voice for the authenticated company.

        Scopes: `brands:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/brand-voice/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_voice is not None:
            params["fields[brand-voice]"] = ",".join(
                str(_x) for _x in fields_brand_voice
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBrandVoiceResponse | _D",
            _to_response(
                GetBrandVoiceResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_brand_voice,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/brand-voice/{id}",
            summary="Get Brand Voice",
            description="Get the brand voice for the authenticated company.",
            scopes=("brands:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_button(
        self,
        id: Annotated[str, Field(description="The ID of the brand button.")],
        body: BrandButtonPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandButtonAttributes
        | BrandButtonPartialUpdateQueryAttributes
        | None = None,
        fields_brand_button: Annotated[
            list[_BrandButtonFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandButtonResponse | _D | None:
        """Update Brand Button.

        Update the brand button with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/brand-buttons/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_button is not None:
            params["fields[brand-button]"] = ",".join(
                str(_x) for _x in fields_brand_button
            )
        payload = _build_body(
            BrandButtonPartialUpdateQuery,
            body,
            resource_type="brand-button",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchBrandButtonResponse | _D | None",
            _to_response(
                PatchBrandButtonResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_button,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-buttons/{id}",
            summary="Update Brand Button",
            description="Update the brand button with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_color(
        self,
        id: Annotated[str, Field(description="The ID of the brand color group.")],
        body: BrandColorPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandColorAttributes
        | BrandColorPartialUpdateQueryAttributes
        | None = None,
        fields_brand_color: Annotated[
            list[_BrandColorFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandColorResponse | _D | None:
        """Update Brand Color.

        Update the brand color group with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/brand-colors/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_color is not None:
            params["fields[brand-color]"] = ",".join(
                str(_x) for _x in fields_brand_color
            )
        payload = _build_body(
            BrandColorPartialUpdateQuery,
            body,
            resource_type="brand-color",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchBrandColorResponse | _D | None",
            _to_response(
                PatchBrandColorResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_color,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-colors/{id}",
            summary="Update Brand Color",
            description="Update the brand color group with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_email_default(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the brand email defaults (must equal the account ID)."
            ),
        ],
        body: BrandEmailDefaultPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandEmailDefaultAttributes
        | BrandEmailDefaultPartialUpdateQueryAttributes
        | None = None,
        relationships: UpdateBrandEmailDefaultRelationships | None = None,
        fields_brand_email_default: Annotated[
            list[_BrandEmailDefaultFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandEmailDefaultResponse | _D | None:
        """Update Brand Email Default.

        Partial update of the brand email defaults for the authenticated account.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/brand-email-defaults/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_email_default is not None:
            params["fields[brand-email-default]"] = ",".join(
                str(_x) for _x in fields_brand_email_default
            )
        payload = _build_body(
            BrandEmailDefaultPartialUpdateQuery,
            body,
            resource_type="brand-email-default",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "brand-button": ("brand-button", "brand-button", False),
                "brand-logo": ("brand-logo", "brand-logo", False),
                "brand-social-group": (
                    "brand-social-group",
                    "brand-social-group",
                    False,
                ),
            },
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchBrandEmailDefaultResponse | _D | None",
            _to_response(
                PatchBrandEmailDefaultResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_email_default,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-email-defaults/{id}",
            summary="Update Brand Email Default",
            description="Partial update of the brand email defaults for the authenticated account.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_logo(
        self,
        id: Annotated[str, Field(description="The ID of the brand logo.")],
        body: BrandLogoPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandLogoAttributes
        | BrandLogoPartialUpdateQueryAttributes
        | None = None,
        relationships: UpdateBrandLogoRelationships | None = None,
        fields_brand_logo: Annotated[
            list[_BrandLogoFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandLogoResponse | _D | None:
        """Update Brand Logo.

        Update the brand logo with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/brand-logos/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_logo is not None:
            params["fields[brand-logo]"] = ",".join(str(_x) for _x in fields_brand_logo)
        payload = _build_body(
            BrandLogoPartialUpdateQuery,
            body,
            resource_type="brand-logo",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"image": ("image", "image", False)},
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchBrandLogoResponse | _D | None",
            _to_response(
                PatchBrandLogoResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_logo,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-logos/{id}",
            summary="Update Brand Logo",
            description="Update the brand logo with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_social_group(
        self,
        id: Annotated[str, Field(description="The ID of the brand social group.")],
        body: BrandSocialGroupPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandSocialGroupAttributes
        | BrandSocialGroupPartialUpdateQueryAttributes
        | None = None,
        fields_brand_social_group: Annotated[
            list[_BrandSocialGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandSocialGroupResponse | _D | None:
        """Update Brand Social Group.

        Update the brand social group with the given ID.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/brand-social-groups/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_social_group is not None:
            params["fields[brand-social-group]"] = ",".join(
                str(_x) for _x in fields_brand_social_group
            )
        payload = _build_body(
            BrandSocialGroupPartialUpdateQuery,
            body,
            resource_type="brand-social-group",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchBrandSocialGroupResponse | _D | None",
            _to_response(
                PatchBrandSocialGroupResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_social_group,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-social-groups/{id}",
            summary="Update Brand Social Group",
            description="Update the brand social group with the given ID.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_brand_voice(
        self,
        id: Annotated[
            str,
            Field(description="The company ID. Must match the authenticated account."),
        ],
        body: BrandVoicePartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateBrandVoiceAttributes
        | BrandVoicePartialUpdateQueryAttributes
        | None = None,
        fields_brand_voice: Annotated[
            list[_BrandVoiceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchBrandVoiceResponse | _D | None:
        """Update Brand Voice.

        Update the brand voice for the authenticated company.

        Scopes: `brands:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/brand-voice/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_brand_voice is not None:
            params["fields[brand-voice]"] = ",".join(
                str(_x) for _x in fields_brand_voice
            )
        payload = _build_body(
            BrandVoicePartialUpdateQuery,
            body,
            resource_type="brand-voice",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchBrandVoiceResponse | _D | None",
            _to_response(
                PatchBrandVoiceResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_brand_voice,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/brand-voice/{id}",
            summary="Update Brand Voice",
            description="Update the brand voice for the authenticated company.",
            scopes=("brands:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
