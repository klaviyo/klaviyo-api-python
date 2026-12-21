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
    GetTemplateConversionJobResponse,
    GetTemplateConversionJobResponseCollection,
    GetTemplateDndResponse,
    GetTemplateDndResponseCollection,
    GetTemplateDndResponseCollectionItem,
    GetUniversalContentResponseV1,
    GetUniversalContentResponseV1Collection,
    PatchTemplateDndResponse,
    PatchUniversalContentResponseV1,
    PostTemplateConversionJobResponse,
    PostTemplateDndResponse,
    PostTemplatePreviewSendJobResponse,
    PostTemplateResponse,
    PostUniversalContentResponseV1,
    TemplateCloneQuery,
    TemplateCloneQueryAttributes,
    TemplateConversionJobCreateQuery,
    TemplateCreateHtmlOrDndQuery,
    TemplateCreateHtmlOrDndQueryAttributes,
    TemplatePreviewSendJobCreateQuery,
    TemplatePreviewSendJobCreateQueryAttributes,
    TemplateRenderQuery,
    TemplateRenderQueryAttributes,
    TemplateUpdateHtmlOrDndQuery,
    TemplateUpdateHtmlOrDndQueryAttributes,
    UniversalContentCloneQuery,
    UniversalContentCloneQueryAttributes,
    UniversalContentCreateQueryV1,
    UniversalContentCreateQueryV1ResourceAttributes,
    UniversalContentPartialUpdateQueryV1,
    UniversalContentPartialUpdateQueryV1ResourceAttributes,
    UniversalContentResponseV1ObjectResource,
)

