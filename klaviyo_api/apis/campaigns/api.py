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
    AudienceCloneQuery,
    AudienceCloneQueryAttributes,
    AudienceCreateQuery,
    AudienceCreateQueryAttributes,
    AudienceUpdateQuery,
    AudienceUpdateQueryAttributes,
    CampaignCloneQuery,
    CampaignCloneQueryAttributes,
    CampaignCreateQuery,
    CampaignCreateQueryAttributes,
    CampaignMessageAssignTemplateQuery,
    CampaignMessageImageUpdateQuery,
    CampaignMessageResourceIdentifier,
    CampaignMessageScheduleQuery,
    CampaignMessageScheduleQueryAttributes,
    CampaignMessageScheduleUpdateQuery,
    CampaignMessageScheduleUpdateQueryAttributes,
    CampaignPartialUpdateQuery,
    CampaignPartialUpdateQueryAttributes,
    CampaignRecipientEstimationJobCreateQuery,
    CampaignSendJobCreateQuery,
    CampaignSendJobPartialUpdateQuery,
    CampaignSendJobPartialUpdateQueryAttributes,
    GetAudienceResponse,
    GetAudienceResponseCollection,
    GetCampaignAudienceCampaignRelationshipResponse,
    GetCampaignAudienceMessagesRelationshipsResponseCollection,
    GetCampaignAudiencesRelationshipsResponseCollection,
    GetCampaignMessageAudienceRelationshipResponse,
    GetCampaignMessageCampaignRelationshipResponse,
    GetCampaignMessageImageRelationshipResponse,
    GetCampaignMessageTagsRelationshipsResponseCollection,
    GetCampaignMessageTemplateRelationshipResponse,
    GetCampaignMessageVariationsRelationshipsResponseCollection,
    GetCampaignMessagesRelationshipsResponseCollection,
    GetCampaignRecipientEstimationJobResponse,
    GetCampaignRecipientEstimationResponse,
    GetCampaignSendJobResponse,
    GetCampaignTagsRelationshipsResponseCollection,
    GetCampaignVariationImageRelationshipResponse,
    GetCampaignVariationMessageRelationshipResponse,
    GetCampaignVariationTranslationRelationshipResponse,
    GetImageResponse,
    GetMessageResponse,
    GetMessageResponseCollection,
    GetOmniCampaignResponse,
    GetOmniCampaignResponseCollection,
    GetTagResponseCollection,
    GetTemplateResponse,
    GetTranslationResponse,
    GetVariationResponse,
    GetVariationResponseCollection,
    MessageCloneQuery,
    MessageCloneQueryAttributes,
    MessageCreateQuery,
    MessageCreateQueryAttributes,
    MessagePartialUpdateQuery,
    MessagePartialUpdateQueryAttributes,
    MessageResponseResource,
    OmniCampaignResponseResource,
    PatchAudienceResponse,
    PatchMessageResponse,
    PatchOmniCampaignResponse,
    PatchVariationResponse,
    PostAudienceResponse,
    PostCampaignMessageResponse,
    PostCampaignMessageScheduleResponse,
    PostCampaignRecipientEstimationJobResponse,
    PostCampaignSendJobResponse,
    PostMessageResponse,
    PostOmniCampaignResponse,
    PostVariationResponse,
    VariationCreateQuery,
    VariationCreateQueryAttributes,
    VariationPartialUpdateQuery,
    VariationPartialUpdateQueryAttributes,
)

