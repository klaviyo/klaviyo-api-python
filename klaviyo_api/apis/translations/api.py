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
    GetFlowMessageResponse,
    GetTemplateResponse,
    GetTranslationCampaignVariationRelationshipResponse,
    GetTranslationFlowMessageRelationshipResponse,
    GetTranslationListResponseCollection,
    GetTranslationRetrieveResponse,
    GetTranslationTemplateRelationshipResponse,
    GetTranslationTemplateUniversalContentRelationshipResponse,
    GetUniversalContentResponse,
    GetVariationResponse,
    PatchTranslationRetrieveResponse,
    PostTranslationRetrieveResponse,
    TranslationCreateQuery,
    TranslationCreateQueryAttributes,
    TranslationListResponseResource,
    TranslationPartialUpdateQuery,
    TranslationPartialUpdateQueryAttributes,
)

from .params import (
    CreateTranslationAttributes,
    CreateTranslationRelationships,
    UpdateTranslationAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_CampaignVariationFields = Literal[
    "created",
    "definition",
    "definition.details",
    "definition.details.action_buttons",
    "definition.details.add_info_link",
    "definition.details.add_opt_out_language",
    "definition.details.add_org_prefix",
    "definition.details.android_deep_link",
    "definition.details.badge",
    "definition.details.badge_config",
    "definition.details.badge_value",
    "definition.details.bcc_email",
    "definition.details.body",
    "definition.details.carousel_cards",
    "definition.details.cc_email",
    "definition.details.channel",
    "definition.details.content_available",
    "definition.details.cost",
    "definition.details.dynamic_media_template",
    "definition.details.fallback_body",
    "definition.details.fallback_title",
    "definition.details.from_email",
    "definition.details.from_label",
    "definition.details.inbox_ttl_seconds",
    "definition.details.include_contact_card",
    "definition.details.ios_deep_link",
    "definition.details.kv_pairs",
    "definition.details.message_hierarchy",
    "definition.details.mms_dynamic_image_template",
    "definition.details.mms_static_image_asset_id",
    "definition.details.mms_static_media_asset_id",
    "definition.details.mutable_content",
    "definition.details.open_action",
    "definition.details.preview_text",
    "definition.details.push_platform_target",
    "definition.details.push_type",
    "definition.details.reply_to_email",
    "definition.details.send_to_inbox",
    "definition.details.send_to_primary",
    "definition.details.shorten_links",
    "definition.details.sound",
    "definition.details.sound_file_name",
    "definition.details.static_asset_id",
    "definition.details.static_media_asset_id",
    "definition.details.subject",
    "definition.details.template_id",
    "definition.details.text_message_type",
    "definition.details.title",
    "definition.details.use_personalized_content",
    "definition.details.video_asset_id",
    "definition.details.web_url",
    "definition.name",
    "id",
    "updated",
]
_FlowMessageFields = Literal[
    "channel",
    "content",
    "content.action_buttons",
    "content.android_link",
    "content.badge",
    "content.bcc_email",
    "content.body",
    "content.cc_email",
    "content.dynamic_image",
    "content.from_email",
    "content.from_label",
    "content.ios_link",
    "content.media_url",
    "content.on_open",
    "content.preview_text",
    "content.push_platform_target",
    "content.reply_to_email",
    "content.send_to_primary",
    "content.sound",
    "content.subject",
    "content.title",
    "content.web_url",
    "created",
    "id",
    "name",
    "updated",
]
_TemplateFields = Literal[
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
    "definition.data.display_options.show_on",
    "definition.data.display_options.visible_check",
    "definition.data.styles",
    "definition.data.styles.background_color",
    "definition.data.styles.block_background_color",
    "definition.data.styles.block_border_color",
    "definition.data.styles.block_border_style",
    "definition.data.styles.block_border_width",
    "definition.data.styles.block_padding_bottom",
    "definition.data.styles.block_padding_left",
    "definition.data.styles.block_padding_right",
    "definition.data.styles.block_padding_top",
    "definition.data.styles.color",
    "definition.data.styles.extra_css_class",
    "definition.data.styles.font_family",
    "definition.data.styles.font_size",
    "definition.data.styles.font_style",
    "definition.data.styles.font_weight",
    "definition.data.styles.inner_padding_bottom",
    "definition.data.styles.inner_padding_left",
    "definition.data.styles.inner_padding_right",
    "definition.data.styles.inner_padding_top",
    "definition.data.styles.letter_spacing",
    "definition.data.styles.line_height",
    "definition.data.styles.mobile_stretch_content",
    "definition.data.styles.text_align",
    "definition.data.styles.text_decoration",
    "definition.data.styles.text_table_layout",
    "definition.type",
    "id",
    "name",
    "screenshot_status",
    "screenshot_url",
    "updated",
]
_TranslationFields = Literal[
    "channel",
    "created",
    "fallback_locale",
    "id",
    "metadata",
    "source_locale",
    "target_locales",
    "updated",
    "values",
]


class AsyncTranslations(Generic[_D]):
    """Klaviyo Translations endpoints. Accessed as `client.Translations` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_translation(
        self,
        body: TranslationCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTranslationAttributes
        | TranslationCreateQueryAttributes
        | None = None,
        relationships: CreateTranslationRelationships | None = None,
        additional_fields_translation: Annotated[
            list[Literal["values"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'values'"
            ),
        ] = None,
        fields_translation: Annotated[
            list[_TranslationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTranslationRetrieveResponse | _D | None:
        """Create Translation.

        Create a translation.

        Scopes: `translations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/translations"
        params: dict[str, Any] = {}
        if additional_fields_translation is not None:
            params["additional-fields[translation]"] = ",".join(
                str(_x) for _x in additional_fields_translation
            )
        if fields_translation is not None:
            params["fields[translation]"] = ",".join(
                str(_x) for _x in fields_translation
            )
        payload = _build_body(
            TranslationCreateQuery,
            body,
            resource_type="translation",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign-variation": (
                    "campaign-variation",
                    "campaign-variation",
                    False,
                ),
                "flow-message": ("flow-message", "flow-message", False),
                "template": ("template", "template", False),
                "template-universal-content": (
                    "template-universal-content",
                    "template-universal-content",
                    False,
                ),
                "consent-page": ("consent-page", "consent-page", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTranslationRetrieveResponse | _D | None",
            _to_response(
                PostTranslationRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_translation,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/translations",
            summary="Create Translation",
            description="Create a translation.",
            scopes=("translations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Translation.

        Delete the translation with the given ID.

        Scopes: `translations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_translation,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/translations/{id}",
            summary="Delete Translation",
            description="Delete the translation with the given ID.",
            scopes=("translations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_variation_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetVariationResponse | _D | None:
        """Get Campaign Variation for Translation.

        Get the campaign variation for the given translation ID.

        Scopes: `campaigns:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/campaign-variation"
        params: dict[str, Any] = {}
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetVariationResponse | _D | None",
            _to_response(
                GetVariationResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_campaign_variation_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/campaign-variation",
            summary="Get Campaign Variation for Translation",
            description="Get the campaign variation for the given translation ID.",
            scopes=("campaigns:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_campaign_variation = _deprecated_alias(
        "get_translation_campaign_variation", "get_campaign_variation_for_translation"
    )

    async def get_campaign_variation_id_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationCampaignVariationRelationshipResponse | _D | None:
        """Get Campaign Variation ID for Translation.

        Get the campaign variation for the given translation ID.

        Scopes: `campaigns:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/relationships/campaign-variation"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTranslationCampaignVariationRelationshipResponse | _D | None",
            _to_response(
                GetTranslationCampaignVariationRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_campaign_variation_id_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/relationships/campaign-variation",
            summary="Get Campaign Variation ID for Translation",
            description="Get the campaign variation for the given translation ID.",
            scopes=("campaigns:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_relationships_campaign_variation = _deprecated_alias(
        "get_translation_relationships_campaign_variation",
        "get_campaign_variation_id_for_translation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flow_message_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowMessageResponse | _D | None:
        """Get Flow Message for Translation.

        Get the flow message for the given translation ID.

        Scopes: `flows:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/flow-message"
        params: dict[str, Any] = {}
        if fields_flow_message is not None:
            params["fields[flow-message]"] = ",".join(
                str(_x) for _x in fields_flow_message
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowMessageResponse | _D | None",
            _to_response(
                GetFlowMessageResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_flow_message_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/flow-message",
            summary="Get Flow Message for Translation",
            description="Get the flow message for the given translation ID.",
            scopes=("flows:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_flow_message = _deprecated_alias(
        "get_translation_flow_message", "get_flow_message_for_translation"
    )

    async def get_flow_message_id_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationFlowMessageRelationshipResponse | _D | None:
        """Get Flow Message ID for Translation.

        Get the flow message for the given translation ID.

        Scopes: `flows:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/relationships/flow-message"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTranslationFlowMessageRelationshipResponse | _D | None",
            _to_response(
                GetTranslationFlowMessageRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_flow_message_id_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/relationships/flow-message",
            summary="Get Flow Message ID for Translation",
            description="Get the flow message for the given translation ID.",
            scopes=("flows:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_relationships_flow_message = _deprecated_alias(
        "get_translation_relationships_flow_message",
        "get_flow_message_id_for_translation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_template_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTemplateResponse | _D | None:
        """Get Template for Translation.

        Get the template for the given translation ID.

        Scopes: `templates:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/template"
        params: dict[str, Any] = {}
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTemplateResponse | _D | None",
            _to_response(
                GetTemplateResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_template_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/template",
            summary="Get Template for Translation",
            description="Get the template for the given translation ID.",
            scopes=("templates:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_template = _deprecated_alias(
        "get_translation_template", "get_template_for_translation"
    )

    async def get_template_id_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationTemplateRelationshipResponse | _D | None:
        """Get Template ID for Translation.

        Get the template for the given translation ID.

        Scopes: `templates:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/relationships/template"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTranslationTemplateRelationshipResponse | _D | None",
            _to_response(
                GetTranslationTemplateRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_template_id_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/relationships/template",
            summary="Get Template ID for Translation",
            description="Get the template for the given translation ID.",
            scopes=("templates:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_relationships_template = _deprecated_alias(
        "get_translation_relationships_template", "get_template_id_for_translation"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_template_universal_content_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetUniversalContentResponse | _D | None:
        """Get Template Universal Content for Translation.

        Get the template universal content for the given translation ID.

        Scopes: `templates:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/template-universal-content"
        params: dict[str, Any] = {}
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetUniversalContentResponse | _D | None",
            _to_response(
                GetUniversalContentResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_template_universal_content_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/template-universal-content",
            summary="Get Template Universal Content for Translation",
            description="Get the template universal content for the given translation ID.",
            scopes=("templates:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_template_universal_content = _deprecated_alias(
        "get_translation_template_universal_content",
        "get_template_universal_content_for_translation",
    )

    async def get_template_universal_content_id_for_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationTemplateUniversalContentRelationshipResponse | _D | None:
        """Get Template Universal Content ID for Translation.

        Get the template universal content for the given translation ID.

        Scopes: `templates:read`, `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}/relationships/template-universal-content"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTranslationTemplateUniversalContentRelationshipResponse | _D | None",
            _to_response(
                GetTranslationTemplateUniversalContentRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_template_universal_content_id_for_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}/relationships/template-universal-content",
            summary="Get Template Universal Content ID for Translation",
            description="Get the template universal content for the given translation ID.",
            scopes=("templates:read", "translations:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_translation_relationships_template_universal_content = _deprecated_alias(
        "get_translation_relationships_template_universal_content",
        "get_template_universal_content_id_for_translation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        *,
        additional_fields_translation: Annotated[
            list[Literal["values"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'values'"
            ),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_translation: Annotated[
            list[_TranslationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[
                Literal[
                    "campaign-variation",
                    "flow-message",
                    "template",
                    "template-universal-content",
                ]
            ]
            | None,
            Field(
                description="Include related campaign-variation, flow-message, template, or template-universal-content."
            ),
        ] = None,
        page_type: Annotated[
            Literal[
                "double-opt-in-confirmation-page",
                "double-opt-in-email",
                "preference-page",
                "preference-success-page",
                "subscribe-page",
                "subscribe-success-page",
                "unsubscribe-page",
                "unsubscribe-success-page",
            ]
            | None,
            Field(
                description="Scope returned consent-page values to a single page type. Only applies to consent-page translations."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationRetrieveResponse | _D:
        """Get Translation.

        Get the translation with the given ID.

        Scopes: `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/translations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_translation is not None:
            params["additional-fields[translation]"] = ",".join(
                str(_x) for _x in additional_fields_translation
            )
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        if fields_flow_message is not None:
            params["fields[flow-message]"] = ",".join(
                str(_x) for _x in fields_flow_message
            )
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        if fields_translation is not None:
            params["fields[translation]"] = ",".join(
                str(_x) for _x in fields_translation
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_type is not None:
            params["page_type"] = page_type
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTranslationRetrieveResponse | _D",
            _to_response(
                GetTranslationRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_translation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations/{id}",
            summary="Get Translation",
            description="Get the translation with the given ID.",
            scopes=("translations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_translations(
        self,
        *,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_translation: Annotated[
            list[
                Literal[
                    "channel",
                    "created",
                    "fallback_locale",
                    "id",
                    "metadata",
                    "source_locale",
                    "target_locales",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `resource_type`: `equals` (string) `channel`: `equals` (allowed values: `'email'`, `'sms'`, `'mobile_push'`, `'whatsapp'`, `'web'`, `'smartling'`) `related_resource_id`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[
                Literal[
                    "campaign-variation",
                    "flow-message",
                    "template",
                    "template-universal-content",
                ]
            ]
            | None,
            Field(
                description="Include related campaign-variation, flow-message, template, or template-universal-content."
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
            Literal["id", "-id"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationListResponseCollection | _D:
        """Get Translations.

        Get all translations in an account.

        Scopes: `translations:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/translations"
        params: dict[str, Any] = {}
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        if fields_flow_message is not None:
            params["fields[flow-message]"] = ",".join(
                str(_x) for _x in fields_flow_message
            )
        if fields_template_universal_content is not None:
            params["fields[template-universal-content]"] = ",".join(
                str(_x) for _x in fields_template_universal_content
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        if fields_translation is not None:
            params["fields[translation]"] = ",".join(
                str(_x) for _x in fields_translation
            )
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
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTranslationListResponseCollection | _D",
            _to_response(
                GetTranslationListResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_translations(
        self,
        *,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_translation: Annotated[
            list[
                Literal[
                    "channel",
                    "created",
                    "fallback_locale",
                    "id",
                    "metadata",
                    "source_locale",
                    "target_locales",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `resource_type`: `equals` (string) `channel`: `equals` (allowed values: `'email'`, `'sms'`, `'mobile_push'`, `'whatsapp'`, `'web'`, `'smartling'`) `related_resource_id`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[
                Literal[
                    "campaign-variation",
                    "flow-message",
                    "template",
                    "template-universal-content",
                ]
            ]
            | None,
            Field(
                description="Include related campaign-variation, flow-message, template, or template-universal-content."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTranslationListResponseCollection | _D]:
        """Iterate every page of `/api/translations`, calling `get_translations`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_translations(
                fields_campaign_variation=fields_campaign_variation,
                fields_flow_message=fields_flow_message,
                fields_template_universal_content=fields_template_universal_content,
                fields_template=fields_template,
                fields_translation=fields_translation,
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

    async def iter_translations_items(
        self,
        *,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template_universal_content: Annotated[
            list[_TemplateUniversalContentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_translation: Annotated[
            list[
                Literal[
                    "channel",
                    "created",
                    "fallback_locale",
                    "id",
                    "metadata",
                    "source_locale",
                    "target_locales",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `resource_type`: `equals` (string) `channel`: `equals` (allowed values: `'email'`, `'sms'`, `'mobile_push'`, `'whatsapp'`, `'web'`, `'smartling'`) `related_resource_id`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[
                Literal[
                    "campaign-variation",
                    "flow-message",
                    "template",
                    "template-universal-content",
                ]
            ]
            | None,
            Field(
                description="Include related campaign-variation, flow-message, template, or template-universal-content."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[TranslationListResponseResource | _D]:
        """Iterate every resource of `/api/translations`, across pages: the
        items of each page `iter_translations` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_translations`).
        """
        async for page in self.iter_translations(
            fields_campaign_variation=fields_campaign_variation,
            fields_flow_message=fields_flow_message,
            fields_template_universal_content=fields_template_universal_content,
            fields_template=fields_template,
            fields_translation=fields_translation,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_translations,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/translations",
            summary="Get Translations",
            description="Get all translations in an account.",
            scopes=("translations:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "resource_type": {"operators": ["equals"]},
                "channel": {
                    "operators": ["equals"],
                    "enum": [
                        "email",
                        "sms",
                        "mobile_push",
                        "whatsapp",
                        "web",
                        "smartling",
                    ],
                },
                "related_resource_id": {"operators": ["equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_translation(
        self,
        id: Annotated[str, Field(description="The ID of the translation")],
        body: TranslationPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateTranslationAttributes
        | TranslationPartialUpdateQueryAttributes
        | None = None,
        additional_fields_translation: Annotated[
            list[Literal["values"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'values'"
            ),
        ] = None,
        fields_translation: Annotated[
            list[_TranslationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchTranslationRetrieveResponse | _D | None:
        """Update Translation.

        Update the translation with the given ID.

        Scopes: `translations:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/translations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_translation is not None:
            params["additional-fields[translation]"] = ",".join(
                str(_x) for _x in additional_fields_translation
            )
        if fields_translation is not None:
            params["fields[translation]"] = ",".join(
                str(_x) for _x in fields_translation
            )
        payload = _build_body(
            TranslationPartialUpdateQuery,
            body,
            resource_type="translation",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchTranslationRetrieveResponse | _D | None",
            _to_response(
                PatchTranslationRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_translation,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/translations/{id}",
            summary="Update Translation",
            description="Update the translation with the given ID.",
            scopes=("translations:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