from .params import (
    CloneTemplateAttributes,
    CloneUniversalContentAttributes,
    CreateTemplateAttributes,
    CreateTemplateConversionJobRelationships,
    CreateTemplatePreviewSendJobAttributes,
    CreateTemplatePreviewSendJobRelationships,
    CreateUniversalContentAttributes,
    RenderTemplateAttributes,
    UpdateTemplateAttributes,
    UpdateUniversalContentAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_TemplateConversionJobFields = Literal[
    "completed_at", "created_at", "error", "id", "status"
]
_TemplateFields = Literal[
    "amp",
    "created",
    "definition",
    "definition.body",
    "definition.body.id",
    "definition.body.properties",
    "definition.body.properties.css_class",
    "definition.body.properties.id",
    "definition.body.sections",
    "definition.body.styles",
    "definition.body.styles.background_color",
    "definition.body.styles.width",
    "definition.id",
    "definition.styles",
    "definition.template_id",
    "editor_type",
    "html",
    "id",
    "name",
    "screenshot_url",
    "text",
    "updated",
]
_TemplateUniversalContentFields = Literal[
    "created",
    "definition",
    "definition.content_type",
    "definition.data",
    "definition.data.content",
    "definition.data.display_options",
    "definition.data.display_options.content_repeat",
    "definition.data.display_options.content_repeat.item_alias",
    "definition.data.display_options.content_repeat.repeat_for",
    "definition.data.display_options.layout_config",
    "definition.data.display_options.layout_type",
    "definition.data.display_options.show_on",
    "definition.data.display_options.variation",
    "definition.data.display_options.variation.group_key",
    "definition.data.display_options.variation.name",
    "definition.data.display_options.visibility",
    "definition.data.display_options.visibility.check",
    "definition.data.display_options.visibility.definition",
    "definition.data.display_options.visibility.is_code_only",
    "definition.data.properties",
    "definition.data.properties.alt_text",
    "definition.data.properties.asset_id",
    "definition.data.properties.author",
    "definition.data.properties.author_placeholder",
    "definition.data.properties.button_text",
    "definition.data.properties.coupon",
    "definition.data.properties.coupon_id",
    "definition.data.properties.cropping_properties",
    "definition.data.properties.cropping_properties.aspect_ratio",
    "definition.data.properties.cropping_properties.asset_id",
    "definition.data.properties.cropping_properties.height",
    "definition.data.properties.cropping_properties.src",
    "definition.data.properties.cropping_properties.width",
    "definition.data.properties.cropping_properties.x",
    "definition.data.properties.cropping_properties.y",
    "definition.data.properties.dynamic",
    "definition.data.properties.fallback_content_type",
    "definition.data.properties.fallback_options",
    "definition.data.properties.fallback_review_id",
    "definition.data.properties.feed",
    "definition.data.properties.feed_offset",
    "definition.data.properties.header_enabled",
    "definition.data.properties.href",
    "definition.data.properties.is_ai_generated",
    "definition.data.properties.is_nbp",
    "definition.data.properties.is_prebuilt_content",
    "definition.data.properties.item_subtype_id",
    "definition.data.properties.language",
    "definition.data.properties.localize_for_recipient",
    "definition.data.properties.num_columns",
    "definition.data.properties.overlay_toggle",
    "definition.data.properties.product_event_variable",
    "definition.data.properties.product_id",
    "definition.data.properties.product_name",
    "definition.data.properties.product_name_placeholder",
    "definition.data.properties.product_selection_mode",
    "definition.data.properties.product_variant_name",
    "definition.data.properties.product_variant_name_placeholder",
    "definition.data.properties.quote",
    "definition.data.properties.quote_placeholder",
    "definition.data.properties.raw_asset_id",
    "definition.data.properties.raw_src",
    "definition.data.properties.region",
    "definition.data.properties.row_content_repeat",
    "definition.data.properties.row_content_repeat.item_alias",
    "definition.data.properties.row_content_repeat.repeat_for",
    "definition.data.properties.show_button",
    "definition.data.properties.show_description",
    "definition.data.properties.show_fallback_content",
    "definition.data.properties.show_headers",
    "definition.data.properties.show_labels",
    "definition.data.properties.show_original_price",
    "definition.data.properties.show_price",
    "definition.data.properties.show_product_name",
    "definition.data.properties.show_rating",
    "definition.data.properties.show_rating_count",
    "definition.data.properties.show_reviewer_name",
    "definition.data.properties.show_static_row",
    "definition.data.properties.show_title",
    "definition.data.properties.show_title_links",
    "definition.data.properties.show_variant_name",
    "definition.data.properties.show_verified_badge",
    "definition.data.properties.src",
    "definition.data.properties.src_asset_id",
    "definition.data.properties.stars",
    "definition.data.properties.title_placeholder",
    "definition.data.properties.verified",
    "definition.data.properties.verified_badge_language",
    "definition.data.styles",
    "definition.data.styles.align",
    "definition.data.styles.author_align",
    "definition.data.styles.author_color",
    "definition.data.styles.author_font_family",
    "definition.data.styles.author_font_size",
    "definition.data.styles.author_font_style",
    "definition.data.styles.author_font_weight",
    "definition.data.styles.author_letter_spacing",
    "definition.data.styles.author_text_decoration",
    "definition.data.styles.background_asset_id",
    "definition.data.styles.background_color",
    "definition.data.styles.background_format",
    "definition.data.styles.background_image_full_width",
    "definition.data.styles.background_position",
    "definition.data.styles.background_repeat",
    "definition.data.styles.background_url",
    "definition.data.styles.block_background_color",
    "definition.data.styles.block_border_color",
    "definition.data.styles.block_border_style",
    "definition.data.styles.block_border_width",
    "definition.data.styles.block_padding_bottom",
    "definition.data.styles.block_padding_left",
    "definition.data.styles.block_padding_right",
    "definition.data.styles.block_padding_top",
    "definition.data.styles.border_color",
    "definition.data.styles.border_radius",
    "definition.data.styles.border_style",
    "definition.data.styles.border_width",
    "definition.data.styles.button_alignment",
    "definition.data.styles.button_background_color",
    "definition.data.styles.button_border_color",
    "definition.data.styles.button_border_radius",
    "definition.data.styles.button_border_style",
    "definition.data.styles.button_border_width",
    "definition.data.styles.button_drop_shadow_color",
    "definition.data.styles.button_font_color",
    "definition.data.styles.button_font_family",
    "definition.data.styles.button_font_size",
    "definition.data.styles.button_font_style",
    "definition.data.styles.button_font_weight",
    "definition.data.styles.button_letter_spacing",
    "definition.data.styles.button_padding_bottom",
    "definition.data.styles.button_padding_left",
    "definition.data.styles.button_padding_right",
    "definition.data.styles.button_padding_top",
    "definition.data.styles.button_text_decoration",
    "definition.data.styles.cell_horizontal_border_color",
    "definition.data.styles.cell_horizontal_border_style",
    "definition.data.styles.cell_horizontal_border_width",
    "definition.data.styles.cell_padding_bottom",
    "definition.data.styles.cell_padding_left",
    "definition.data.styles.cell_padding_right",
    "definition.data.styles.cell_padding_top",
    "definition.data.styles.cell_vertical_align",
    "definition.data.styles.cell_vertical_border_color",
    "definition.data.styles.cell_vertical_border_style",
    "definition.data.styles.cell_vertical_border_width",
    "definition.data.styles.color",
    "definition.data.styles.column_align",
    "definition.data.styles.column_direction",
    "definition.data.styles.column_widths",
    "definition.data.styles.content_color",
    "definition.data.styles.content_color_type",
    "definition.data.styles.description_font_color",
    "definition.data.styles.description_font_family",
    "definition.data.styles.description_font_size",
    "definition.data.styles.description_font_style",
    "definition.data.styles.description_font_weight",
    "definition.data.styles.description_letter_spacing",
    "definition.data.styles.description_padding_bottom",
    "definition.data.styles.description_padding_top",
    "definition.data.styles.description_text_decoration",
    "definition.data.styles.desktop_layout",
    "definition.data.styles.drop_shadow_color",
    "definition.data.styles.empty_star_color",
    "definition.data.styles.extra_css_class",
    "definition.data.styles.font_family",
    "definition.data.styles.font_size",
    "definition.data.styles.font_style",
    "definition.data.styles.font_weight",
    "definition.data.styles.full_width_mobile",
    "definition.data.styles.header_background_color",
    "definition.data.styles.header_font_color",
    "definition.data.styles.header_font_family",
    "definition.data.styles.header_font_size",
    "definition.data.styles.header_font_style",
    "definition.data.styles.header_font_weight",
    "definition.data.styles.header_letter_spacing",
    "definition.data.styles.header_line_height",
    "definition.data.styles.header_padding_bottom",
    "definition.data.styles.header_padding_left",
    "definition.data.styles.header_padding_right",
    "definition.data.styles.header_padding_top",
    "definition.data.styles.header_text_decoration",
    "definition.data.styles.height",
    "definition.data.styles.icon_align",
    "definition.data.styles.icon_color",
    "definition.data.styles.icon_size",
    "definition.data.styles.icon_spacing",
    "definition.data.styles.inner_padding_bottom",
    "definition.data.styles.inner_padding_left",
    "definition.data.styles.inner_padding_right",
    "definition.data.styles.inner_padding_top",
    "definition.data.styles.item_align",
    "definition.data.styles.item_border_color",
    "definition.data.styles.item_border_style",
    "definition.data.styles.item_border_width",
    "definition.data.styles.item_max_height",
    "definition.data.styles.item_padding_bottom",
    "definition.data.styles.item_padding_left",
    "definition.data.styles.item_padding_right",
    "definition.data.styles.item_padding_top",
    "definition.data.styles.item_spacing",
    "definition.data.styles.item_spacing_type",
    "definition.data.styles.item_text_alignment",
    "definition.data.styles.label_color",
    "definition.data.styles.label_font_family",
    "definition.data.styles.label_font_size",
    "definition.data.styles.label_font_style",
    "definition.data.styles.label_font_weight",
    "definition.data.styles.label_text_decoration",
    "definition.data.styles.layout",
    "definition.data.styles.letter_spacing",
    "definition.data.styles.line_height",
    "definition.data.styles.logo_align",
    "definition.data.styles.logo_link_spacing",
    "definition.data.styles.max_width",
    "definition.data.styles.mobile_layout",
    "definition.data.styles.mobile_spacing",
    "definition.data.styles.mobile_stack_order",
    "definition.data.styles.mobile_stretch_content",
    "definition.data.styles.mobile_wrap",
    "definition.data.styles.num_columns",
    "definition.data.styles.num_rows",
    "definition.data.styles.original_price_font_color",
    "definition.data.styles.original_price_font_family",
    "definition.data.styles.original_price_font_size",
    "definition.data.styles.original_price_font_style",
    "definition.data.styles.original_price_font_weight",
    "definition.data.styles.original_price_text_decoration",
    "definition.data.styles.padding_in_between",
    "definition.data.styles.price_font_color",
    "definition.data.styles.price_font_family",
    "definition.data.styles.price_font_size",
    "definition.data.styles.price_font_style",
    "definition.data.styles.price_font_weight",
    "definition.data.styles.price_letter_spacing",
    "definition.data.styles.price_padding_bottom",
    "definition.data.styles.price_padding_top",
    "definition.data.styles.price_text_decoration",
    "definition.data.styles.product_name_align",
    "definition.data.styles.product_name_color",
    "definition.data.styles.product_name_font_family",
    "definition.data.styles.product_name_font_size",
    "definition.data.styles.product_name_font_style",
    "definition.data.styles.product_name_font_weight",
    "definition.data.styles.product_name_letter_spacing",
    "definition.data.styles.product_name_text_decoration",
    "definition.data.styles.quote_align",
    "definition.data.styles.quote_color",
    "definition.data.styles.quote_font_family",
    "definition.data.styles.quote_font_size",
    "definition.data.styles.quote_font_style",
    "definition.data.styles.quote_font_weight",
    "definition.data.styles.quote_letter_spacing",
    "definition.data.styles.quote_line_height",
    "definition.data.styles.quote_style",
    "definition.data.styles.quote_text_decoration",
    "definition.data.styles.rating_font_color",
    "definition.data.styles.rating_font_family",
    "definition.data.styles.rating_font_size",
    "definition.data.styles.rating_font_style",
    "definition.data.styles.rating_font_weight",
    "definition.data.styles.rating_letter_spacing",
    "definition.data.styles.rating_padding_bottom",
    "definition.data.styles.rating_padding_top",
    "definition.data.styles.rating_text_decoration",
    "definition.data.styles.shadow_color",
    "definition.data.styles.stack_on_mobile",
    "definition.data.styles.star_alignment",
    "definition.data.styles.star_color",
    "definition.data.styles.star_icon_spacing",
    "definition.data.styles.star_rating_shape",
    "definition.data.styles.star_size",
    "definition.data.styles.stretch",
    "definition.data.styles.table_background_color",
    "definition.data.styles.table_font_color",
    "definition.data.styles.table_font_family",
    "definition.data.styles.table_font_size",
    "definition.data.styles.table_text_align",
    "definition.data.styles.text_align",
    "definition.data.styles.text_area_bg_color",
    "definition.data.styles.text_area_border_color",
    "definition.data.styles.text_decoration",
    "definition.data.styles.text_table_layout",
    "definition.data.styles.title_font_color",
    "definition.data.styles.title_font_family",
    "definition.data.styles.title_font_size",
    "definition.data.styles.title_font_style",
    "definition.data.styles.title_font_weight",
    "definition.data.styles.title_letter_spacing",
    "definition.data.styles.title_padding_bottom",
    "definition.data.styles.title_padding_top",
    "definition.data.styles.title_text_decoration",
    "definition.data.styles.use_legacy_mobile_padding",
    "definition.data.styles.verified_badge_color",
    "definition.data.styles.verified_badge_size",
    "definition.data.styles.verified_badge_style",
    "definition.data.styles.verified_color",
    "definition.data.styles.verified_font_family",
    "definition.data.styles.verified_font_size",
    "definition.data.styles.verified_font_style",
    "definition.data.styles.verified_font_weight",
    "definition.data.styles.verified_letter_spacing",
    "definition.data.styles.verified_text_decoration",
    "definition.data.styles.vertical_align",
    "definition.data.styles.width",
    "definition.data_id",
    "definition.id",
    "definition.rows",
    "definition.subblocks",
    "definition.type",
    "definition.universal_id",
    "id",
    "name",
    "screenshot_status",
    "screenshot_url",
    "updated",
]


class AsyncTemplates(Generic[_D]):
    """Klaviyo Templates endpoints. Accessed as `client.Templates` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def clone_template(
        self,
        body: TemplateCloneQuery | dict[str, Any] | None = None,
        *,
        attributes: CloneTemplateAttributes
        | TemplateCloneQueryAttributes
        | None = None,
        id: str | None = None,
        fields_template: Annotated[
            list[
                Literal[
                    "amp",
                    "created",
                    "editor_type",
                    "html",
                    "id",
                    "name",
                    "screenshot_url",
                    "text",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTemplateResponse | _D | None:
        """Clone Template.

        Create a clone of a template with the given template ID.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `id=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/template-clone"
        params: dict[str, Any] = {}
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        payload = _build_body(
            TemplateCloneQuery,
            body,
            resource_type="template",
            attributes=attributes,
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTemplateResponse | _D | None",
            _to_response(
                PostTemplateResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        clone_template,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/template-clone",
            summary="Clone Template",
            description="Create a clone of a template with the given template ID.\n\nIf there are 1,000 or more templates in an account, cloning will fail as there is a limit of 1,000 templates that can be created via the API.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    create_template_clone = _deprecated_alias("create_template_clone", "clone_template")

    @requires_dict_responses_for_sparse_fields
    async def clone_universal_content(
        self,
        body: UniversalContentCloneQuery | dict[str, Any] | None = None,
        *,
        attributes: CloneUniversalContentAttributes
        | UniversalContentCloneQueryAttributes
        | None = None,
        id: str | None = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostUniversalContentResponseV1 | _D | None:
        """Clone Universal Content.

        Create a clone of the universal content with the given ID.

        Scopes: `templates:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `id=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/template-universal-content-clone"
        params: dict[str, Any] = {}
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        payload = _build_body(
            UniversalContentCloneQuery,
            body,
            resource_type="template-universal-content",
            attributes=attributes,
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostUniversalContentResponseV1 | _D | None",
            _to_response(
                PostUniversalContentResponseV1,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        clone_universal_content,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/template-universal-content-clone",
            summary="Clone Universal Content",
            description="Create a clone of the universal content with the given ID.",
            scopes=("templates:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_template_universal_content_clone = _deprecated_alias(
        "create_template_universal_content_clone", "clone_universal_content"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_template(
        self,
        body: TemplateCreateHtmlOrDndQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTemplateAttributes
        | TemplateCreateHtmlOrDndQueryAttributes
        | None = None,
        additional_fields_template: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTemplateDndResponse | _D | None:
        """Create Template.

        Create a new HTML or drag-and-drop template.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/templates"
        params: dict[str, Any] = {}
        if additional_fields_template is not None:
            params["additional-fields[template]"] = ",".join(
                str(_x) for _x in additional_fields_template
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        payload = _build_body(
            TemplateCreateHtmlOrDndQuery,
            body,
            resource_type="template",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTemplateDndResponse | _D | None",
            _to_response(
                PostTemplateDndResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_template,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/templates",
            summary="Create Template",
            description="Create a new HTML or drag-and-drop template.\n\nIf there are 1,000 or more templates in an account, creation will fail as there is a limit of 1,000 templates that can be created via the API.\n\nRequest specific fields using sparse fieldsets.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_template_conversion_job(
        self,
        body: TemplateConversionJobCreateQuery | dict[str, Any] | None = None,
        *,
        relationships: CreateTemplateConversionJobRelationships | None = None,
        fields_template_conversion_job: Annotated[
            list[_TemplateConversionJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTemplateConversionJobResponse | _D | None:
        """Create Template Conversion Job.

        Convert an HTML template into a new drag-and-drop template.

        Scopes: `templates:write`.
        Rate limit: Burst: 1/s · Steady: 1/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/template-conversion-jobs"
        params: dict[str, Any] = {}
        if fields_template_conversion_job is not None:
            params["fields[template-conversion-job]"] = ",".join(
                str(_x) for _x in fields_template_conversion_job
            )
        payload = _build_body(
            TemplateConversionJobCreateQuery,
            body,
            resource_type="template-conversion-job",
            relationships=relationships,
            relationship_spec={
                "source-template": ("source-template", "template", False)
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTemplateConversionJobResponse | _D | None",
            _to_response(
                PostTemplateConversionJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_template_conversion_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/template-conversion-jobs",
            summary="Create Template Conversion Job",
            description="Convert an HTML template into a new drag-and-drop template.\n\nThe job runs asynchronously. Poll the job until its status is `complete` or `failed`. When complete, `converted-template` is the new template. Rate limited to 1 request per minute.\n\nRequires an account on a paid plan; other accounts get a 403.",
            scopes=("templates:write",),
            rate_limits=("Burst: 1/s", "Steady: 1/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_template_preview_send_job(
        self,
        body: TemplatePreviewSendJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTemplatePreviewSendJobAttributes
        | TemplatePreviewSendJobCreateQueryAttributes
        | None = None,
        relationships: CreateTemplatePreviewSendJobRelationships | None = None,
        fields_template_preview_send_job: Annotated[
            list[Literal["created_at", "id", "status"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTemplatePreviewSendJobResponse | _D | None:
        """Create Template Preview Send Job.

        Send a test email of a template to one or more recipients.

        Scopes: `templates:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/template-preview-send-jobs"
        params: dict[str, Any] = {}
        if fields_template_preview_send_job is not None:
            params["fields[template-preview-send-job]"] = ",".join(
                str(_x) for _x in fields_template_preview_send_job
            )
        payload = _build_body(
            TemplatePreviewSendJobCreateQuery,
            body,
            resource_type="template-preview-send-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "template": ("template", "template", False),
                "profile": ("profile", "profile", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTemplatePreviewSendJobResponse | _D | None",
            _to_response(
                PostTemplatePreviewSendJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_template_preview_send_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/template-preview-send-jobs",
            summary="Create Template Preview Send Job",
            description="Send a test email of a template to one or more recipients.",
            scopes=("templates:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_universal_content(
        self,
        body: UniversalContentCreateQueryV1 | dict[str, Any] | None = None,
        *,
        attributes: CreateUniversalContentAttributes
        | UniversalContentCreateQueryV1ResourceAttributes
        | None = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostUniversalContentResponseV1 | _D | None:
        """Create Universal Content.

        Create universal content. Supports every block type (including Coupon, Review, Video, Header, Product, Social, Split, and Table) as well as Section content.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/template-universal-content"
        params: dict[str, Any] = {}
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        payload = _build_body(
            UniversalContentCreateQueryV1,
            body,
            resource_type="template-universal-content",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostUniversalContentResponseV1 | _D | None",
            _to_response(
                PostUniversalContentResponseV1,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_universal_content,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/template-universal-content",
            summary="Create Universal Content",
            description="Create universal content. Supports every block type (including Coupon, Review, Video, Header, Product, Social, Split, and Table) as well as Section content.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    create_template_universal_content = _deprecated_alias(
        "create_template_universal_content", "create_universal_content"
    )

    async def delete_template(
        self,
        id: Annotated[str, Field(description="The ID of template")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Template.

        Delete a template with the given template ID.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/templates/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_template,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/templates/{id}",
            summary="Delete Template",
            description="Delete a template with the given template ID.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def delete_universal_content(
        self,
        id: Annotated[
            str, Field(description="The ID of the template universal content")
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Universal Content.

        Delete the universal content with the given ID.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/template-universal-content/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_universal_content,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/template-universal-content/{id}",
            summary="Delete Universal Content",
            description="Delete the universal content with the given ID.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    delete_template_universal_content = _deprecated_alias(
        "delete_template_universal_content", "delete_universal_content"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_all_universal_content(
        self,
        *,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `definition.content_type`: `equals` (allowed values: `'block'`, `'section'`) `definition.type`: `equals` (allowed values: `'button'`, `'coupon'`, `'drop_shadow'`, `'header'`, `'horizontal_rule'`, `'html'`, `'image'`, `'product'`, `'review'`, `'social'`, `'spacer'`, `'split'`, `'table'`, `'text'`, `'unsupported'`, `'video'`)"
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
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetUniversalContentResponseV1Collection | _D:
        """Get All Universal Content.

        Get all universal content in an account.

        Scopes: `templates:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/template-universal-content"
        params: dict[str, Any] = {}
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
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
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetUniversalContentResponseV1Collection | _D",
            _to_response(
                GetUniversalContentResponseV1Collection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_all_universal_content(
        self,
        *,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `definition.content_type`: `equals` (allowed values: `'block'`, `'section'`) `definition.type`: `equals` (allowed values: `'button'`, `'coupon'`, `'drop_shadow'`, `'header'`, `'horizontal_rule'`, `'html'`, `'image'`, `'product'`, `'review'`, `'social'`, `'spacer'`, `'split'`, `'table'`, `'text'`, `'unsupported'`, `'video'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetUniversalContentResponseV1Collection | _D]:
        """Iterate every page of `/api/template-universal-content`, calling `get_all_universal_content`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_all_universal_content(
                fields_template_universal_content=fields_template_universal_content,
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

    async def iter_all_universal_content_items(
        self,
        *,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `definition.content_type`: `equals` (allowed values: `'block'`, `'section'`) `definition.type`: `equals` (allowed values: `'button'`, `'coupon'`, `'drop_shadow'`, `'header'`, `'horizontal_rule'`, `'html'`, `'image'`, `'product'`, `'review'`, `'social'`, `'spacer'`, `'split'`, `'table'`, `'text'`, `'unsupported'`, `'video'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[UniversalContentResponseV1ObjectResource | _D]:
        """Iterate every resource of `/api/template-universal-content`, across pages: the
        items of each page `iter_all_universal_content` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_all_universal_content`).
        """
        async for page in self.iter_all_universal_content(
            fields_template_universal_content=fields_template_universal_content,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_all_universal_content,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/template-universal-content",
            summary="Get All Universal Content",
            description="Get all universal content in an account.",
            scopes=("templates:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "name": {"operators": ["any", "equals"]},
                "created": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "definition.content_type": {
                    "operators": ["equals"],
                    "enum": ["block", "section"],
                },
                "definition.type": {
                    "operators": ["equals"],
                    "enum": [
                        "button",
                        "coupon",
                        "drop_shadow",
                        "header",
                        "horizontal_rule",
                        "html",
                        "image",
                        "product",
                        "review",
                        "social",
                        "spacer",
                        "split",
                        "table",
                        "text",
                        "unsupported",
                        "video",
                    ],
                },
            },
        ),
    )

    get_template_universal_content = _deprecated_alias(
        "get_template_universal_content", "get_all_universal_content"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_template(
        self,
        id: Annotated[str, Field(description="The ID of template")],
        *,
        additional_fields_template: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTemplateDndResponse | _D:
        """Get Template.

        Get a template with the given template ID.

        Scopes: `templates:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/templates/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_template is not None:
            params["additional-fields[template]"] = ",".join(
                str(_x) for _x in additional_fields_template
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTemplateDndResponse | _D",
            _to_response(
                GetTemplateDndResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_template,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/templates/{id}",
            summary="Get Template",
            description="Get a template with the given template ID.",
            scopes=("templates:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_template_conversion_job(
        self,
        id: Annotated[str, Field(description="ID of the conversion job.")],
        *,
        fields_template_conversion_job: Annotated[
            list[_TemplateConversionJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTemplateConversionJobResponse | _D:
        """Get Template Conversion Job.

        Get a template conversion job with the given job ID.

        Scopes: `templates:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/template-conversion-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_template_conversion_job is not None:
            params["fields[template-conversion-job]"] = ",".join(
                str(_x) for _x in fields_template_conversion_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTemplateConversionJobResponse | _D",
            _to_response(
                GetTemplateConversionJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_template_conversion_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/template-conversion-jobs/{id}",
            summary="Get Template Conversion Job",
            description="Get a template conversion job with the given job ID.",
            scopes=("templates:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_template_conversion_jobs(
        self,
        *,
        fields_template_conversion_job: Annotated[
            list[_TemplateConversionJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTemplateConversionJobResponseCollection | _D:
        """Get Template Conversion Jobs.

        Get the template conversion jobs created in the last 7 days, newest first.

        Scopes: `templates:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/template-conversion-jobs"
        params: dict[str, Any] = {}
        if fields_template_conversion_job is not None:
            params["fields[template-conversion-job]"] = ",".join(
                str(_x) for _x in fields_template_conversion_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTemplateConversionJobResponseCollection | _D",
            _to_response(
                GetTemplateConversionJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_template_conversion_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/template-conversion-jobs",
            summary="Get Template Conversion Jobs",
            description="Get the template conversion jobs created in the last 7 days, newest first.",
            scopes=("templates:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_templates(
        self,
        *,
        additional_fields_template: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTemplateDndResponseCollection | _D:
        """Get Templates.

        Get all templates in an account.

        Scopes: `templates:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/templates"
        params: dict[str, Any] = {}
        if additional_fields_template is not None:
            params["additional-fields[template]"] = ",".join(
                str(_x) for _x in additional_fields_template
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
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
            "GetTemplateDndResponseCollection | _D",
            _to_response(
                GetTemplateDndResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_templates(
        self,
        *,
        additional_fields_template: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTemplateDndResponseCollection | _D]:
        """Iterate every page of `/api/templates`, calling `get_templates`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_templates(
                additional_fields_template=additional_fields_template,
                fields_template=fields_template,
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

    async def iter_templates_items(
        self,
        *,
        additional_fields_template: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTemplateDndResponseCollectionItem | _D]:
        """Iterate every resource of `/api/templates`, across pages: the
        items of each page `iter_templates` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_templates`).
        """
        async for page in self.iter_templates(
            additional_fields_template=additional_fields_template,
            fields_template=fields_template,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_templates,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/templates",
            summary="Get Templates",
            description="Get all templates in an account.\n\nUse `additional-fields[template]=definition` to include the full template definition for SYSTEM_DRAGGABLE templates.",
            scopes=("templates:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "name": {"operators": ["any", "contains", "equals"]},
                "created": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_universal_content(
        self,
        id: Annotated[str, Field(description="The ID of the universal content")],
        *,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetUniversalContentResponseV1 | _D:
        """Get Universal Content.

        Get the universal content with the given ID.

        Scopes: `templates:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/template-universal-content/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetUniversalContentResponseV1 | _D",
            _to_response(
                GetUniversalContentResponseV1,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_universal_content,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/template-universal-content/{id}",
            summary="Get Universal Content",
            description="Get the universal content with the given ID.",
            scopes=("templates:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def render_template(
        self,
        body: TemplateRenderQuery | dict[str, Any] | None = None,
        *,
        attributes: RenderTemplateAttributes
        | TemplateRenderQueryAttributes
        | None = None,
        id: str | None = None,
        fields_template: Annotated[
            list[
                Literal[
                    "amp",
                    "created",
                    "editor_type",
                    "html",
                    "id",
                    "name",
                    "screenshot_url",
                    "text",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTemplateResponse | _D | None:
        """Render Template.

        Render a template with the given template ID and context attribute. Returns the AMP, HTML, and plain text versions of the email template.

        Scopes: `templates:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `id=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/template-render"
        params: dict[str, Any] = {}
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        payload = _build_body(
            TemplateRenderQuery,
            body,
            resource_type="template",
            attributes=attributes,
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTemplateResponse | _D | None",
            _to_response(
                PostTemplateResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        render_template,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/template-render",
            summary="Render Template",
            description='Render a template with the given template ID and context attribute. Returns the AMP, HTML, and plain text versions of the email template.\n\n**Request body parameters** (nested under `attributes`):\n\n* `return_fields`: Request specific fields using sparse fieldsets.\n\n* `context`: This is the context your email template will be rendered with. You must pass in a `context` object as a JSON object.\n\nEmail templates are rendered with contexts in a similar manner to Django templates. Nested template variables can be referenced via dot notation. Template variables without corresponding `context` values are treated as `FALSE` and output nothing.\n\nEx. `{ "name" : "George Washington", "state" : "VA" }`',
            scopes=("templates:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_template_render = _deprecated_alias(
        "create_template_render", "render_template"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_template(
        self,
        id: Annotated[str, Field(description="The ID of template")],
        body: TemplateUpdateHtmlOrDndQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateTemplateAttributes
        | TemplateUpdateHtmlOrDndQueryAttributes
        | None = None,
        additional_fields_template: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchTemplateDndResponse | _D | None:
        """Update Template.

        Update a template with the given template ID.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/templates/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_template is not None:
            params["additional-fields[template]"] = ",".join(
                str(_x) for _x in additional_fields_template
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        payload = _build_body(
            TemplateUpdateHtmlOrDndQuery,
            body,
            resource_type="template",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchTemplateDndResponse | _D | None",
            _to_response(
                PatchTemplateDndResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_template,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/templates/{id}",
            summary="Update Template",
            description="Update a template with the given template ID.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_universal_content(
        self,
        id: Annotated[
            str, Field(description="The ID of the template universal content")
        ],
        body: UniversalContentPartialUpdateQueryV1 | dict[str, Any] | None = None,
        *,
        attributes: UpdateUniversalContentAttributes
        | UniversalContentPartialUpdateQueryV1ResourceAttributes
        | None = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchUniversalContentResponseV1 | _D | None:
        """Update Universal Content.

        Update universal content. The `definition` field always replaces the entire content definition (no attribute-level merge); omit it for a rename-only update.

        Scopes: `templates:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/template-universal-content/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        payload = _build_body(
            UniversalContentPartialUpdateQueryV1,
            body,
            resource_type="template-universal-content",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchUniversalContentResponseV1 | _D | None",
            _to_response(
                PatchUniversalContentResponseV1,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_universal_content,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/template-universal-content/{id}",
            summary="Update Universal Content",
            description="Update universal content. The `definition` field always replaces the entire content definition (no attribute-level merge); omit it for a rename-only update.",
            scopes=("templates:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    update_template_universal_content = _deprecated_alias(
        "update_template_universal_content", "update_universal_content"
    )