from .params import (
    AssignTemplateToCampaignMessageRelationships,
    CancelCampaignSendAttributes,
    CloneCampaignAttributes,
    CloneCampaignAudienceAttributes,
    CloneCampaignAudienceRelationships,
    CloneCampaignMessageAttributes,
    CloneCampaignMessageRelationships,
    CreateCampaignAttributes,
    CreateCampaignAudienceAttributes,
    CreateCampaignAudienceRelationships,
    CreateCampaignMessageAttributes,
    CreateCampaignMessageRelationships,
    CreateCampaignRelationships,
    CreateCampaignVariationAttributes,
    CreateCampaignVariationRelationships,
    ScheduleCampaignMessageAttributes,
    ScheduleCampaignMessageRelationships,
    UpdateCampaignAttributes,
    UpdateCampaignAudienceAttributes,
    UpdateCampaignMessageAttributes,
    UpdateCampaignMessageScheduleAttributes,
    UpdateCampaignVariationAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_CampaignAudienceFields = Literal[
    "created",
    "definition",
    "definition.excluded",
    "definition.included",
    "definition.name",
    "definition.priority",
    "id",
    "updated",
]
_CampaignFields = Literal[
    "created_at",
    "definition",
    "definition.archived",
    "definition.builder",
    "definition.color",
    "definition.description",
    "definition.name",
    "definition.send_settings",
    "definition.send_settings.exit_condition_conversion_metric_id",
    "definition.send_settings.exit_condition_enabled",
    "definition.send_settings.send_passed_rltz_immediately",
    "definition.send_settings.send_strategy",
    "definition.send_settings.send_timezone",
    "id",
    "updated_at",
]
_CampaignMessageFields = Literal[
    "created",
    "definition",
    "definition.ab_test",
    "definition.ab_test.winner_metric",
    "definition.ab_test.winner_percentage",
    "definition.ab_test.winner_wait_hours",
    "definition.name",
    "definition.send_options",
    "definition.send_options.is_ignoring_unsubscribes",
    "definition.send_options.recipient_percentage",
    "definition.send_options.send_strategy",
    "definition.send_options.send_time",
    "definition.send_options.send_times",
    "definition.send_options.throttle_interval",
    "definition.send_options.throttle_unit",
    "definition.send_options.throttling_type",
    "definition.status",
    "definition.tracking_options",
    "definition.tracking_options.is_add_utm",
    "definition.tracking_options.is_tracking_clicks",
    "definition.tracking_options.is_tracking_opens",
    "definition.tracking_options.tracking_params",
    "id",
    "updated",
]
_CampaignRecipientEstimationJobFields = Literal["id", "status"]
_CampaignSendJobFields = Literal["id", "status"]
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
_ImageFields = Literal[
    "format", "hidden", "id", "image_url", "name", "size", "updated_at"
]
_TagFields = Literal["id", "name"]
_TranslationFields = Literal[
    "channel",
    "created",
    "fallback_locale",
    "id",
    "metadata",
    "source_locale",
    "target_locales",
    "updated",
]


class AsyncCampaigns(Generic[_D]):
    """Klaviyo Campaigns endpoints. Accessed as `client.Campaigns` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def assign_template_to_campaign_message(
        self,
        body: CampaignMessageAssignTemplateQuery | dict[str, Any] | None = None,
        *,
        relationships: AssignTemplateToCampaignMessageRelationships | None = None,
        id: str | None = None,
        fields_campaign_message: Annotated[
            list[
                Literal[
                    "channel",
                    "content",
                    "content.bcc_email",
                    "content.body",
                    "content.cc_email",
                    "content.from_email",
                    "content.from_label",
                    "content.media_url",
                    "content.preview_text",
                    "content.reply_to_email",
                    "content.subject",
                    "created_at",
                    "id",
                    "label",
                    "render_options",
                    "render_options.add_info_link",
                    "render_options.add_opt_out_language",
                    "render_options.add_org_prefix",
                    "render_options.shorten_links",
                    "send_times",
                    "updated_at",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCampaignMessageResponse | _D | None:
        """Assign Template to Campaign Message.

        Creates a non-reusable version of the template and assigns it to the message.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `relationships=` and `id=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-message-assign-template"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        payload = _build_body(
            CampaignMessageAssignTemplateQuery,
            body,
            resource_type="campaign-message",
            relationships=relationships,
            relationship_spec={"template": ("template", "template", False)},
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCampaignMessageResponse | _D | None",
            _to_response(
                PostCampaignMessageResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        assign_template_to_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-message-assign-template",
            summary="Assign Template to Campaign Message",
            description="Creates a non-reusable version of the template and assigns it to the message.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_message_assign_template = _deprecated_alias(
        "create_campaign_message_assign_template", "assign_template_to_campaign_message"
    )

    async def cancel_campaign_send(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the currently sending campaign to cancel or revert"
            ),
        ],
        body: CampaignSendJobPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: CancelCampaignSendAttributes
        | CampaignSendJobPartialUpdateQueryAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Cancel Campaign Send.

        Permanently cancel the campaign, setting the status to CANCELED or revert the campaign, setting the status back to DRAFT

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/campaign-send-jobs/{_path_segment(id)}"
        payload = _build_body(
            CampaignSendJobPartialUpdateQuery,
            body,
            resource_type="campaign-send-job",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        cancel_campaign_send,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaign-send-jobs/{id}",
            summary="Cancel Campaign Send",
            description="Permanently cancel the campaign, setting the status to CANCELED or revert the campaign, setting the status back to DRAFT",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    update_campaign_send_job = _deprecated_alias(
        "update_campaign_send_job", "cancel_campaign_send"
    )

    @requires_dict_responses_for_sparse_fields
    async def clone_campaign(
        self,
        body: CampaignCloneQuery | dict[str, Any] | None = None,
        *,
        attributes: CloneCampaignAttributes
        | CampaignCloneQueryAttributes
        | None = None,
        id: str | None = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostOmniCampaignResponse | _D | None:
        """Clone Campaign.

        Clones an existing campaign, returning a new campaign based on the original with a new ID and name.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `id=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-clone"
        params: dict[str, Any] = {}
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        payload = _build_body(
            CampaignCloneQuery,
            body,
            resource_type="campaign",
            attributes=attributes,
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostOmniCampaignResponse | _D | None",
            _to_response(
                PostOmniCampaignResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        clone_campaign,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-clone",
            summary="Clone Campaign",
            description="Clones an existing campaign, returning a new campaign based on the original with a new ID and name.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_clone = _deprecated_alias("create_campaign_clone", "clone_campaign")

    @requires_dict_responses_for_sparse_fields
    async def clone_campaign_audience(
        self,
        body: AudienceCloneQuery | dict[str, Any] | None = None,
        *,
        attributes: CloneCampaignAudienceAttributes
        | AudienceCloneQueryAttributes
        | None = None,
        relationships: CloneCampaignAudienceRelationships | None = None,
        id: str | None = None,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostAudienceResponse | _D | None:
        """Clone Campaign Audience.

        Clone an existing campaign audience to a target campaign.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, `relationships=` and `id=`, and the
        SDK builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-audience-clone"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        payload = _build_body(
            AudienceCloneQuery,
            body,
            resource_type="campaign-audience-clone",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"campaign": ("campaign", "campaign", False)},
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostAudienceResponse | _D | None",
            _to_response(
                PostAudienceResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        clone_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-audience-clone",
            summary="Clone Campaign Audience",
            description="Clone an existing campaign audience to a target campaign.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_audience_clone = _deprecated_alias(
        "create_campaign_audience_clone", "clone_campaign_audience"
    )

    @requires_dict_responses_for_sparse_fields
    async def clone_campaign_message(
        self,
        body: MessageCloneQuery | dict[str, Any] | None = None,
        *,
        attributes: CloneCampaignMessageAttributes
        | MessageCloneQueryAttributes
        | None = None,
        relationships: CloneCampaignMessageRelationships | None = None,
        id: str | None = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostMessageResponse | _D | None:
        """Clone Campaign Message.

        Clone an existing campaign message to a target audience.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, `relationships=` and `id=`, and the
        SDK builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-message-clone"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        payload = _build_body(
            MessageCloneQuery,
            body,
            resource_type="campaign-message",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign-audience": ("campaign-audience", "campaign-audience", False)
            },
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostMessageResponse | _D | None",
            _to_response(
                PostMessageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        clone_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-message-clone",
            summary="Clone Campaign Message",
            description="Clone an existing campaign message to a target audience.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_message_clone = _deprecated_alias(
        "create_campaign_message_clone", "clone_campaign_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_campaign(
        self,
        body: CampaignCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCampaignAttributes
        | CampaignCreateQueryAttributes
        | None = None,
        relationships: CreateCampaignRelationships | None = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostOmniCampaignResponse | _D | None:
        """Create Campaign.

        Create a campaign with inline audiences, messages, and variations.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaigns"
        params: dict[str, Any] = {}
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        payload = _build_body(
            CampaignCreateQuery,
            body,
            resource_type="campaign",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign-audiences": ("campaign-audiences", "campaign-audience", True),
                "campaign-messages": ("campaign-messages", "campaign-message", True),
                "tags": ("tags", "tag", True),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostOmniCampaignResponse | _D | None",
            _to_response(
                PostOmniCampaignResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_campaign,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaigns",
            summary="Create Campaign",
            description="Create a campaign with inline audiences, messages, and variations.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_campaign_audience(
        self,
        body: AudienceCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCampaignAudienceAttributes
        | AudienceCreateQueryAttributes
        | None = None,
        relationships: CreateCampaignAudienceRelationships | None = None,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostAudienceResponse | _D | None:
        """Create Campaign Audience.

        Create a campaign audience.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-audiences"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        payload = _build_body(
            AudienceCreateQuery,
            body,
            resource_type="campaign-audience",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign": ("campaign", "campaign", False),
                "campaign-messages": ("campaign-messages", "campaign-message", True),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostAudienceResponse | _D | None",
            _to_response(
                PostAudienceResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-audiences",
            summary="Create Campaign Audience",
            description="Create a campaign audience.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_campaign_message(
        self,
        body: MessageCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCampaignMessageAttributes
        | MessageCreateQueryAttributes
        | None = None,
        relationships: CreateCampaignMessageRelationships | None = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostMessageResponse | _D | None:
        """Create Campaign Message.

        Create a campaign message.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-messages"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        payload = _build_body(
            MessageCreateQuery,
            body,
            resource_type="campaign-message",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign": ("campaign", "campaign", False),
                "campaign-audience": ("campaign-audience", "campaign-audience", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostMessageResponse | _D | None",
            _to_response(
                PostMessageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-messages",
            summary="Create Campaign Message",
            description="Create a campaign message.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_campaign_variation(
        self,
        body: VariationCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCampaignVariationAttributes
        | VariationCreateQueryAttributes
        | None = None,
        relationships: CreateCampaignVariationRelationships | None = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostVariationResponse | _D | None:
        """Create Campaign Variation.

        Create a campaign variation.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-variations"
        params: dict[str, Any] = {}
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        payload = _build_body(
            VariationCreateQuery,
            body,
            resource_type="campaign-variation",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign-message": ("campaign-message", "campaign-message", False)
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostVariationResponse | _D | None",
            _to_response(
                PostVariationResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-variations",
            summary="Create Campaign Variation",
            description="Create a campaign variation.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID to be deleted")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Campaign.

        Delete a campaign with the given campaign ID.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_campaign,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/campaigns/{id}",
            summary="Delete Campaign",
            description="Delete a campaign with the given campaign ID.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Campaign Audience.

        Delete the campaign audience with the given ID.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/campaign-audiences/{id}",
            summary="Delete Campaign Audience",
            description="Delete the campaign audience with the given ID.\n\nThis also deletes every draft message in the audience. To keep a message, clone it to another audience before you delete this one. If the audience has a message that is not a draft, the request fails with a 400 and nothing is deleted.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Campaign Message.

        Delete a campaign message.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/campaign-messages/{id}",
            summary="Delete Campaign Message",
            description="Delete a campaign message.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Campaign Variation.

        Delete the campaign variation with the given ID.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/campaign-variations/{id}",
            summary="Delete Campaign Variation",
            description="Delete the campaign variation with the given ID.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_audience_for_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetAudienceResponse | _D | None:
        """Get Audience for Campaign Message.

        Get the campaign audience for the given campaign message ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/campaign-audience"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetAudienceResponse | _D | None",
            _to_response(
                GetAudienceResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_audience_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/campaign-audience",
            summary="Get Audience for Campaign Message",
            description="Get the campaign audience for the given campaign message ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_audience = _deprecated_alias(
        "get_campaign_message_audience", "get_audience_for_campaign_message"
    )

    async def get_audience_id_for_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessageAudienceRelationshipResponse | _D | None:
        """Get Audience ID for Campaign Message.

        Get the campaign audience relationship for the given campaign message ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/campaign-audience"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignMessageAudienceRelationshipResponse | _D | None",
            _to_response(
                GetCampaignMessageAudienceRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_audience_id_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/relationships/campaign-audience",
            summary="Get Audience ID for Campaign Message",
            description="Get the campaign audience relationship for the given campaign message ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_relationships_audience = _deprecated_alias(
        "get_campaign_message_relationships_audience",
        "get_audience_id_for_campaign_message",
    )

    async def get_audience_ids_for_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignAudiencesRelationshipsResponseCollection | _D:
        """Get Audience IDs for Campaign.

        Get all campaign audience relationships for the given campaign ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}/relationships/campaign-audiences"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignAudiencesRelationshipsResponseCollection | _D",
            _to_response(
                GetCampaignAudiencesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_audience_ids_for_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}/relationships/campaign-audiences",
            summary="Get Audience IDs for Campaign",
            description="Get all campaign audience relationships for the given campaign ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_relationships_audiences = _deprecated_alias(
        "get_campaign_relationships_audiences", "get_audience_ids_for_campaign"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID to be retrieved")],
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign-audiences", "campaign-messages", "tags"]] | None,
            Field(
                description="Include related campaign-audiences, campaign-messages, or tags."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetOmniCampaignResponse | _D:
        """Get Campaign.

        Get a campaign by ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetOmniCampaignResponse | _D",
            _to_response(
                GetOmniCampaignResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}",
            summary="Get Campaign",
            description="Get a campaign by ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-messages"]] | None,
            Field(description="Include related campaign or campaign-messages."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetAudienceResponse | _D:
        """Get Campaign Audience.

        Get the campaign audience with the given ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetAudienceResponse | _D",
            _to_response(
                GetAudienceResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-audiences/{id}",
            summary="Get Campaign Audience",
            description="Get the campaign audience with the given ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_audiences_for_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetAudienceResponseCollection | _D:
        """Get Campaign Audiences for Campaign.

        Get all campaign audiences for the given campaign ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}/campaign-audiences"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetAudienceResponseCollection | _D",
            _to_response(
                GetAudienceResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_campaign_audiences_for_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}/campaign-audiences",
            summary="Get Campaign Audiences for Campaign",
            description="Get all campaign audiences for the given campaign ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_audiences_for_campaign = _deprecated_alias(
        "get_audiences_for_campaign", "get_campaign_audiences_for_campaign"
    )
    get_campaign_audiences = _deprecated_alias(
        "get_campaign_audiences", "get_campaign_audiences_for_campaign"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_for_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetOmniCampaignResponse | _D | None:
        """Get Campaign for Campaign Audience.

        Get the campaign for the given campaign audience ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}/campaign"
        params: dict[str, Any] = {}
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetOmniCampaignResponse | _D | None",
            _to_response(
                GetOmniCampaignResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_campaign_for_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-audiences/{id}/campaign",
            summary="Get Campaign for Campaign Audience",
            description="Get the campaign for the given campaign audience ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_audience_campaign = _deprecated_alias(
        "get_campaign_audience_campaign", "get_campaign_for_campaign_audience"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_for_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetOmniCampaignResponse | _D | None:
        """Get Campaign for Campaign Message.

        Return the related omnicampaign

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/campaign"
        params: dict[str, Any] = {}
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetOmniCampaignResponse | _D | None",
            _to_response(
                GetOmniCampaignResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_campaign_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/campaign",
            summary="Get Campaign for Campaign Message",
            description="Return the related omnicampaign",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_campaign = _deprecated_alias(
        "get_campaign_message_campaign", "get_campaign_for_campaign_message"
    )

    async def get_campaign_id_for_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignAudienceCampaignRelationshipResponse | _D | None:
        """Get Campaign ID for Campaign Audience.

        Get the campaign relationship for the given campaign audience ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}/relationships/campaign"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignAudienceCampaignRelationshipResponse | _D | None",
            _to_response(
                GetCampaignAudienceCampaignRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_campaign_id_for_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-audiences/{id}/relationships/campaign",
            summary="Get Campaign ID for Campaign Audience",
            description="Get the campaign relationship for the given campaign audience ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_audience_relationships_campaign = _deprecated_alias(
        "get_campaign_audience_relationships_campaign",
        "get_campaign_id_for_campaign_audience",
    )

    async def get_campaign_id_for_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessageCampaignRelationshipResponse | _D | None:
        """Get Campaign ID for Campaign Message.

        Returns the ID of the related omnicampaign

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/campaign"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignMessageCampaignRelationshipResponse | _D | None",
            _to_response(
                GetCampaignMessageCampaignRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_campaign_id_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/relationships/campaign",
            summary="Get Campaign ID for Campaign Message",
            description="Returns the ID of the related omnicampaign",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_relationships_campaign = _deprecated_alias(
        "get_campaign_message_relationships_campaign",
        "get_campaign_id_for_campaign_message",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMessageResponse | _D:
        """Get Campaign Message.

        Get a campaign message by ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMessageResponse | _D",
            _to_response(
                GetMessageResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}",
            summary="Get Campaign Message",
            description="Get a campaign message by ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_messages(
        self,
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `campaign_id`: `equals` (string) `name`: `contains` (string) `status`: `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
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
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMessageResponseCollection | _D:
        """Get Campaign Messages.

        Returns campaign messages based on filters.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/campaign-messages"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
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
            "GetMessageResponseCollection | _D",
            _to_response(
                GetMessageResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_campaign_messages(
        self,
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `campaign_id`: `equals` (string) `name`: `contains` (string) `status`: `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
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
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetMessageResponseCollection | _D]:
        """Iterate every page of `/api/campaign-messages`, calling `get_campaign_messages`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_campaign_messages(
                fields_campaign_message=fields_campaign_message,
                fields_campaign_variation=fields_campaign_variation,
                fields_campaign=fields_campaign,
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

    async def iter_campaign_messages_items(
        self,
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `campaign_id`: `equals` (string) `name`: `contains` (string) `status`: `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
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
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseResource | _D]:
        """Iterate every resource of `/api/campaign-messages`, across pages: the
        items of each page `iter_campaign_messages` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_campaign_messages`).
        """
        async for page in self.iter_campaign_messages(
            fields_campaign_message=fields_campaign_message,
            fields_campaign_variation=fields_campaign_variation,
            fields_campaign=fields_campaign,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_campaign_messages,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages",
            summary="Get Campaign Messages",
            description="Returns campaign messages based on filters.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "campaign_id": {"operators": ["equals"]},
                "name": {"operators": ["contains"]},
                "status": {"operators": ["equals"]},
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
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_messages_for_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMessageResponseCollection | _D:
        """Get Campaign Messages for Campaign Audience.

        Get all campaign messages for the given campaign audience ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}/campaign-messages"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMessageResponseCollection | _D",
            _to_response(
                GetMessageResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_campaign_messages_for_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetMessageResponseCollection | _D]:
        """Iterate every page of `/api/campaign-audiences/{id}/campaign-messages`, calling `get_campaign_messages_for_campaign_audience`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_campaign_messages_for_campaign_audience(
                id=id,
                fields_campaign_message=fields_campaign_message,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_campaign_messages_for_campaign_audience_items(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseResource | _D]:
        """Iterate every resource of `/api/campaign-audiences/{id}/campaign-messages`, across pages: the
        items of each page `iter_campaign_messages_for_campaign_audience` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_campaign_messages_for_campaign_audience`).
        """
        async for page in self.iter_campaign_messages_for_campaign_audience(
            id=id,
            fields_campaign_message=fields_campaign_message,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_campaign_messages_for_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-audiences/{id}/campaign-messages",
            summary="Get Campaign Messages for Campaign Audience",
            description="Get all campaign messages for the given campaign audience ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_audience_messages = _deprecated_alias(
        "get_campaign_audience_messages", "get_campaign_messages_for_campaign_audience"
    )
    get_messages_for_campaign_audience = _deprecated_alias(
        "get_messages_for_campaign_audience",
        "get_campaign_messages_for_campaign_audience",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_recipient_estimation(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the campaign for which to get the estimated number of recipients"
            ),
        ],
        *,
        fields_campaign_recipient_estimation: Annotated[
            list[Literal["estimated_recipient_count", "id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignRecipientEstimationResponse | _D:
        """Get Campaign Recipient Estimation.

        Get the estimated recipient count for a campaign with the provided campaign ID. You can refresh this count by using the `Create Campaign Recipient Estimation Job` endpoint.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-recipient-estimations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_recipient_estimation is not None:
            params["fields[campaign-recipient-estimation]"] = ",".join(
                str(_x) for _x in fields_campaign_recipient_estimation
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCampaignRecipientEstimationResponse | _D",
            _to_response(
                GetCampaignRecipientEstimationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_campaign_recipient_estimation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-recipient-estimations/{id}",
            summary="Get Campaign Recipient Estimation",
            description="Get the estimated recipient count for a campaign with the provided campaign ID. You can refresh this count by using the `Create Campaign Recipient Estimation Job` endpoint.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_recipient_estimation_job(
        self,
        id: Annotated[
            str,
            Field(
                description="The ID of the campaign to get recipient estimation status"
            ),
        ],
        *,
        fields_campaign_recipient_estimation_job: Annotated[
            list[_CampaignRecipientEstimationJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignRecipientEstimationJobResponse | _D:
        """Get Campaign Recipient Estimation Job.

        Retrieve the status of a recipient estimation job triggered with the `Create Campaign Recipient Estimation Job` endpoint.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-recipient-estimation-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_recipient_estimation_job is not None:
            params["fields[campaign-recipient-estimation-job]"] = ",".join(
                str(_x) for _x in fields_campaign_recipient_estimation_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCampaignRecipientEstimationJobResponse | _D",
            _to_response(
                GetCampaignRecipientEstimationJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_campaign_recipient_estimation_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-recipient-estimation-jobs/{id}",
            summary="Get Campaign Recipient Estimation Job",
            description="Retrieve the status of a recipient estimation job triggered with the `Create Campaign Recipient Estimation Job` endpoint.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_send_job(
        self,
        id: Annotated[str, Field(description="The ID of the campaign to send")],
        *,
        fields_campaign_send_job: Annotated[
            list[_CampaignSendJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignSendJobResponse | _D:
        """Get Campaign Send Job.

        Get a campaign send job

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-send-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_send_job is not None:
            params["fields[campaign-send-job]"] = ",".join(
                str(_x) for _x in fields_campaign_send_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCampaignSendJobResponse | _D",
            _to_response(
                GetCampaignSendJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_campaign_send_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-send-jobs/{id}",
            summary="Get Campaign Send Job",
            description="Get a campaign send job",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_translation: Annotated[
            list[_TranslationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign-message", "image", "translation"]] | None,
            Field(
                description="Include related campaign-message, image, or translation."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetVariationResponse | _D:
        """Get Campaign Variation.

        Get the campaign variation with the given ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        if fields_image is not None:
            params["fields[image]"] = ",".join(str(_x) for _x in fields_image)
        if fields_translation is not None:
            params["fields[translation]"] = ",".join(
                str(_x) for _x in fields_translation
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetVariationResponse | _D",
            _to_response(
                GetVariationResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}",
            summary="Get Campaign Variation",
            description="Get the campaign variation with the given ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_campaigns(
        self,
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains` (string) `archived`: `equals` (boolean) `builder`: `equals` (string) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["campaign-audiences", "campaign-messages", "tags"]] | None,
            Field(
                description="Include related campaign-audiences, campaign-messages, or tags."
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created_at",
                "-created_at",
                "id",
                "-id",
                "name",
                "-name",
                "updated_at",
                "-updated_at",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetOmniCampaignResponseCollection | _D:
        """Get Campaigns.

        Get all campaigns, with optional filtering.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/campaigns"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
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
            "GetOmniCampaignResponseCollection | _D",
            _to_response(
                GetOmniCampaignResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_campaigns(
        self,
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains` (string) `archived`: `equals` (boolean) `builder`: `equals` (string) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["campaign-audiences", "campaign-messages", "tags"]] | None,
            Field(
                description="Include related campaign-audiences, campaign-messages, or tags."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created_at",
                "-created_at",
                "id",
                "-id",
                "name",
                "-name",
                "updated_at",
                "-updated_at",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetOmniCampaignResponseCollection | _D]:
        """Iterate every page of `/api/campaigns`, calling `get_campaigns`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_campaigns(
                fields_campaign_audience=fields_campaign_audience,
                fields_campaign_message=fields_campaign_message,
                fields_campaign=fields_campaign,
                fields_tag=fields_tag,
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

    async def iter_campaigns_items(
        self,
        *,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains` (string) `archived`: `equals` (boolean) `builder`: `equals` (string) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["campaign-audiences", "campaign-messages", "tags"]] | None,
            Field(
                description="Include related campaign-audiences, campaign-messages, or tags."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created_at",
                "-created_at",
                "id",
                "-id",
                "name",
                "-name",
                "updated_at",
                "-updated_at",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[OmniCampaignResponseResource | _D]:
        """Iterate every resource of `/api/campaigns`, across pages: the
        items of each page `iter_campaigns` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_campaigns`).
        """
        async for page in self.iter_campaigns(
            fields_campaign_audience=fields_campaign_audience,
            fields_campaign_message=fields_campaign_message,
            fields_campaign=fields_campaign,
            fields_tag=fields_tag,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_campaigns,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns",
            summary="Get Campaigns",
            description="Get all campaigns, with optional filtering.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "id": {"operators": ["any"]},
                "name": {"operators": ["contains"]},
                "archived": {"operators": ["equals"], "type": "bool"},
                "builder": {"operators": ["equals"]},
                "created_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated_at": {
                    "operators": [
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
    async def get_image_for_campaign_message(
        self,
        id: str,
        *,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetImageResponse | _D | None:
        """Get Image for Campaign Message.

        Return the related image for a given campaign message

        Scopes: `campaigns:read`, `images:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/image"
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
        get_image_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/image",
            summary="Get Image for Campaign Message",
            description="Return the related image for a given campaign message",
            scopes=("campaigns:read", "images:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_image = _deprecated_alias(
        "get_campaign_message_image", "get_image_for_campaign_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_image_for_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        fields_image: Annotated[
            list[_ImageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetImageResponse | _D | None:
        """Get Image for Campaign Variation.

        Get the image for the given campaign variation ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}/image"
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
        get_image_for_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}/image",
            summary="Get Image for Campaign Variation",
            description="Get the image for the given campaign variation ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_variation_image = _deprecated_alias(
        "get_campaign_variation_image", "get_image_for_campaign_variation"
    )

    async def get_image_id_for_campaign_message(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessageImageRelationshipResponse | _D | None:
        """Get Image ID for Campaign Message.

        Returns the ID of the related image

        Scopes: `campaigns:read`, `images:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/image"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignMessageImageRelationshipResponse | _D | None",
            _to_response(
                GetCampaignMessageImageRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_image_id_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/relationships/image",
            summary="Get Image ID for Campaign Message",
            description="Returns the ID of the related image",
            scopes=("campaigns:read", "images:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_relationships_image = _deprecated_alias(
        "get_campaign_message_relationships_image", "get_image_id_for_campaign_message"
    )

    async def get_image_id_for_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignVariationImageRelationshipResponse | _D | None:
        """Get Image ID for Campaign Variation.

        Get the image relationship for the given campaign variation ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}/relationships/image"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignVariationImageRelationshipResponse | _D | None",
            _to_response(
                GetCampaignVariationImageRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_image_id_for_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}/relationships/image",
            summary="Get Image ID for Campaign Variation",
            description="Get the image relationship for the given campaign variation ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_variation_relationships_image = _deprecated_alias(
        "get_campaign_variation_relationships_image",
        "get_image_id_for_campaign_variation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_message_for_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMessageResponse | _D | None:
        """Get Message for Campaign Variation.

        Get the campaign message for the given campaign variation ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}/campaign-message"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMessageResponse | _D | None",
            _to_response(
                GetMessageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_message_for_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}/campaign-message",
            summary="Get Message for Campaign Variation",
            description="Get the campaign message for the given campaign variation ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_variation_message = _deprecated_alias(
        "get_campaign_variation_message", "get_message_for_campaign_variation"
    )

    async def get_message_id_for_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignVariationMessageRelationshipResponse | _D | None:
        """Get Message ID for Campaign Variation.

        Get the campaign message relationship for the given campaign variation ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}/relationships/campaign-message"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignVariationMessageRelationshipResponse | _D | None",
            _to_response(
                GetCampaignVariationMessageRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_message_id_for_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}/relationships/campaign-message",
            summary="Get Message ID for Campaign Variation",
            description="Get the campaign message relationship for the given campaign variation ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_variation_relationships_message = _deprecated_alias(
        "get_campaign_variation_relationships_message",
        "get_message_id_for_campaign_variation",
    )

    async def get_message_ids_for_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessagesRelationshipsResponseCollection | _D | None:
        """Get Message IDs for Campaign.

        Get all campaign message relationships for the given campaign ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}/relationships/campaign-messages"
        params: dict[str, Any] = {}
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCampaignMessagesRelationshipsResponseCollection | _D | None",
            _to_response(
                GetCampaignMessagesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    async def iter_message_ids_for_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCampaignMessagesRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/campaigns/{id}/relationships/campaign-messages`, calling `get_message_ids_for_campaign`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_message_ids_for_campaign(
                id=id, page_cursor=cursor, request_options=request_options
            )
            if page is None:
                return
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    setattr(
        get_message_ids_for_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}/relationships/campaign-messages",
            summary="Get Message IDs for Campaign",
            description="Get all campaign message relationships for the given campaign ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_relationships_campaign_messages = _deprecated_alias(
        "get_campaign_relationships_campaign_messages", "get_message_ids_for_campaign"
    )
    get_campaign_relationships_messages = _deprecated_alias(
        "get_campaign_relationships_messages", "get_message_ids_for_campaign"
    )

    async def get_message_ids_for_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignAudienceMessagesRelationshipsResponseCollection | _D:
        """Get Message IDs for Campaign Audience.

        Get all campaign messages relationships for the given campaign audience ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}/relationships/campaign-messages"
        params: dict[str, Any] = {}
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCampaignAudienceMessagesRelationshipsResponseCollection | _D",
            _to_response(
                GetCampaignAudienceMessagesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_message_ids_for_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCampaignAudienceMessagesRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/campaign-audiences/{id}/relationships/campaign-messages`, calling `get_message_ids_for_campaign_audience`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_message_ids_for_campaign_audience(
                id=id, page_cursor=cursor, request_options=request_options
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_message_ids_for_campaign_audience_items(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        *,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CampaignMessageResourceIdentifier | _D]:
        """Iterate every resource of `/api/campaign-audiences/{id}/relationships/campaign-messages`, across pages: the
        items of each page `iter_message_ids_for_campaign_audience` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_message_ids_for_campaign_audience`).
        """
        async for page in self.iter_message_ids_for_campaign_audience(
            id=id, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_message_ids_for_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-audiences/{id}/relationships/campaign-messages",
            summary="Get Message IDs for Campaign Audience",
            description="Get all campaign messages relationships for the given campaign audience ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_audience_relationships_messages = _deprecated_alias(
        "get_campaign_audience_relationships_messages",
        "get_message_ids_for_campaign_audience",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_messages_for_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMessageResponseCollection | _D:
        """Get Messages for Campaign.

        Get all messages for the given campaign.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}/campaign-messages"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMessageResponseCollection | _D",
            _to_response(
                GetMessageResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_messages_for_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetMessageResponseCollection | _D]:
        """Iterate every page of `/api/campaigns/{id}/campaign-messages`, calling `get_messages_for_campaign`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_messages_for_campaign(
                id=id,
                fields_campaign_message=fields_campaign_message,
                fields_campaign_variation=fields_campaign_variation,
                fields_campaign=fields_campaign,
                include=include,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_messages_for_campaign_items(
        self,
        id: Annotated[str, Field(description="The campaign ID")],
        *,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["campaign", "campaign-variations"]] | None,
            Field(description="Include related campaign or campaign-variations."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseResource | _D]:
        """Iterate every resource of `/api/campaigns/{id}/campaign-messages`, across pages: the
        items of each page `iter_messages_for_campaign` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_messages_for_campaign`).
        """
        async for page in self.iter_messages_for_campaign(
            id=id,
            fields_campaign_message=fields_campaign_message,
            fields_campaign_variation=fields_campaign_variation,
            fields_campaign=fields_campaign,
            include=include,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_messages_for_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}/campaign-messages",
            summary="Get Messages for Campaign",
            description="Get all messages for the given campaign.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_campaign_messages = _deprecated_alias(
        "get_campaign_campaign_messages", "get_messages_for_campaign"
    )

    async def get_tag_ids_for_campaign(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignTagsRelationshipsResponseCollection | _D | None:
        """Get Tag IDs for Campaign.

        Get all tag relationships for the given campaign ID.

        Scopes: `campaigns:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}/relationships/tags"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignTagsRelationshipsResponseCollection | _D | None",
            _to_response(
                GetCampaignTagsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_tag_ids_for_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}/relationships/tags",
            summary="Get Tag IDs for Campaign",
            description="Get all tag relationships for the given campaign ID.",
            scopes=("campaigns:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_campaign_relationships_tags = _deprecated_alias(
        "get_campaign_relationships_tags", "get_tag_ids_for_campaign"
    )

    async def get_tag_ids_for_campaign_message(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessageTagsRelationshipsResponseCollection | _D:
        """Get Tag IDs for Campaign Message.

        Get all tag relationships for the given campaign message ID.

        Scopes: `campaigns:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/tags"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignMessageTagsRelationshipsResponseCollection | _D",
            _to_response(
                GetCampaignMessageTagsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tag_ids_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/relationships/tags",
            summary="Get Tag IDs for Campaign Message",
            description="Get all tag relationships for the given campaign message ID.",
            scopes=("campaigns:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_campaign_message_relationships_tags = _deprecated_alias(
        "get_campaign_message_relationships_tags", "get_tag_ids_for_campaign_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tags_for_campaign(
        self,
        id: str,
        *,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags for Campaign.

        Get the tags on the given campaign ID.

        Scopes: `campaigns:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/campaigns/{_path_segment(id)}/tags"
        params: dict[str, Any] = {}
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagResponseCollection | _D",
            _to_response(
                GetTagResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tags_for_campaign,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaigns/{id}/tags",
            summary="Get Tags for Campaign",
            description="Get the tags on the given campaign ID.",
            scopes=("campaigns:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_campaign_tags = _deprecated_alias("get_campaign_tags", "get_tags_for_campaign")

    @requires_dict_responses_for_sparse_fields
    async def get_tags_for_campaign_message(
        self,
        id: str,
        *,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags for Campaign Message.

        Get all tags for the given campaign message ID.

        Scopes: `campaigns:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/tags"
        params: dict[str, Any] = {}
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagResponseCollection | _D",
            _to_response(
                GetTagResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tags_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/tags",
            summary="Get Tags for Campaign Message",
            description="Get all tags for the given campaign message ID.",
            scopes=("campaigns:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_campaign_message_tags = _deprecated_alias(
        "get_campaign_message_tags", "get_tags_for_campaign_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_template_for_campaign_message(
        self,
        id: str,
        *,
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
    ) -> GetTemplateResponse | _D | None:
        """Get Template for Campaign Message.

        Return the related template

        Scopes: `campaigns:read`, `templates:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/template"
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
        get_template_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/template",
            summary="Get Template for Campaign Message",
            description="Return the related template",
            scopes=("campaigns:read", "templates:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_template = _deprecated_alias(
        "get_campaign_message_template", "get_template_for_campaign_message"
    )

    async def get_template_id_for_campaign_message(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessageTemplateRelationshipResponse | _D | None:
        """Get Template ID for Campaign Message.

        Returns the ID of the related template

        Scopes: `campaigns:read`, `templates:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/template"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignMessageTemplateRelationshipResponse | _D | None",
            _to_response(
                GetCampaignMessageTemplateRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_template_id_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/relationships/template",
            summary="Get Template ID for Campaign Message",
            description="Returns the ID of the related template",
            scopes=("campaigns:read", "templates:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_relationships_template = _deprecated_alias(
        "get_campaign_message_relationships_template",
        "get_template_id_for_campaign_message",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_translation_for_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        fields_translation: Annotated[
            list[_TranslationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTranslationResponse | _D | None:
        """Get Translation for Campaign Variation.

        Get the translation for the given campaign variation ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}/translation"
        params: dict[str, Any] = {}
        if fields_translation is not None:
            params["fields[translation]"] = ",".join(
                str(_x) for _x in fields_translation
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTranslationResponse | _D | None",
            _to_response(
                GetTranslationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_translation_for_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}/translation",
            summary="Get Translation for Campaign Variation",
            description="Get the translation for the given campaign variation ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_variation_translation = _deprecated_alias(
        "get_campaign_variation_translation", "get_translation_for_campaign_variation"
    )

    async def get_translation_id_for_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignVariationTranslationRelationshipResponse | _D | None:
        """Get Translation ID for Campaign Variation.

        Get the translation relationship for the given campaign variation ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}/relationships/translation"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignVariationTranslationRelationshipResponse | _D | None",
            _to_response(
                GetCampaignVariationTranslationRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_translation_id_for_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-variations/{id}/relationships/translation",
            summary="Get Translation ID for Campaign Variation",
            description="Get the translation relationship for the given campaign variation ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_variation_relationships_translation = _deprecated_alias(
        "get_campaign_variation_relationships_translation",
        "get_translation_id_for_campaign_variation",
    )

    async def get_variation_ids_for_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCampaignMessageVariationsRelationshipsResponseCollection | _D:
        """Get Variation IDs for Campaign Message.

        Get all campaign variation relationships for the given campaign message ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/campaign-variations"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCampaignMessageVariationsRelationshipsResponseCollection | _D",
            _to_response(
                GetCampaignMessageVariationsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_variation_ids_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/relationships/campaign-variations",
            summary="Get Variation IDs for Campaign Message",
            description="Get all campaign variation relationships for the given campaign message ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_relationships_variations = _deprecated_alias(
        "get_campaign_message_relationships_variations",
        "get_variation_ids_for_campaign_message",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_variations_for_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        *,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetVariationResponseCollection | _D:
        """Get Variations for Campaign Message.

        Get all campaign variations for the given campaign message ID.

        Scopes: `campaigns:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/campaign-variations"
        params: dict[str, Any] = {}
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetVariationResponseCollection | _D",
            _to_response(
                GetVariationResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_variations_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/campaign-messages/{id}/campaign-variations",
            summary="Get Variations for Campaign Message",
            description="Get all campaign variations for the given campaign message ID.",
            scopes=("campaigns:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_campaign_message_variations = _deprecated_alias(
        "get_campaign_message_variations", "get_variations_for_campaign_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def refresh_campaign_recipient_estimation(
        self,
        body: CampaignRecipientEstimationJobCreateQuery | dict[str, Any] | None = None,
        *,
        id: str | None = None,
        fields_campaign_recipient_estimation_job: Annotated[
            list[_CampaignRecipientEstimationJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCampaignRecipientEstimationJobResponse | _D | None:
        """Refresh Campaign Recipient Estimation.

        Trigger an asynchronous job to update the estimated number of recipients for the given campaign ID. Use the `Get Campaign Recipient Estimation Job` endpoint to retrieve the status of this estimation job. Use the `Get Campaign Recipient Estimation` endpoint to retrieve the estimated recipient count for a given campaign.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `id=`, and the SDK builds the JSON:API document; or
        pass the whole document as `body=`.
        """
        path = "/api/campaign-recipient-estimation-jobs"
        params: dict[str, Any] = {}
        if fields_campaign_recipient_estimation_job is not None:
            params["fields[campaign-recipient-estimation-job]"] = ",".join(
                str(_x) for _x in fields_campaign_recipient_estimation_job
            )
        payload = _build_body(
            CampaignRecipientEstimationJobCreateQuery,
            body,
            resource_type="campaign-recipient-estimation-job",
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCampaignRecipientEstimationJobResponse | _D | None",
            _to_response(
                PostCampaignRecipientEstimationJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        refresh_campaign_recipient_estimation,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-recipient-estimation-jobs",
            summary="Refresh Campaign Recipient Estimation",
            description="Trigger an asynchronous job to update the estimated number of recipients for the given campaign ID. Use the `Get Campaign Recipient Estimation Job` endpoint to retrieve the status of this estimation job. Use the `Get Campaign Recipient Estimation` endpoint to retrieve the estimated recipient count for a given campaign.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_recipient_estimation_job = _deprecated_alias(
        "create_campaign_recipient_estimation_job",
        "refresh_campaign_recipient_estimation",
    )

    @requires_dict_responses_for_sparse_fields
    async def schedule_campaign_message(
        self,
        body: CampaignMessageScheduleQuery | dict[str, Any] | None = None,
        *,
        attributes: ScheduleCampaignMessageAttributes
        | CampaignMessageScheduleQueryAttributes
        | None = None,
        relationships: ScheduleCampaignMessageRelationships | None = None,
        fields_campaign_message_schedule: Annotated[
            list[
                Literal[
                    "id",
                    "send_date",
                    "send_time",
                    "strategy",
                    "throttle_interval",
                    "throttle_unit",
                    "throttling_percentage",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCampaignMessageScheduleResponse | _D | None:
        """Schedule Campaign Message.

        Schedule a single campaign message.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/campaign-message-schedule"
        params: dict[str, Any] = {}
        if fields_campaign_message_schedule is not None:
            params["fields[campaign-message-schedule]"] = ",".join(
                str(_x) for _x in fields_campaign_message_schedule
            )
        payload = _build_body(
            CampaignMessageScheduleQuery,
            body,
            resource_type="campaign-message-schedule",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "campaign-message": ("campaign-message", "campaign-message", False)
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCampaignMessageScheduleResponse | _D | None",
            _to_response(
                PostCampaignMessageScheduleResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        schedule_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-message-schedule",
            summary="Schedule Campaign Message",
            description="Schedule a single campaign message.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_message_schedule = _deprecated_alias(
        "create_campaign_message_schedule", "schedule_campaign_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def send_campaign(
        self,
        body: CampaignSendJobCreateQuery | dict[str, Any] | None = None,
        *,
        id: str | None = None,
        fields_campaign_send_job: Annotated[
            list[_CampaignSendJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCampaignSendJobResponse | _D | None:
        """Send Campaign.

        Trigger a campaign to send asynchronously

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `id=`, and the SDK builds the JSON:API document; or
        pass the whole document as `body=`.
        """
        path = "/api/campaign-send-jobs"
        params: dict[str, Any] = {}
        if fields_campaign_send_job is not None:
            params["fields[campaign-send-job]"] = ",".join(
                str(_x) for _x in fields_campaign_send_job
            )
        payload = _build_body(
            CampaignSendJobCreateQuery,
            body,
            resource_type="campaign-send-job",
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCampaignSendJobResponse | _D | None",
            _to_response(
                PostCampaignSendJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        send_campaign,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/campaign-send-jobs",
            summary="Send Campaign",
            description="Trigger a campaign to send asynchronously",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_campaign_send_job = _deprecated_alias(
        "create_campaign_send_job", "send_campaign"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_campaign(
        self,
        id: Annotated[str, Field(description="The campaign ID to be updated")],
        body: CampaignPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCampaignAttributes
        | CampaignPartialUpdateQueryAttributes
        | None = None,
        fields_campaign: Annotated[
            list[_CampaignFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchOmniCampaignResponse | _D | None:
        """Update Campaign.

        Update a campaign with the given campaign ID.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/campaigns/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign is not None:
            params["fields[campaign]"] = ",".join(str(_x) for _x in fields_campaign)
        payload = _build_body(
            CampaignPartialUpdateQuery,
            body,
            resource_type="campaign",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchOmniCampaignResponse | _D | None",
            _to_response(
                PatchOmniCampaignResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_campaign,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaigns/{id}",
            summary="Update Campaign",
            description="Update a campaign with the given campaign ID.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_campaign_audience(
        self,
        id: Annotated[str, Field(description="The ID of the audience")],
        body: AudienceUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCampaignAudienceAttributes
        | AudienceUpdateQueryAttributes
        | None = None,
        fields_campaign_audience: Annotated[
            list[_CampaignAudienceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchAudienceResponse | _D | None:
        """Update Campaign Audience.

        Update the campaign audience with the given ID.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/campaign-audiences/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_audience is not None:
            params["fields[campaign-audience]"] = ",".join(
                str(_x) for _x in fields_campaign_audience
            )
        payload = _build_body(
            AudienceUpdateQuery,
            body,
            resource_type="campaign-audience",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchAudienceResponse | _D | None",
            _to_response(
                PatchAudienceResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_campaign_audience,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaign-audiences/{id}",
            summary="Update Campaign Audience",
            description="Update the campaign audience with the given ID.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_campaign_message(
        self,
        id: Annotated[str, Field(description="The ID of the message")],
        body: MessagePartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCampaignMessageAttributes
        | MessagePartialUpdateQueryAttributes
        | None = None,
        fields_campaign_message: Annotated[
            list[_CampaignMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchMessageResponse | _D | None:
        """Update Campaign Message.

        Update a campaign message.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_message is not None:
            params["fields[campaign-message]"] = ",".join(
                str(_x) for _x in fields_campaign_message
            )
        payload = _build_body(
            MessagePartialUpdateQuery,
            body,
            resource_type="campaign-message",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchMessageResponse | _D | None",
            _to_response(
                PatchMessageResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaign-messages/{id}",
            summary="Update Campaign Message",
            description="Update a campaign message.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def update_campaign_message_schedule(
        self,
        id: str,
        body: CampaignMessageScheduleUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCampaignMessageScheduleAttributes
        | CampaignMessageScheduleUpdateQueryAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Campaign Message Schedule.

        Cancel or revert a scheduled campaign message.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/campaign-message-schedule/{_path_segment(id)}"
        payload = _build_body(
            CampaignMessageScheduleUpdateQuery,
            body,
            resource_type="campaign-message-schedule",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_campaign_message_schedule,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaign-message-schedule/{id}",
            summary="Update Campaign Message Schedule",
            description="Cancel or revert a scheduled campaign message.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_campaign_variation(
        self,
        id: Annotated[str, Field(description="The ID of the variation")],
        body: VariationPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCampaignVariationAttributes
        | VariationPartialUpdateQueryAttributes
        | None = None,
        fields_campaign_variation: Annotated[
            list[_CampaignVariationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchVariationResponse | _D | None:
        """Update Campaign Variation.

        Update the campaign variation with the given ID.

        Scopes: `campaigns:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/campaign-variations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_campaign_variation is not None:
            params["fields[campaign-variation]"] = ",".join(
                str(_x) for _x in fields_campaign_variation
            )
        payload = _build_body(
            VariationPartialUpdateQuery,
            body,
            resource_type="campaign-variation",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchVariationResponse | _D | None",
            _to_response(
                PatchVariationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_campaign_variation,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaign-variations/{id}",
            summary="Update Campaign Variation",
            description="Update the campaign variation with the given ID.",
            scopes=("campaigns:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def update_image_for_campaign_message(
        self,
        id: str,
        body: CampaignMessageImageUpdateQuery | dict[str, Any] | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Image for Campaign Message.

        Update a campaign message image

        Scopes: `campaigns:write`, `images:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/campaign-messages/{_path_segment(id)}/relationships/image"
        payload = _build_body(CampaignMessageImageUpdateQuery, body, required=True)
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_image_for_campaign_message,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/campaign-messages/{id}/relationships/image",
            summary="Update Image for Campaign Message",
            description="Update a campaign message image",
            scopes=("campaigns:write", "images:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    update_campaign_message_relationships_image = _deprecated_alias(
        "update_campaign_message_relationships_image",
        "update_image_for_campaign_message",
    )
