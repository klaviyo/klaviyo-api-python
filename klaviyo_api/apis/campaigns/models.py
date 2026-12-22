from __future__ import annotations
from datetime import date
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class ABTestSettingsWinnerMetric(OpenStrEnum):
    """
    The metric used to pick the winning variation.
    """

    clicks_unique = "clicks_unique"
    opens_unique = "opens_unique"
    placed_orders_unique = "placed_orders_unique"


class ABTestSettings(KlaviyoModel):
    winner_metric: Annotated[
        ABTestSettingsWinnerMetric | None,
        Field(
            description="The metric used to pick the winning variation.",
            title="ABTestSettingsWinnerMetric",
        ),
    ] = None
    winner_percentage: Annotated[
        int | None,
        Field(
            description="The percentage of the audience that receives the winning variation. The remainder is split evenly across the variations under test."
        ),
    ] = None
    winner_wait_hours: Annotated[
        int | None,
        Field(
            description="How long to collect results before picking a winner, in hours. New values may be at most 264 (11 days). Returned as null when no wait is set or the saved wait is outside 1-720 hours."
        ),
    ] = None


class AgentHints(KlaviyoModel):
    """
    Optional hints emitted by the API for agent callers
    """

    next_steps: Annotated[
        list[str] | None,
        Field(
            description="Suggested follow-up actions for agents to take after this response"
        ),
    ] = None


class AudienceCloneQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    id: Annotated[
        str,
        Field(
            description="The ID of the audience",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    name: Annotated[
        str | None,
        Field(description="The name of the audience", examples=["My Audience"]),
    ] = None


class AudienceDefinition(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(description="The name of the audience", examples=["My Audience"]),
    ] = None
    included: Annotated[
        list[str] | None,
        Field(description="The list of included group IDs", examples=[["abc123"]]),
    ] = None
    excluded: Annotated[
        list[str] | None,
        Field(description="The list of excluded group IDs", examples=[["abc123"]]),
    ] = None
    priority: Annotated[
        int | None, Field(description="The priority of the audience", examples=[1])
    ] = None


class AudienceInlineCreate(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    temporary_id: Annotated[
        str,
        Field(
            description="Client-supplied temporary ID. Messages reference this value via audience_temporary_id to establish the audience-message relationship.",
            examples=["aud_01HTXYZ"],
        ),
    ]
    name: Annotated[
        str | None,
        Field(description="The name of the audience", examples=["My Audience"]),
    ] = None
    included: Annotated[
        list[str] | None,
        Field(description="The list of included group IDs", examples=[["abc123"]]),
    ] = None
    excluded: Annotated[
        list[str] | None,
        Field(description="The list of excluded group IDs", examples=[["abc123"]]),
    ] = None


class AudienceResponseAttributes(KlaviyoModel):
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this audience was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this audience was last updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    definition: Annotated[
        AudienceDefinition, Field(description="The definition of this audience")
    ]


class AudienceUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        AudienceDefinition | None, Field(description="The definition of this audience")
    ] = None


class CampaignAudienceEnum(RootModel[Literal["campaign-audience"]]):
    root: Annotated[Literal["campaign-audience"], Field(title="CampaignAudienceEnum")]


class CampaignCloneQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(
            description="Name for the cloned campaign. Defaults to 'Copy of {source name}'."
        ),
    ] = None


class CampaignAudienceResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["campaign-audience"], Field(title="CampaignAudienceEnum")
    ] = "campaign-audience"
    id: str


class CampaignCreateQueryRelationshipsCampaignAudiences(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[CampaignAudienceResourceIdentifier]


class CampaignEnum(RootModel[Literal["campaign"]]):
    root: Annotated[Literal["campaign"], Field(title="CampaignEnum")]


class CampaignMessageEnum(RootModel[Literal["campaign-message"]]):
    root: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")]


class CampaignMessageScheduleQueryStrategy(StrEnum):
    """
    The send strategy to use: static, local_timezone, throttled, or smart_send_time
    """

    local_timezone = "local_timezone"
    smart_send_time = "smart_send_time"
    static = "static"
    throttled = "throttled"


class CampaignMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: str


class CampaignMessageScheduleQueryRelationshipsCampaignMessage(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CampaignMessageResourceIdentifier,
        Field(title="CampaignMessageResourceIdentifier"),
    ]


class CampaignMessageScheduleQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign_message: Annotated[
        CampaignMessageScheduleQueryRelationshipsCampaignMessage,
        Field(
            alias="campaign-message",
            title="CampaignMessageScheduleQueryRelationshipsCampaignMessage",
        ),
    ]


class CampaignMessageScheduleUpdateQueryAction(StrEnum):
    """
    The action to take: 'cancel' or 'revert'
    """

    cancel = "cancel"
    revert = "revert"


class CampaignMessageScheduleUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    action: Annotated[
        CampaignMessageScheduleUpdateQueryAction,
        Field(
            description="The action to take: 'cancel' or 'revert'",
            examples=["cancel"],
            title="CampaignMessageScheduleUpdateQueryAction",
        ),
    ]


class CampaignMessageScheduleUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-message-schedule"], Field(title="CampaignMessageScheduleEnum")
    ] = "campaign-message-schedule"
    id: str | None = None
    attributes: Annotated[
        CampaignMessageScheduleUpdateQueryAttributes,
        Field(title="CampaignMessageScheduleUpdateQueryAttributes"),
    ]


class CampaignRecipientEstimationJobResponseStatus(OpenStrEnum):
    """
    The status of the recipient estimation job
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class CampaignRecipientEstimationJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CampaignRecipientEstimationJobResponseStatus,
        Field(
            description="The status of the recipient estimation job",
            title="CampaignRecipientEstimationJobResponseStatus",
        ),
    ]


class CampaignRecipientEstimationResponseAttributes(KlaviyoModel):
    estimated_recipient_count: Annotated[
        int,
        Field(
            description="The estimated number of unique recipients the campaign will send to"
        ),
    ]


class CampaignSendJobPartialUpdateQueryAction(StrEnum):
    """
    The action you would like to take with this send job from among 'cancel' and 'revert'
    """

    cancel = "cancel"
    revert = "revert"


class CampaignSendJobPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    action: Annotated[
        CampaignSendJobPartialUpdateQueryAction,
        Field(
            description="The action you would like to take with this send job from among 'cancel' and 'revert'",
            examples=["cancel"],
            title="CampaignSendJobPartialUpdateQueryAction",
        ),
    ]


class CampaignSendJobPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-send-job"], Field(title="CampaignSendJobEnum")
    ] = "campaign-send-job"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the currently sending campaign to cancel or revert"
        ),
    ] = None
    attributes: Annotated[
        CampaignSendJobPartialUpdateQueryAttributes,
        Field(title="CampaignSendJobPartialUpdateQueryAttributes"),
    ]


class CampaignSendJobResponseStatus(OpenStrEnum):
    """
    The status of the send job
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class CampaignSendJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CampaignSendJobResponseStatus,
        Field(
            description="The status of the send job",
            title="CampaignSendJobResponseStatus",
        ),
    ]


class CampaignVariationEnum(RootModel[Literal["campaign-variation"]]):
    root: Annotated[Literal["campaign-variation"], Field(title="CampaignVariationEnum")]


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class DynamicMessageTrackingParam(KlaviyoModel):
    type: Annotated[
        Literal["dynamic"],
        Field(examples=["dynamic"], title="DynamicMessageTrackingParamType"),
    ] = "dynamic"
    name: str
    value: str


class DynamicSMSImage(KlaviyoModel):
    dynamic: Annotated[Literal[True] | None, Field(examples=[True])] = True
    dynamic_image_template: Annotated[
        str,
        Field(description="Dynamic image template URL (e.g., {{product.image_url}})."),
    ]


class EmailChannelDetails(KlaviyoModel):
    channel: Annotated[
        Literal["email"], Field(examples=["email"], title="EmailChannelDetailsChannel")
    ] = "email"
    template_id: str | None = None
    from_label: str | None = ""
    from_email: str | None = ""
    reply_to_email: str | None = ""
    cc_email: str | None = ""
    bcc_email: str | None = ""
    subject: str | None = ""
    preview_text: str | None = ""


class EmailContentSub(KlaviyoModel):
    subject: Annotated[
        str | None,
        Field(description="The subject of the message", examples=["Buy our product!"]),
    ] = None
    preview_text: Annotated[
        str | None,
        Field(
            description="Preview text associated with the message",
            examples=["My preview text"],
        ),
    ] = None
    from_email: Annotated[
        str | None,
        Field(
            description="The email the message should be sent from",
            examples=["store@my-company.com"],
        ),
    ] = None
    from_label: Annotated[
        str | None,
        Field(
            description="The label associated with the from_email",
            examples=["My Company"],
        ),
    ] = None
    reply_to_email: Annotated[
        str | None,
        Field(
            description="Optional Reply-To email address",
            examples=["reply-to@my-company.com"],
        ),
    ] = None
    cc_email: Annotated[
        str | None,
        Field(description="Optional CC email address", examples=["cc@my-company.com"]),
    ] = None
    bcc_email: Annotated[
        str | None,
        Field(
            description="Optional BCC email address", examples=["bcc@my-company.com"]
        ),
    ] = None


class CampaignResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: str


class CampaignVariationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign-variation"], Field(title="CampaignVariationEnum")]
    id: str


class ImageAssetFormat(OpenStrEnum):
    """
    The image file format.
    """

    gif = "gif"
    jpeg = "jpeg"
    jpg = "jpg"
    png = "png"
    webp = "webp"


class ImageAssetOrigin(OpenStrEnum):
    """
    The origin/source of the image (e.g., UI, API, AI, etc.).
    """

    adoption_sms_form_from_email_form = "ADOPTION_SMS_FORM_FROM_EMAIL_FORM"
    adoption_sms_multi_step_form_from_email_form = (
        "ADOPTION_SMS_MULTI_STEP_FORM_FROM_EMAIL_FORM"
    )
    ai = "AI"
    api = "API"
    application = "APPLICATION"
    cloned = "CLONED"
    composer = "COMPOSER"
    composer_ai_edited = "COMPOSER_AI_EDITED"
    composer_ai_generated = "COMPOSER_AI_GENERATED"
    composer_used_in_klaviyo_object = "COMPOSER_USED_IN_KLAVIYO_OBJECT"
    composer_user_uploaded = "COMPOSER_USER_UPLOADED"
    composer_web_scraped = "COMPOSER_WEB_SCRAPED"
    helpdesk_attachment = "HELPDESK_ATTACHMENT"
    integration = "INTEGRATION"
    klaviyo = "KLAVIYO"
    kvyo_grow = "KVYO_GROW"
    library = "LIBRARY"
    marketing_agent = "MARKETING_AGENT"
    sandbox = "SANDBOX"
    social_instagram = "SOCIAL_INSTAGRAM"
    social_instagram_overlaid = "SOCIAL_INSTAGRAM_OVERLAID"
    ui = "UI"
    web_scrape = "WEB_SCRAPE"


class ImageAssetImageType(OpenStrEnum):
    """
    The type of image (static or dynamic).
    """

    dynamic = "dynamic"
    static = "static"


class ImageAsset(KlaviyoModel):
    id: Annotated[
        int,
        Field(
            description="The unique identifier for this image asset. Not allowed on update."
        ),
    ]
    file_path: Annotated[
        str,
        Field(
            description="The file path of the image in Klaviyo's storage.",
            examples=["images/aa1ee5c1-039e-4d20-9e98-345755214556.jpeg"],
        ),
    ]
    name: Annotated[
        str,
        Field(
            description="The human-readable name of the image.",
            examples=["product-image"],
        ),
    ]
    format: Annotated[
        ImageAssetFormat,
        Field(description="The image file format.", title="ImageAssetFormat"),
    ]
    file_size: Annotated[int, Field(description="The size of the image file in bytes.")]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="Timestamp when the image was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    origin: Annotated[
        ImageAssetOrigin | None,
        Field(
            description="The origin/source of the image (e.g., UI, API, AI, etc.).",
            title="ImageAssetOrigin",
        ),
    ] = None
    url: Annotated[
        str,
        Field(
            description="The full URL to access the image.",
            examples=[
                "https://d3k81ch9hvuctc.cloudfront.net/company/RyGRiN/images/aa1ee5c1-039e-4d20-9e98-345755214556.jpeg"
            ],
        ),
    ]
    image_type: Annotated[
        ImageAssetImageType,
        Field(
            description="The type of image (static or dynamic).",
            title="ImageAssetImageType",
        ),
    ]
    l10n_key: Annotated[
        str | None,
        Field(
            description="Localization key for this image asset, if applicable.",
            examples=["sms::01KAPBZTQBAJFD5RG9NYXBWHMR::mms_static_image_asset_id"],
        ),
    ] = None


class ImageEnum(RootModel[Literal["image"]]):
    root: Annotated[Literal["image"], Field(title="ImageEnum")]


class ImageResponseAttributes(KlaviyoModel):
    name: str
    image_url: str
    format: str
    size: int
    hidden: bool
    updated_at: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]


class MediaAsset(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this media asset. Not allowed on update."
        ),
    ]
    company_id: Annotated[
        str,
        Field(description="The company ID that owns this media.", examples=["RyGRiN"]),
    ]
    url: Annotated[
        str,
        Field(
            description="The full URL to access the media.",
            examples=[
                "https://d3k81ch9hvuctc.cloudfront.net/company/RyGRiN/videos/01KG5BPQBSY8F12ZWTGYHPPRXC.mp4"
            ],
        ),
    ]
    media_type: Annotated[
        str | None,
        Field(
            description="The media type (e.g., 'video' for video assets).",
            examples=["video"],
        ),
    ] = "video"
    name: Annotated[
        str,
        Field(
            description="The human-readable name of the media.",
            examples=["demo video.1"],
        ),
    ]
    file_size: Annotated[int, Field(description="The size of the media file in bytes.")]
    thumbnail_url: Annotated[
        str | None,
        Field(description="Optional thumbnail URL for video previews in RCS cards."),
    ] = None
    l10n_key: Annotated[
        str | None,
        Field(description="Localization key for this media asset, if applicable."),
    ] = None


class MessageCloneQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    id: Annotated[str, Field(description="The ID of the message")]
    name: Annotated[str | None, Field(description="The name of the message")] = None


class MessageCloneQueryRelationshipsCampaignAudience(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CampaignAudienceResourceIdentifier,
        Field(title="CampaignAudienceResourceIdentifier"),
    ]


class MessageCloneQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign_audience: Annotated[
        MessageCloneQueryRelationshipsCampaignAudience,
        Field(
            alias="campaign-audience",
            title="MessageCloneQueryRelationshipsCampaignAudience",
        ),
    ]


class MessageCloneQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str, Field(description="The ID of the message")]
    attributes: Annotated[
        MessageCloneQueryAttributes, Field(title="MessageCloneQueryAttributes")
    ]
    relationships: Annotated[
        MessageCloneQueryRelationships, Field(title="MessageCloneQueryRelationships")
    ]


class MessageCreateQueryRelationshipsCampaign(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CampaignResourceIdentifier, Field(title="CampaignResourceIdentifier")
    ]


class MessageCreateQueryRelationshipsCampaignAudience(
    MessageCloneQueryRelationshipsCampaignAudience
):
    pass


class MessageCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign: Annotated[
        MessageCreateQueryRelationshipsCampaign,
        Field(title="MessageCreateQueryRelationshipsCampaign"),
    ]
    campaign_audience: Annotated[
        MessageCreateQueryRelationshipsCampaignAudience,
        Field(
            alias="campaign-audience",
            title="MessageCreateQueryRelationshipsCampaignAudience",
        ),
    ]


class MessageDefinitionStatus(OpenStrEnum):
    """
    The status of the message
    """

    cancelled = "cancelled"
    draft = "draft"
    scheduled = "scheduled"
    sending = "sending"
    sent = "sent"


class MessageInlineCreateThrottlingType(StrEnum):
    """
    Smart sending throttling configuration for this message
    """

    for_campaigns = "FOR_CAMPAIGNS"
    for_campaigns_and_flows = "FOR_CAMPAIGNS_AND_FLOWS"
    for_flows = "FOR_FLOWS"
    none_ = "NONE"


class MessageSendOptionsSendStrategy(OpenStrEnum):
    """
    The scheduling strategy for this message.
    """

    ab_send_time_test = "ab_send_time_test"
    content_variation = "content_variation"
    content_variation_local_timezone = "content_variation_local_timezone"
    local_timezone = "local_timezone"
    personalized_send_time_optimization = "personalized_send_time_optimization"
    send_time_optimization = "send_time_optimization"
    static = "static"
    throttled = "throttled"
    variation_per_second_throttled = "variation_per_second_throttled"


class MessageSendOptionsThrottlingType(OpenStrEnum):
    """
    The throttling type for this message
    """

    none_ = "none"
    throttle_for_campaigns = "throttle-for-campaigns"
    throttle_for_campaigns_and_flows = "throttle-for-campaigns-and-flows"
    throttle_for_flows = "throttle-for-flows"


class MessageSendOptionsThrottleUnit(OpenStrEnum):
    """
    The time unit each batch of recipients is sent over for throttled sends.
    """

    hour = "hour"
    minute = "minute"


class MessageSendOptions(KlaviyoModel):
    send_time: Annotated[
        AwareDatetime | None,
        Field(
            description="The UTC send time for this message",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    send_times: Annotated[
        dict[str, Any] | None,
        Field(
            description="Per-variation send times, keyed by variation ID. Populated for send-time optimization and AB send time test strategies.",
            title="MessageSendOptionsSendTimes",
        ),
    ] = None
    send_strategy: Annotated[
        MessageSendOptionsSendStrategy | None,
        Field(
            description="The scheduling strategy for this message.",
            title="MessageSendOptionsSendStrategy",
        ),
    ] = None
    recipient_percentage: Annotated[
        int | None,
        Field(description="The percentage of recipients to send this message to"),
    ] = None
    throttling_type: Annotated[
        MessageSendOptionsThrottlingType | None,
        Field(
            description="The throttling type for this message",
            title="MessageSendOptionsThrottlingType",
        ),
    ] = None
    throttle_unit: Annotated[
        MessageSendOptionsThrottleUnit | None,
        Field(
            description="The time unit each batch of recipients is sent over for throttled sends.",
            title="MessageSendOptionsThrottleUnit",
        ),
    ] = None
    throttle_interval: Annotated[
        int | None,
        Field(
            description="The number of throttle units between each batch of recipients for throttled sends. For example, 15 with a throttle_unit of 'minute' sends a batch every 15 minutes."
        ),
    ] = None
    is_ignoring_unsubscribes: Annotated[
        bool | None,
        Field(description="Whether to ignore unsubscribes for this message"),
    ] = None


class Links(KlaviyoModel):
    self: str


class PatchAudienceResponseAttributes(AudienceResponseAttributes):
    pass


class ImageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["image"], Field(title="ImageEnum")] = "image"
    id: str


class PostAudienceResponseAttributes(AudienceResponseAttributes):
    pass


class PostCampaignMessageScheduleResponseStrategy(OpenStrEnum):
    """
    The send strategy used for scheduling
    """

    local_timezone = "local_timezone"
    smart_send_time = "smart_send_time"
    static = "static"
    throttled = "throttled"


class PostCampaignMessageScheduleResponseThrottleUnit(OpenStrEnum):
    """
    The time unit each batch of recipients is sent over. Present when strategy is 'throttled'.
    """

    hour = "hour"
    minute = "minute"


class PostCampaignMessageScheduleResponseAttributes(KlaviyoModel):
    send_time: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime at which the message is scheduled to send. Null for smart_send_time strategy.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    send_date: Annotated[
        date | None,
        Field(
            description="The date on which the message is scheduled to send (present for smart_send_time strategy)"
        ),
    ] = None
    strategy: Annotated[
        PostCampaignMessageScheduleResponseStrategy,
        Field(
            description="The send strategy used for scheduling",
            title="PostCampaignMessageScheduleResponseStrategy",
        ),
    ]
    throttling_percentage: Annotated[
        int | None,
        Field(
            description="Percentage of recipients sent to per throttle unit. Present when strategy is 'throttled'."
        ),
    ] = None
    throttle_unit: Annotated[
        PostCampaignMessageScheduleResponseThrottleUnit | None,
        Field(
            description="The time unit each batch of recipients is sent over. Present when strategy is 'throttled'.",
            title="PostCampaignMessageScheduleResponseThrottleUnit",
        ),
    ] = None
    throttle_interval: Annotated[
        int | None,
        Field(
            description="The number of throttle units between each batch of recipients. Present when strategy is 'throttled'."
        ),
    ] = None


class PostCampaignRecipientEstimationJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CampaignRecipientEstimationJobResponseStatus,
        Field(
            description="The status of the recipient estimation job",
            title="PostCampaignRecipientEstimationJobResponseStatus",
        ),
    ]


class PostCampaignRecipientEstimationJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-recipient-estimation-job"],
        Field(title="CampaignRecipientEstimationJobEnum"),
    ] = "campaign-recipient-estimation-job"
    id: Annotated[
        str,
        Field(
            description="The ID of the campaign used for estimating recipients",
            examples=["01GMRWDSA0ARTAKE1SFX8JGXAY"],
        ),
    ]
    attributes: Annotated[
        PostCampaignRecipientEstimationJobResponseAttributes,
        Field(title="PostCampaignRecipientEstimationJobResponseAttributes"),
    ]
    links: Links


class PostCampaignSendJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CampaignSendJobResponseStatus,
        Field(
            description="The status of the send job",
            title="PostCampaignSendJobResponseStatus",
        ),
    ]


class PostCampaignSendJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-send-job"], Field(title="CampaignSendJobEnum")
    ] = "campaign-send-job"
    id: Annotated[str, Field(description="The ID of the campaign to send")]
    attributes: Annotated[
        PostCampaignSendJobResponseAttributes,
        Field(title="PostCampaignSendJobResponseAttributes"),
    ]
    links: Links


class PushActionButtonV0ActionType(OpenStrEnum):
    """
    The action type for a push notification action button.
    """

    deep_link = "deep_link"
    dismiss = "dismiss"
    open_app = "open_app"
    open_url = "open_url"


class PushActionButtonV0(KlaviyoModel):
    label: str
    action_type: Annotated[
        PushActionButtonV0ActionType,
        Field(
            description="The action type for a push notification action button.",
            title="PushActionButtonV0ActionType",
        ),
    ]
    url: str | None = None
    icon: str | None = None
    custom_action_id: str | None = None
    ios_deep_link: str | None = None
    android_deep_link: str | None = None


class PushCarouselCardV0(KlaviyoModel):
    image_asset_id: str
    action_type: Annotated[
        PushActionButtonV0ActionType,
        Field(
            description="The action type for a push notification action button.",
            title="PushCarouselCardV0ActionType",
        ),
    ]
    title: str | None = None
    description: str | None = None
    url: str | None = None
    ios_deep_link: str | None = None
    android_deep_link: str | None = None


class PushChannelDetailsBadgeConfig(OpenStrEnum):
    """
    A push message variation's badge config.
    """

    increment_one = "increment-one"
    set_count = "set-count"
    set_property = "set-property"


class PushChannelDetailsPushType(OpenStrEnum):
    """
    A push message variation's push type.
    """

    silent = "silent"
    standard = "standard"


class PushChannelDetails(KlaviyoModel):
    channel: Annotated[
        Literal["push"], Field(examples=["push"], title="PushChannelDetailsChannel")
    ] = "push"
    title: str | None = ""
    body: str | None = ""
    badge: bool | None = False
    badge_config: Annotated[
        PushChannelDetailsBadgeConfig | None,
        Field(
            description="A push message variation's badge config.",
            examples=["increment-one"],
            title="PushChannelDetailsBadgeConfig",
        ),
    ] = "increment-one"
    badge_value: Annotated[str | None, Field(examples=["1"])] = "1"
    sound_file_name: str | None = ""
    static_asset_id: int | None = None
    static_media_asset_id: str | None = None
    sound: bool | None = False
    open_action: int | None = 0
    dynamic_media_template: str | None = ""
    kv_pairs: Annotated[
        dict[str, Any] | None, Field(title="PushChannelDetailsKvPairs")
    ] = None
    push_type: Annotated[
        PushChannelDetailsPushType | None,
        Field(
            description="A push message variation's push type.",
            examples=["standard"],
            title="PushChannelDetailsPushType",
        ),
    ] = "standard"
    ios_deep_link: str | None = None
    android_deep_link: str | None = None
    web_url: str | None = None
    content_available: bool | None = None
    send_to_inbox: bool | None = None
    inbox_ttl_seconds: int | None = None
    mutable_content: bool | None = None
    video_asset_id: str | None = None
    action_buttons: list[PushActionButtonV0] | None = None
    carousel_cards: list[PushCarouselCardV0] | None = None
    fallback_title: str | None = None
    fallback_body: str | None = None
    push_platform_target: int | None = None
    send_to_primary: bool | None = None


class RCSSuggestionType(OpenStrEnum):
    """
    The type of action this suggestion performs.
    """

    open_url = "OPEN_URL"
    reply = "REPLY"


class RCSSuggestionOpenMode(OpenStrEnum):
    """
    How the URL opens on the device for OPEN_URL suggestions (browser vs webview size). Emitted to Infobip as openIn. Absent means browser.
    """

    browser = "BROWSER"
    webview_full = "WEBVIEW_FULL"
    webview_half = "WEBVIEW_HALF"
    webview_tall = "WEBVIEW_TALL"


class RCSSuggestion(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="Unique identifier for this suggestion/button.",
            examples=["quick-action-1767105662671"],
        ),
    ]
    text: Annotated[
        str,
        Field(
            description="The display text for the suggestion button. 25 characters is the rendered-length budget; the stored value may be longer because it is template-evaluated before it reaches the carrier.",
            examples=["Shop Now"],
        ),
    ]
    type: Annotated[
        RCSSuggestionType,
        Field(
            description="The type of action this suggestion performs.",
            title="RCSSuggestionType",
        ),
    ]
    url: Annotated[
        str | None,
        Field(
            description="The URL to open (required for OPEN_URL type).",
            examples=["https://www.example.com/shop"],
        ),
    ] = None
    open_mode: Annotated[
        RCSSuggestionOpenMode | None,
        Field(
            description="How the URL opens on the device for OPEN_URL suggestions (browser vs webview size). Emitted to Infobip as openIn. Absent means browser.",
            examples=["WEBVIEW_FULL"],
            title="RCSSuggestionOpenMode",
        ),
    ] = None


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class RenderOptionsSub(KlaviyoModel):
    shorten_links: Annotated[bool | None, Field(examples=[True])] = True
    add_org_prefix: Annotated[bool | None, Field(examples=[True])] = True
    add_info_link: Annotated[bool | None, Field(examples=[True])] = True
    add_opt_out_language: bool | None = False


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class SMSChannelDetailsTextMessageType(OpenStrEnum):
    """
    A sms message variation's text message type.

    Values match the Django OmniSMSTextMessageType (MESSAGE_FORMAT_*)
        constants.
    """

    mms = "MMS"
    rcs = "RCS"
    sms = "SMS"


class SMSContentSub(KlaviyoModel):
    body: Annotated[
        str | None, Field(description="The message body", examples=["My preview sms"])
    ] = None
    media_url: Annotated[str | None, Field(description="URL for included media")] = None


class SendSettingsSendStrategy(OpenStrEnum):
    """
    Send strategy type. Writable values are 'timezone' and 'simple'; 'simple' requires send_timezone.
    """

    content_variation = "content_variation"
    content_variation_local_timezone = "content_variation_local_timezone"
    personalized_send_time_optimization = "personalized_send_time_optimization"
    send_time_optimization = "send_time_optimization"
    simple = "simple"
    throttled = "throttled"
    timezone = "timezone"
    variation = "variation"
    variation_per_second_throttled = "variation_per_second_throttled"
    variation_send_time = "variation_send_time"


class SendSettings(KlaviyoModel):
    send_timezone: Annotated[
        str | None,
        Field(
            description="Timezone for send scheduling (IANA format). Must be 'UTC' when send_strategy is 'timezone', because each recipient's local timezone is used at send time."
        ),
    ] = None
    send_strategy: Annotated[
        SendSettingsSendStrategy | None,
        Field(
            description="Send strategy type. Writable values are 'timezone' and 'simple'; 'simple' requires send_timezone.",
            title="SendSettingsSendStrategy",
        ),
    ] = None
    send_passed_rltz_immediately: Annotated[
        bool | None, Field(description="Send to past-timezone recipients immediately")
    ] = None
    exit_condition_enabled: Annotated[
        bool | None,
        Field(description="Whether exit conditions are enabled for this campaign"),
    ] = None
    exit_condition_conversion_metric_id: Annotated[
        str | None,
        Field(description="The conversion metric ID used for exit conditions"),
    ] = None


class SendTimeSub(KlaviyoModel):
    datetime: Annotated[
        AwareDatetime,
        Field(
            description="The datetime that the message is to be sent",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    is_local: Annotated[
        bool,
        Field(
            description="Whether that datetime is to be a local datetime for the recipient"
        ),
    ]


class SlimImageReference(KlaviyoModel):
    static_image_asset_id: Annotated[
        int | None,
        Field(
            description="ID of the static image asset when the card uses a library image."
        ),
    ] = None
    dynamic_image_template: Annotated[
        str | None,
        Field(
            description="Dynamic image template (e.g. Django tags) for the card image."
        ),
    ] = None
    rendered_asset_url: Annotated[
        str | None, Field(description="Pre-rendered image URL when available.")
    ] = None


class StaticMessageTrackingParam(KlaviyoModel):
    type: Annotated[
        Literal["static"],
        Field(examples=["static"], title="StaticMessageTrackingParamType"),
    ] = "static"
    name: str
    value: str


class StaticSMSImage(KlaviyoModel):
    dynamic: Literal[False] | None = False
    static_image_asset_id: Annotated[
        int, Field(description="The ID of the static image asset to include.")
    ]


class TagEnum(RootModel[Literal["tag"]]):
    root: Annotated[Literal["tag"], Field(title="TagEnum")]


class TagResponseAttributes(KlaviyoModel):
    name: Annotated[str, Field(description="The Tag name", examples=["My Tag"])]


class TagGroupResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")]
    id: str


class TagResponseRelationshipsTagGroup(KlaviyoModel):
    data: Annotated[
        TagGroupResourceIdentifier | None, Field(title="TagGroupResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")]
    id: str


class TagResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")]
    id: str


class TagResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsCampaigns(KlaviyoModel):
    data: list[OmniCampaignResponseResource | CampaignResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")]
    id: str


class TagResponseRelationshipsFlows(KlaviyoModel):
    data: list[FlowResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationships(KlaviyoModel):
    tag_group: Annotated[
        TagResponseRelationshipsTagGroup | None,
        Field(alias="tag-group", title="TagResponseRelationshipsTagGroup"),
    ] = None
    lists: Annotated[
        TagResponseRelationshipsLists | None,
        Field(title="TagResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        TagResponseRelationshipsSegments | None,
        Field(title="TagResponseRelationshipsSegments"),
    ] = None
    campaigns: Annotated[
        TagResponseRelationshipsCampaigns | None,
        Field(title="TagResponseRelationshipsCampaigns"),
    ] = None
    flows: Annotated[
        TagResponseRelationshipsFlows | None,
        Field(title="TagResponseRelationshipsFlows"),
    ] = None


class TagResponseResource(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    id: Annotated[
        str,
        Field(
            description="The Tag ID", examples=["abcd1234-ef56-gh78-ij90-abcdef123456"]
        ),
    ]
    attributes: Annotated[TagResponseAttributes, Field(title="TagResponseAttributes")]
    relationships: Annotated[
        TagResponseRelationships | None, Field(title="TagResponseRelationships")
    ] = None
    links: Links


class TemplateEnum(RootModel[Literal["template"]]):
    root: Annotated[Literal["template"], Field(title="TemplateEnum")]


class TemplateResponseAttributes(KlaviyoModel):
    name: Annotated[str, Field(description="The name of the template")]
    editor_type: Annotated[
        str,
        Field(
            description="`editor_type` has a fixed set of values:\n* SYSTEM_DRAGGABLE: indicates a drag-and-drop editor template\n* SIMPLE: A rich text editor template\n* CODE: A custom HTML template\n* USER_DRAGGABLE: A hybrid template, using custom HTML in the drag-and-drop editor"
        ),
    ]
    html: Annotated[str, Field(description="The rendered HTML of the template")]
    text: Annotated[str | None, Field(description="The template plain_text")] = None
    amp: Annotated[
        str | None,
        Field(
            description="The AMP version of the template. Requires AMP Email to be enabled to access in-app. Refer to the AMP Email setup guide at https://developers.klaviyo.com/en/docs/send_amp_emails_in_klaviyo"
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="The date the template was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The date the template was updated in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    screenshot_url: Annotated[
        str | None,
        Field(
            description="A presigned URL to an image of the rendered template, valid for 24 hours. `null` when no screenshot is currently available for the template."
        ),
    ] = None


class TemplateResponseResource(KlaviyoModel):
    type: Annotated[Literal["template"], Field(title="TemplateEnum")] = "template"
    id: Annotated[str, Field(description="The ID of template")]
    attributes: Annotated[
        TemplateResponseAttributes, Field(title="TemplateResponseAttributes")
    ]
    links: Links


class ThrottledOptionsThrottleUnit(StrEnum):
    """
    The time unit each batch of recipients is sent over: 'hour' or 'minute'.
    """

    hour = "hour"
    minute = "minute"


class ThrottledOptions(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    throttling_percentage: Annotated[
        int,
        Field(
            description="Percentage of recipients to send to per throttle unit (1, 2, 5, 10, 11, 13, 14, 17, 20, 25, 33, or 50)",
            examples=[20],
        ),
    ]
    throttle_unit: Annotated[
        ThrottledOptionsThrottleUnit,
        Field(
            description="The time unit each batch of recipients is sent over: 'hour' or 'minute'.",
            examples=["hour"],
            title="ThrottledOptionsThrottleUnit",
        ),
    ] = "hour"
    throttle_interval: Annotated[
        int | None,
        Field(
            description="The number of throttle units between each batch of recipients: 1 to 59 when throttle_unit is 'minute', or 1 when it is 'hour'.",
            examples=[15],
        ),
    ] = None


class TimezoneOptions(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    send_past_timezones_tomorrow: Annotated[
        bool | None,
        Field(
            description="If true, recipients in timezones where the send time has already passed will receive the message the following day. If false, they receive it immediately."
        ),
    ] = False


class TranslationEnum(RootModel[Literal["translation"]]):
    root: Annotated[Literal["translation"], Field(title="TranslationEnum")]


class TranslationResponseChannel(OpenStrEnum):
    """
    The channel for this translation
    """

    email = "email"
    mobile_push = "mobile_push"
    smartling = "smartling"
    sms = "sms"
    web = "web"
    whatsapp = "whatsapp"


class TranslationResponseAttributes(KlaviyoModel):
    source_locale: Annotated[
        str,
        Field(description="The source locale for this translation", examples=["en"]),
    ]
    target_locales: Annotated[
        list[str], Field(description="The target locales for this translation")
    ]
    fallback_locale: Annotated[
        str | None,
        Field(description="The fallback locale for this translation", examples=["en"]),
    ] = None
    channel: Annotated[
        TranslationResponseChannel,
        Field(
            description="The channel for this translation",
            title="TranslationResponseChannel",
        ),
    ]
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for this translation",
            title="TranslationResponseMetadata",
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this translation was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this translation was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class TranslationResponseRelationshipsCampaignVariation(KlaviyoModel):
    data: Annotated[
        VariationResponseResource | CampaignVariationResourceIdentifier | None,
        Field(title="CampaignVariationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class FlowMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")]
    id: str


class TranslationResponseRelationshipsFlowMessage(KlaviyoModel):
    data: Annotated[
        FlowMessageResourceIdentifier | None,
        Field(title="FlowMessageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TemplateResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["template"], Field(title="TemplateEnum")] = "template"
    id: str


class TranslationResponseRelationshipsTemplate(KlaviyoModel):
    data: Annotated[
        TemplateResponseResource | TemplateResourceIdentifier | None,
        Field(title="TemplateResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TemplateUniversalContentResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["template-universal-content"],
        Field(title="TemplateUniversalContentEnum"),
    ]
    id: str


class TranslationResponseRelationshipsTemplateUniversalContent(KlaviyoModel):
    data: Annotated[
        TemplateUniversalContentResourceIdentifier | None,
        Field(title="TemplateUniversalContentResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ConsentPageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["consent-page"], Field(title="ConsentPageEnum")]
    id: str


class TranslationResponseRelationshipsConsentPage(KlaviyoModel):
    data: Annotated[
        ConsentPageResourceIdentifier | None,
        Field(title="ConsentPageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationResponseRelationships(KlaviyoModel):
    campaign_variation: Annotated[
        TranslationResponseRelationshipsCampaignVariation | None,
        Field(
            alias="campaign-variation",
            title="TranslationResponseRelationshipsCampaignVariation",
        ),
    ] = None
    flow_message: Annotated[
        TranslationResponseRelationshipsFlowMessage | None,
        Field(
            alias="flow-message", title="TranslationResponseRelationshipsFlowMessage"
        ),
    ] = None
    template: Annotated[
        TranslationResponseRelationshipsTemplate | None,
        Field(title="TranslationResponseRelationshipsTemplate"),
    ] = None
    template_universal_content: Annotated[
        TranslationResponseRelationshipsTemplateUniversalContent | None,
        Field(
            alias="template-universal-content",
            title="TranslationResponseRelationshipsTemplateUniversalContent",
        ),
    ] = None
    consent_page: Annotated[
        TranslationResponseRelationshipsConsentPage | None,
        Field(
            alias="consent-page", title="TranslationResponseRelationshipsConsentPage"
        ),
    ] = None


class TranslationResponseResource(KlaviyoModel):
    type: Annotated[Literal["translation"], Field(title="TranslationEnum")] = (
        "translation"
    )
    id: Annotated[
        str,
        Field(
            description="The composite ID of the translation in format {resource_type}::{qualifier}::{collection_id}",
            examples=["campaign-variation::email::01KH00000000000000000000AB"],
        ),
    ]
    attributes: Annotated[
        TranslationResponseAttributes, Field(title="TranslationResponseAttributes")
    ]
    relationships: Annotated[
        TranslationResponseRelationships | None,
        Field(title="TranslationResponseRelationships"),
    ] = None
    links: Links


class VariationCreateQueryRelationshipsCampaignMessage(
    CampaignMessageScheduleQueryRelationshipsCampaignMessage
):
    pass


class VariationCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign_message: Annotated[
        VariationCreateQueryRelationshipsCampaignMessage,
        Field(
            alias="campaign-message",
            title="VariationCreateQueryRelationshipsCampaignMessage",
        ),
    ]


class VariationResponseRelationshipsCampaignMessage(KlaviyoModel):
    data: Annotated[
        MessageResponseResource | CampaignMessageResourceIdentifier | None,
        Field(title="CampaignMessageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["translation"], Field(title="TranslationEnum")]
    id: str


class VariationResponseRelationshipsTranslation(KlaviyoModel):
    data: Annotated[
        TranslationResponseResource | TranslationResourceIdentifier | None,
        Field(title="TranslationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class VariationResponseRelationshipsImage(KlaviyoModel):
    data: Annotated[
        ImageResponseResource | ImageResourceIdentifier | None,
        Field(title="ImageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class VariationResponseRelationships(KlaviyoModel):
    campaign_message: Annotated[
        VariationResponseRelationshipsCampaignMessage | None,
        Field(
            alias="campaign-message",
            title="VariationResponseRelationshipsCampaignMessage",
        ),
    ] = None
    translation: Annotated[
        VariationResponseRelationshipsTranslation | None,
        Field(title="VariationResponseRelationshipsTranslation"),
    ] = None
    image: Annotated[
        VariationResponseRelationshipsImage | None,
        Field(title="VariationResponseRelationshipsImage"),
    ] = None


class WhatsappChannelDetails(KlaviyoModel):
    channel: Annotated[
        Literal["whatsapp"],
        Field(examples=["whatsapp"], title="WhatsappChannelDetailsChannel"),
    ] = "whatsapp"
    template_id: str | None = None
    shorten_links: Annotated[bool | None, Field(examples=[True])] = True


class AudienceCloneQueryRelationshipsCampaign(MessageCreateQueryRelationshipsCampaign):
    pass


class AudienceCloneQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign: Annotated[
        AudienceCloneQueryRelationshipsCampaign | None,
        Field(title="AudienceCloneQueryRelationshipsCampaign"),
    ] = None


class AudienceCloneQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-audience-clone"], Field(title="CampaignAudienceCloneEnum")
    ] = "campaign-audience-clone"
    id: Annotated[
        str,
        Field(
            description="The ID of the audience",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        AudienceCloneQueryAttributes, Field(title="AudienceCloneQueryAttributes")
    ]
    relationships: Annotated[
        AudienceCloneQueryRelationships | None,
        Field(title="AudienceCloneQueryRelationships"),
    ] = None


class AudienceCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        AudienceDefinition, Field(description="The definition of this audience")
    ]


class AudienceCreateQueryRelationshipsCampaign(MessageCreateQueryRelationshipsCampaign):
    pass


class AudienceCreateQueryRelationshipsCampaignMessages(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[CampaignMessageResourceIdentifier]


class AudienceCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign: Annotated[
        AudienceCreateQueryRelationshipsCampaign,
        Field(title="AudienceCreateQueryRelationshipsCampaign"),
    ]
    campaign_messages: Annotated[
        AudienceCreateQueryRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="AudienceCreateQueryRelationshipsCampaignMessages",
        ),
    ] = None


class AudienceCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-audience"], Field(title="CampaignAudienceEnum")
    ] = "campaign-audience"
    attributes: Annotated[
        AudienceCreateQueryAttributes, Field(title="AudienceCreateQueryAttributes")
    ]
    relationships: Annotated[
        AudienceCreateQueryRelationships,
        Field(title="AudienceCreateQueryRelationships"),
    ]


class AudienceResponseRelationshipsCampaign(KlaviyoModel):
    data: Annotated[
        OmniCampaignResponseResource | CampaignResourceIdentifier | None,
        Field(title="CampaignResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class AudienceResponseRelationshipsCampaignMessages(KlaviyoModel):
    data: list[MessageResponseResource | CampaignMessageResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class AudienceResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        AudienceResponseRelationshipsCampaign | None,
        Field(title="AudienceResponseRelationshipsCampaign"),
    ] = None
    campaign_messages: Annotated[
        AudienceResponseRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="AudienceResponseRelationshipsCampaignMessages",
        ),
    ] = None


class AudienceResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["campaign-audience"], Field(title="CampaignAudienceEnum")
    ] = "campaign-audience"
    id: Annotated[
        str,
        Field(
            description="The ID of the audience",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        AudienceResponseAttributes, Field(title="AudienceResponseAttributes")
    ]
    relationships: Annotated[
        AudienceResponseRelationships | None,
        Field(title="AudienceResponseRelationships"),
    ] = None
    links: Links


class AudienceUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-audience"], Field(title="CampaignAudienceEnum")
    ] = "campaign-audience"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the audience",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ] = None
    attributes: Annotated[
        AudienceUpdateQueryAttributes, Field(title="AudienceUpdateQueryAttributes")
    ]


class CampaignCloneQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: Annotated[str, Field(description="The campaign ID to be cloned")]
    attributes: Annotated[
        CampaignCloneQueryAttributes, Field(title="CampaignCloneQueryAttributes")
    ]


class CampaignCreateQueryRelationshipsCampaignMessages(
    AudienceCreateQueryRelationshipsCampaignMessages
):
    pass


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    id: str


class CampaignCreateQueryRelationshipsTags(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[TagResourceIdentifier]


class CampaignCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign_audiences: Annotated[
        CampaignCreateQueryRelationshipsCampaignAudiences | None,
        Field(
            alias="campaign-audiences",
            title="CampaignCreateQueryRelationshipsCampaignAudiences",
        ),
    ] = None
    campaign_messages: Annotated[
        CampaignCreateQueryRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="CampaignCreateQueryRelationshipsCampaignMessages",
        ),
    ] = None
    tags: Annotated[
        CampaignCreateQueryRelationshipsTags | None,
        Field(title="CampaignCreateQueryRelationshipsTags"),
    ] = None


class CampaignDefinition(KlaviyoModel):
    name: Annotated[str | None, Field(description="The campaign name")] = None
    builder: Annotated[
        str | None,
        Field(description="Builder type: canvas or wizard", examples=["canvas"]),
    ] = None
    archived: Annotated[
        bool | None, Field(description="Whether the campaign has been archived")
    ] = None
    color: Annotated[
        str | None,
        Field(
            description="Campaign display color as a 6-digit hex string without '#' (e.g. 'ff5733')"
        ),
    ] = None
    description: Annotated[
        str | None, Field(description="A short description of the campaign")
    ] = None
    send_settings: Annotated[
        SendSettings | None, Field(description="Campaign-level send configuration")
    ] = None


class CampaignMessageAssignTemplateQueryRelationshipsTemplate(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        TemplateResourceIdentifier, Field(title="TemplateResourceIdentifier")
    ]


class CampaignMessageAssignTemplateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    template: Annotated[
        CampaignMessageAssignTemplateQueryRelationshipsTemplate,
        Field(title="CampaignMessageAssignTemplateQueryRelationshipsTemplate"),
    ]


class CampaignMessageAssignTemplateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str, Field(description="The message ID to be assigned to")]
    relationships: Annotated[
        CampaignMessageAssignTemplateQueryRelationships,
        Field(title="CampaignMessageAssignTemplateQueryRelationships"),
    ]


class CampaignMessageImageUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[ImageResourceIdentifier, Field(title="ImageResourceIdentifier")]


class CampaignMessageScheduleQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    send_time: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime at which the message should be sent (must be in the future). Required when strategy is not 'smart_send_time'.",
            examples=["2026-08-01T14:30:00+00:00"],
        ),
    ] = None
    send_date: Annotated[
        date | None,
        Field(
            description="The date on which the message should be sent. Required when strategy is 'smart_send_time'. Must not be in the past.",
            examples=["2026-08-01"],
        ),
    ] = None
    strategy: Annotated[
        CampaignMessageScheduleQueryStrategy,
        Field(
            description="The send strategy to use: static, local_timezone, throttled, or smart_send_time",
            examples=["static"],
            title="CampaignMessageScheduleQueryStrategy",
        ),
    ]
    throttled_options: Annotated[
        ThrottledOptions | None,
        Field(
            description="Required when strategy is 'throttled'. Configuration for throttled sending."
        ),
    ] = None
    timezone_options: Annotated[
        TimezoneOptions | None,
        Field(
            description="Optional when strategy is 'local_timezone'. Configuration for timezone-based sending."
        ),
    ] = None


class CampaignMessageScheduleQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-message-schedule"], Field(title="CampaignMessageScheduleEnum")
    ] = "campaign-message-schedule"
    attributes: Annotated[
        CampaignMessageScheduleQueryAttributes,
        Field(title="CampaignMessageScheduleQueryAttributes"),
    ]
    relationships: Annotated[
        CampaignMessageScheduleQueryRelationships,
        Field(title="CampaignMessageScheduleQueryRelationships"),
    ]


class CampaignMessageScheduleUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignMessageScheduleUpdateQueryResource


class CampaignPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        CampaignDefinition, Field(description="The campaign definition to update")
    ]


class CampaignPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: Annotated[str | None, Field(description="The campaign ID to be updated")] = None
    attributes: Annotated[
        CampaignPartialUpdateQueryAttributes,
        Field(title="CampaignPartialUpdateQueryAttributes"),
    ]


class CampaignRecipientEstimationJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-recipient-estimation-job"],
        Field(title="CampaignRecipientEstimationJobEnum"),
    ] = "campaign-recipient-estimation-job"
    id: Annotated[
        str, Field(description="The ID of the campaign to perform recipient estimation")
    ]


class CampaignRecipientEstimationJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["campaign-recipient-estimation-job"],
        Field(title="CampaignRecipientEstimationJobEnum"),
    ] = "campaign-recipient-estimation-job"
    id: Annotated[
        str,
        Field(
            description="The ID of the campaign used for estimating recipients",
            examples=["01GMRWDSA0ARTAKE1SFX8JGXAY"],
        ),
    ]
    attributes: Annotated[
        CampaignRecipientEstimationJobResponseAttributes,
        Field(title="CampaignRecipientEstimationJobResponseAttributes"),
    ]
    links: Links


class CampaignRecipientEstimationResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["campaign-recipient-estimation"],
        Field(title="CampaignRecipientEstimationEnum"),
    ] = "campaign-recipient-estimation"
    id: Annotated[
        str,
        Field(
            description="The ID of the campaign for which to get the estimated number of recipients"
        ),
    ]
    attributes: Annotated[
        CampaignRecipientEstimationResponseAttributes,
        Field(title="CampaignRecipientEstimationResponseAttributes"),
    ]
    links: Links


class CampaignSendJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-send-job"], Field(title="CampaignSendJobEnum")
    ] = "campaign-send-job"
    id: Annotated[str, Field(description="The ID of the campaign to send")]


class CampaignSendJobPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignSendJobPartialUpdateQueryResource


class CampaignSendJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["campaign-send-job"], Field(title="CampaignSendJobEnum")
    ] = "campaign-send-job"
    id: Annotated[str, Field(description="The ID of the campaign to send")]
    attributes: Annotated[
        CampaignSendJobResponseAttributes,
        Field(title="CampaignSendJobResponseAttributes"),
    ]
    links: Links


class GetAudienceResponseCollection(KlaviyoModel):
    data: list[AudienceResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCampaignAudienceCampaignRelationshipResponse(KlaviyoModel):
    data: Annotated[
        CampaignResourceIdentifier, Field(title="CampaignResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignAudienceMessagesRelationshipsResponseCollection(KlaviyoModel):
    data: list[CampaignMessageResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCampaignAudiencesRelationshipsResponseCollection(KlaviyoModel):
    data: list[CampaignAudienceResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCampaignMessageAudienceRelationshipResponse(KlaviyoModel):
    data: Annotated[
        CampaignAudienceResourceIdentifier,
        Field(title="CampaignAudienceResourceIdentifier"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignMessageCampaignRelationshipResponse(
    GetCampaignAudienceCampaignRelationshipResponse
):
    pass


class GetCampaignMessageImageRelationshipResponse(KlaviyoModel):
    data: Annotated[ImageResourceIdentifier, Field(title="ImageResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignMessageTagsRelationshipsResponseCollection(KlaviyoModel):
    data: list[TagResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCampaignMessageTemplateRelationshipResponse(KlaviyoModel):
    data: Annotated[
        TemplateResourceIdentifier, Field(title="TemplateResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignMessageVariationsRelationshipsResponseCollection(KlaviyoModel):
    data: list[CampaignVariationResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCampaignMessagesRelationshipsResponseCollection(
    GetCampaignAudienceMessagesRelationshipsResponseCollection
):
    pass


class GetCampaignRecipientEstimationJobResponse(KlaviyoModel):
    data: CampaignRecipientEstimationJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignRecipientEstimationResponse(KlaviyoModel):
    data: CampaignRecipientEstimationResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignSendJobResponse(KlaviyoModel):
    data: CampaignSendJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignTagsRelationshipsResponseCollection(
    GetCampaignMessageTagsRelationshipsResponseCollection
):
    pass


class GetCampaignVariationImageRelationshipResponse(
    GetCampaignMessageImageRelationshipResponse
):
    pass


class GetCampaignVariationMessageRelationshipResponse(KlaviyoModel):
    data: Annotated[
        CampaignMessageResourceIdentifier,
        Field(title="CampaignMessageResourceIdentifier"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCampaignVariationTranslationRelationshipResponse(KlaviyoModel):
    data: Annotated[
        TranslationResourceIdentifier, Field(title="TranslationResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTagResponseCollection(KlaviyoModel):
    data: list[TagResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTemplateResponse(KlaviyoModel):
    data: Annotated[TemplateResponseResource, Field(title="GetTemplateResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTranslationResponse(KlaviyoModel):
    data: Annotated[
        TranslationResponseResource, Field(title="GetTranslationResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class ImageResponseResource(KlaviyoModel):
    type: Annotated[Literal["image"], Field(title="ImageEnum")] = "image"
    id: Annotated[str, Field(description="The ID of the image", examples=["7"])]
    attributes: Annotated[
        ImageResponseAttributes, Field(title="ImageResponseAttributes")
    ]
    links: Links


class MediaAssetReference(KlaviyoModel):
    static_asset_id: Annotated[
        str | None, Field(description="Reference to a static media asset.")
    ] = None
    dynamic_template: Annotated[
        str | None,
        Field(
            description="Dynamic template (e.g. Django tags) resolving to the media URL."
        ),
    ] = None
    thumbnail: Annotated[
        SlimImageReference | None,
        Field(description="Optional thumbnail image reference for video media."),
    ] = None


class MessageCloneQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: MessageCloneQueryResource


class MessageHierarchySmsItem(KlaviyoModel):
    message: Annotated[
        str,
        Field(
            description="The plain text SMS message content.",
            examples=["Check out our latest deals: https://example.com"],
        ),
    ]
    message_format: Annotated[
        Literal["SMS"],
        Field(
            description="The format of this message (always 'SMS' for SMS entries).",
            examples=["SMS"],
            title="MessageHierarchySmsItemMessageFormat",
        ),
    ] = "SMS"
    extra: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for SMS messages (e.g., should_use_same_content flag).",
            title="MessageHierarchySmsItemExtra",
        ),
    ] = None
    image: Annotated[
        StaticSMSImage | DynamicSMSImage | None | UnknownVariant,
        Field(
            description="Image reference for MMS messages. Mutually exclusive with media."
        ),
    ] = None
    media: Annotated[
        MediaAsset | MediaAssetReference | None | UnknownVariant,
        Field(
            description="Video media for MMS messages as either a hydrated MediaAsset or a reference-style payload. Mutually exclusive with image."
        ),
    ] = None


class MessageResponseRelationshipsCampaign(AudienceResponseRelationshipsCampaign):
    pass


class MessageResponseRelationshipsCampaignAudience(KlaviyoModel):
    data: Annotated[
        AudienceResponseResource | CampaignAudienceResourceIdentifier | None,
        Field(title="CampaignAudienceResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class MessageResponseRelationshipsCampaignVariations(KlaviyoModel):
    data: (
        list[VariationResponseResource | CampaignVariationResourceIdentifier] | None
    ) = None
    links: RelationshipLinks | None = None


class MessageResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        MessageResponseRelationshipsCampaign | None,
        Field(title="MessageResponseRelationshipsCampaign"),
    ] = None
    campaign_audience: Annotated[
        MessageResponseRelationshipsCampaignAudience | None,
        Field(
            alias="campaign-audience",
            title="MessageResponseRelationshipsCampaignAudience",
        ),
    ] = None
    campaign_variations: Annotated[
        MessageResponseRelationshipsCampaignVariations | None,
        Field(
            alias="campaign-variations",
            title="MessageResponseRelationshipsCampaignVariations",
        ),
    ] = None


class MessageTrackingOptions(KlaviyoModel):
    is_add_utm: bool | None = None
    is_tracking_clicks: bool | None = None
    is_tracking_opens: bool | None = None
    tracking_params: (
        list[
            Annotated[
                StaticMessageTrackingParam | DynamicMessageTrackingParam,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "dynamic", "static")]
        ]
        | None
    ) = None


class OmniCampaignResponseAttributes(KlaviyoModel):
    created_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when the campaign was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when the campaign was last updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    definition: Annotated[
        CampaignDefinition, Field(description="The campaign definition")
    ]


class OmniCampaignResponseRelationshipsCampaignAudiences(KlaviyoModel):
    data: list[AudienceResponseResource | CampaignAudienceResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class OmniCampaignResponseRelationshipsCampaignMessages(
    AudienceResponseRelationshipsCampaignMessages
):
    pass


class OmniCampaignResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResponseResource | TagResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class OmniCampaignResponseRelationships(KlaviyoModel):
    campaign_audiences: Annotated[
        OmniCampaignResponseRelationshipsCampaignAudiences | None,
        Field(
            alias="campaign-audiences",
            title="OmniCampaignResponseRelationshipsCampaignAudiences",
        ),
    ] = None
    campaign_messages: Annotated[
        OmniCampaignResponseRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="OmniCampaignResponseRelationshipsCampaignMessages",
        ),
    ] = None
    tags: Annotated[
        OmniCampaignResponseRelationshipsTags | None,
        Field(title="OmniCampaignResponseRelationshipsTags"),
    ] = None


class OmniCampaignResponseResource(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: Annotated[str, Field(description="The campaign ID")]
    attributes: Annotated[
        OmniCampaignResponseAttributes, Field(title="OmniCampaignResponseAttributes")
    ]
    relationships: Annotated[
        OmniCampaignResponseRelationships | None,
        Field(title="OmniCampaignResponseRelationships"),
    ] = None
    links: Links


class PatchAudienceResponseRelationshipsCampaign(AudienceResponseRelationshipsCampaign):
    pass


class PatchAudienceResponseRelationshipsCampaignMessages(
    AudienceResponseRelationshipsCampaignMessages
):
    pass


class PatchAudienceResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        PatchAudienceResponseRelationshipsCampaign | None,
        Field(title="PatchAudienceResponseRelationshipsCampaign"),
    ] = None
    campaign_messages: Annotated[
        PatchAudienceResponseRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="PatchAudienceResponseRelationshipsCampaignMessages",
        ),
    ] = None


class PatchAudienceResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-audience"], Field(title="CampaignAudienceEnum")
    ] = "campaign-audience"
    id: Annotated[
        str,
        Field(
            description="The ID of the audience",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PatchAudienceResponseAttributes, Field(title="PatchAudienceResponseAttributes")
    ]
    relationships: Annotated[
        PatchAudienceResponseRelationships | None,
        Field(title="PatchAudienceResponseRelationships"),
    ] = None
    links: Links


class PatchAudienceResponse(KlaviyoModel):
    data: Annotated[PatchAudienceResponseData, Field(title="PatchAudienceResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchMessageResponseRelationshipsCampaign(AudienceResponseRelationshipsCampaign):
    pass


class PatchMessageResponseRelationshipsCampaignAudience(
    MessageResponseRelationshipsCampaignAudience
):
    pass


class PatchMessageResponseRelationshipsCampaignVariations(
    MessageResponseRelationshipsCampaignVariations
):
    pass


class PatchMessageResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        PatchMessageResponseRelationshipsCampaign | None,
        Field(title="PatchMessageResponseRelationshipsCampaign"),
    ] = None
    campaign_audience: Annotated[
        PatchMessageResponseRelationshipsCampaignAudience | None,
        Field(
            alias="campaign-audience",
            title="PatchMessageResponseRelationshipsCampaignAudience",
        ),
    ] = None
    campaign_variations: Annotated[
        PatchMessageResponseRelationshipsCampaignVariations | None,
        Field(
            alias="campaign-variations",
            title="PatchMessageResponseRelationshipsCampaignVariations",
        ),
    ] = None


class PatchOmniCampaignResponseAttributes(OmniCampaignResponseAttributes):
    pass


class PatchOmniCampaignResponseRelationshipsCampaignAudiences(
    OmniCampaignResponseRelationshipsCampaignAudiences
):
    pass


class PatchOmniCampaignResponseRelationshipsCampaignMessages(
    AudienceResponseRelationshipsCampaignMessages
):
    pass


class PatchOmniCampaignResponseRelationshipsTags(OmniCampaignResponseRelationshipsTags):
    pass


class PatchOmniCampaignResponseRelationships(KlaviyoModel):
    campaign_audiences: Annotated[
        PatchOmniCampaignResponseRelationshipsCampaignAudiences | None,
        Field(
            alias="campaign-audiences",
            title="PatchOmniCampaignResponseRelationshipsCampaignAudiences",
        ),
    ] = None
    campaign_messages: Annotated[
        PatchOmniCampaignResponseRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="PatchOmniCampaignResponseRelationshipsCampaignMessages",
        ),
    ] = None
    tags: Annotated[
        PatchOmniCampaignResponseRelationshipsTags | None,
        Field(title="PatchOmniCampaignResponseRelationshipsTags"),
    ] = None


class PatchOmniCampaignResponseData(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: Annotated[str, Field(description="The campaign ID")]
    attributes: Annotated[
        PatchOmniCampaignResponseAttributes,
        Field(title="PatchOmniCampaignResponseAttributes"),
    ]
    relationships: Annotated[
        PatchOmniCampaignResponseRelationships | None,
        Field(title="PatchOmniCampaignResponseRelationships"),
    ] = None
    links: Links


class PatchOmniCampaignResponse(KlaviyoModel):
    data: Annotated[
        PatchOmniCampaignResponseData, Field(title="PatchOmniCampaignResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchVariationResponseRelationshipsCampaignMessage(
    VariationResponseRelationshipsCampaignMessage
):
    pass


class PatchVariationResponseRelationshipsTranslation(
    VariationResponseRelationshipsTranslation
):
    pass


class PatchVariationResponseRelationshipsImage(VariationResponseRelationshipsImage):
    pass


class PatchVariationResponseRelationships(KlaviyoModel):
    campaign_message: Annotated[
        PatchVariationResponseRelationshipsCampaignMessage | None,
        Field(
            alias="campaign-message",
            title="PatchVariationResponseRelationshipsCampaignMessage",
        ),
    ] = None
    translation: Annotated[
        PatchVariationResponseRelationshipsTranslation | None,
        Field(title="PatchVariationResponseRelationshipsTranslation"),
    ] = None
    image: Annotated[
        PatchVariationResponseRelationshipsImage | None,
        Field(title="PatchVariationResponseRelationshipsImage"),
    ] = None


class PostAudienceResponseRelationshipsCampaign(AudienceResponseRelationshipsCampaign):
    pass


class PostAudienceResponseRelationshipsCampaignMessages(
    AudienceResponseRelationshipsCampaignMessages
):
    pass


class PostAudienceResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        PostAudienceResponseRelationshipsCampaign | None,
        Field(title="PostAudienceResponseRelationshipsCampaign"),
    ] = None
    campaign_messages: Annotated[
        PostAudienceResponseRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="PostAudienceResponseRelationshipsCampaignMessages",
        ),
    ] = None


class PostAudienceResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-audience"], Field(title="CampaignAudienceEnum")
    ] = "campaign-audience"
    id: Annotated[
        str,
        Field(
            description="The ID of the audience",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PostAudienceResponseAttributes, Field(title="PostAudienceResponseAttributes")
    ]
    relationships: Annotated[
        PostAudienceResponseRelationships | None,
        Field(title="PostAudienceResponseRelationships"),
    ] = None
    links: Links


class PostAudienceResponse(KlaviyoModel):
    data: Annotated[PostAudienceResponseData, Field(title="PostAudienceResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCampaignMessageResponseAttributes(KlaviyoModel):
    label: Annotated[str, Field(description="The label or name on the message")]
    channel: Annotated[
        str, Field(description="The channel the message is to be sent on")
    ]
    content: Annotated[
        EmailContentSub | SMSContentSub | UnknownVariant,
        Field(
            description="Additional attributes relating to the content of the message"
        ),
    ]
    send_times: Annotated[
        list[SendTimeSub] | None,
        Field(
            description="The list of appropriate Send Time Sub-objects associated with the message"
        ),
    ] = None
    render_options: Annotated[
        RenderOptionsSub | None,
        Field(description="Additional options for rendering the message"),
    ] = None
    created_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when the message was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when the message was last updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCampaignMessageResponseRelationshipsCampaign(
    AudienceResponseRelationshipsCampaign
):
    pass


class PostCampaignMessageResponseRelationshipsTemplate(
    TranslationResponseRelationshipsTemplate
):
    pass


class PostCampaignMessageResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        PostCampaignMessageResponseRelationshipsCampaign | None,
        Field(title="PostCampaignMessageResponseRelationshipsCampaign"),
    ] = None
    template: Annotated[
        PostCampaignMessageResponseRelationshipsTemplate | None,
        Field(title="PostCampaignMessageResponseRelationshipsTemplate"),
    ] = None


class PostCampaignMessageResponseData(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str, Field(description="The message ID")]
    attributes: Annotated[
        PostCampaignMessageResponseAttributes,
        Field(title="PostCampaignMessageResponseAttributes"),
    ]
    relationships: Annotated[
        PostCampaignMessageResponseRelationships | None,
        Field(title="PostCampaignMessageResponseRelationships"),
    ] = None
    links: Links


class PostCampaignMessageResponse(KlaviyoModel):
    data: Annotated[
        PostCampaignMessageResponseData, Field(title="PostCampaignMessageResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCampaignMessageScheduleResponseRelationshipsCampaignMessage(
    VariationResponseRelationshipsCampaignMessage
):
    pass


class PostCampaignMessageScheduleResponseRelationships(KlaviyoModel):
    campaign_message: Annotated[
        PostCampaignMessageScheduleResponseRelationshipsCampaignMessage | None,
        Field(
            alias="campaign-message",
            title="PostCampaignMessageScheduleResponseRelationshipsCampaignMessage",
        ),
    ] = None


class PostCampaignMessageScheduleResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-message-schedule"], Field(title="CampaignMessageScheduleEnum")
    ] = "campaign-message-schedule"
    id: Annotated[
        str,
        Field(
            description="The ID of the scheduled campaign message",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PostCampaignMessageScheduleResponseAttributes,
        Field(title="PostCampaignMessageScheduleResponseAttributes"),
    ]
    relationships: Annotated[
        PostCampaignMessageScheduleResponseRelationships | None,
        Field(title="PostCampaignMessageScheduleResponseRelationships"),
    ] = None
    links: Links


class PostCampaignMessageScheduleResponse(KlaviyoModel):
    data: Annotated[
        PostCampaignMessageScheduleResponseData,
        Field(title="PostCampaignMessageScheduleResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCampaignRecipientEstimationJobResponse(KlaviyoModel):
    data: Annotated[
        PostCampaignRecipientEstimationJobResponseData,
        Field(title="PostCampaignRecipientEstimationJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCampaignSendJobResponse(KlaviyoModel):
    data: Annotated[
        PostCampaignSendJobResponseData, Field(title="PostCampaignSendJobResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostMessageResponseRelationshipsCampaign(AudienceResponseRelationshipsCampaign):
    pass


class PostMessageResponseRelationshipsCampaignAudience(
    MessageResponseRelationshipsCampaignAudience
):
    pass


class PostMessageResponseRelationshipsCampaignVariations(
    MessageResponseRelationshipsCampaignVariations
):
    pass


class PostMessageResponseRelationships(KlaviyoModel):
    campaign: Annotated[
        PostMessageResponseRelationshipsCampaign | None,
        Field(title="PostMessageResponseRelationshipsCampaign"),
    ] = None
    campaign_audience: Annotated[
        PostMessageResponseRelationshipsCampaignAudience | None,
        Field(
            alias="campaign-audience",
            title="PostMessageResponseRelationshipsCampaignAudience",
        ),
    ] = None
    campaign_variations: Annotated[
        PostMessageResponseRelationshipsCampaignVariations | None,
        Field(
            alias="campaign-variations",
            title="PostMessageResponseRelationshipsCampaignVariations",
        ),
    ] = None


class PostOmniCampaignResponseAttributes(OmniCampaignResponseAttributes):
    pass


class PostOmniCampaignResponseRelationshipsCampaignAudiences(
    OmniCampaignResponseRelationshipsCampaignAudiences
):
    pass


class PostOmniCampaignResponseRelationshipsCampaignMessages(
    AudienceResponseRelationshipsCampaignMessages
):
    pass


class PostOmniCampaignResponseRelationshipsTags(OmniCampaignResponseRelationshipsTags):
    pass


class PostOmniCampaignResponseRelationships(KlaviyoModel):
    campaign_audiences: Annotated[
        PostOmniCampaignResponseRelationshipsCampaignAudiences | None,
        Field(
            alias="campaign-audiences",
            title="PostOmniCampaignResponseRelationshipsCampaignAudiences",
        ),
    ] = None
    campaign_messages: Annotated[
        PostOmniCampaignResponseRelationshipsCampaignMessages | None,
        Field(
            alias="campaign-messages",
            title="PostOmniCampaignResponseRelationshipsCampaignMessages",
        ),
    ] = None
    tags: Annotated[
        PostOmniCampaignResponseRelationshipsTags | None,
        Field(title="PostOmniCampaignResponseRelationshipsTags"),
    ] = None


class PostOmniCampaignResponseData(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: Annotated[str, Field(description="The campaign ID")]
    attributes: Annotated[
        PostOmniCampaignResponseAttributes,
        Field(title="PostOmniCampaignResponseAttributes"),
    ]
    relationships: Annotated[
        PostOmniCampaignResponseRelationships | None,
        Field(title="PostOmniCampaignResponseRelationships"),
    ] = None
    links: Links


class PostOmniCampaignResponse(KlaviyoModel):
    data: Annotated[
        PostOmniCampaignResponseData, Field(title="PostOmniCampaignResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostVariationResponseRelationshipsCampaignMessage(
    VariationResponseRelationshipsCampaignMessage
):
    pass


class PostVariationResponseRelationshipsTranslation(
    VariationResponseRelationshipsTranslation
):
    pass


class PostVariationResponseRelationshipsImage(VariationResponseRelationshipsImage):
    pass


class PostVariationResponseRelationships(KlaviyoModel):
    campaign_message: Annotated[
        PostVariationResponseRelationshipsCampaignMessage | None,
        Field(
            alias="campaign-message",
            title="PostVariationResponseRelationshipsCampaignMessage",
        ),
    ] = None
    translation: Annotated[
        PostVariationResponseRelationshipsTranslation | None,
        Field(title="PostVariationResponseRelationshipsTranslation"),
    ] = None
    image: Annotated[
        PostVariationResponseRelationshipsImage | None,
        Field(title="PostVariationResponseRelationshipsImage"),
    ] = None


class RCSCard(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="Unique identifier for this card.",
            examples=["44214e8f-a2fb-43b1-a8e1-1170715ffcfa"],
        ),
    ]
    title: Annotated[
        str | None,
        Field(
            description="Optional title for the card. 200 characters is the rendered-length budget; the stored value may be longer because it is template-evaluated before it reaches the carrier.",
            examples=["Special Offer"],
        ),
    ] = None
    text: Annotated[
        str | None,
        Field(
            description="The text content/description of the card. 2000 characters is the rendered-length budget; the stored value may be longer because it is template-evaluated before it reaches the carrier.",
            examples=["Check out our new collection!"],
        ),
    ] = None
    extra: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional card-specific metadata (e.g., product info). Optional.",
            title="RCSCardExtra",
        ),
    ] = None
    image: Annotated[
        ImageAsset | SlimImageReference | None | UnknownVariant,
        Field(description="Optional image for this card."),
    ] = None
    video: Annotated[
        MediaAsset | MediaAssetReference | None | UnknownVariant,
        Field(
            description="Optional video for this card. May be a hydrated MediaAsset or a reference-style payload (e.g. static_asset_id), matching MMS ``MessageHierarchySmsItem.media`` behavior."
        ),
    ] = None
    buttons: Annotated[
        list[RCSSuggestion] | None,
        Field(description="Optional action buttons for this card. At most 4."),
    ] = None


class RCSRichContent(KlaviyoModel):
    cards: Annotated[
        list[RCSCard] | None,
        Field(description="List of cards in this rich content. At most 10."),
    ] = None
    suggestions: Annotated[
        list[RCSSuggestion] | None,
        Field(
            description="List of suggestion buttons for user interaction. At most 11."
        ),
    ] = None
    file: Annotated[
        MediaAssetReference | None,
        Field(description="Standalone media file for RCS messages without cards."),
    ] = None


class AudienceCloneQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: AudienceCloneQueryResource


class AudienceCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: AudienceCreateQueryResource


class AudienceUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: AudienceUpdateQueryResource


class CampaignCloneQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignCloneQueryResource


class CampaignMessageAssignTemplateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignMessageAssignTemplateQueryResource


class CampaignMessageScheduleQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignMessageScheduleQueryResource


class CampaignPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignPartialUpdateQueryResource


class CampaignRecipientEstimationJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignRecipientEstimationJobCreateQueryResource


class CampaignSendJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignSendJobCreateQueryResource


class GetImageResponse(KlaviyoModel):
    data: Annotated[ImageResponseResource, Field(title="GetImageResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class MessageDefinition(KlaviyoModel):
    name: Annotated[str | None, Field(description="The name of the message")] = None
    status: Annotated[
        MessageDefinitionStatus | None,
        Field(description="The status of the message", title="MessageDefinitionStatus"),
    ] = None
    tracking_options: Annotated[
        MessageTrackingOptions | None,
        Field(description="The tracking options for this message"),
    ] = None
    send_options: Annotated[
        MessageSendOptions | None,
        Field(description="The send options for this message"),
    ] = None
    ab_test: Annotated[
        ABTestSettings | None,
        Field(
            description="A/B test settings. Returned for any message that runs an experiment, but only writable on content tests: a message with more than one variation that is not a send-time test."
        ),
    ] = None


class MessageHierarchyRcsItem(KlaviyoModel):
    message: Annotated[
        str | None,
        Field(
            description="The plain text message content. Often empty for RCS when rich_content is used."
        ),
    ] = ""
    message_format: Annotated[
        Literal["RCS"],
        Field(
            description="The format of this message (always 'RCS' for RCS entries).",
            examples=["RCS"],
            title="MessageHierarchyRcsItemMessageFormat",
        ),
    ] = "RCS"
    rich_content: Annotated[
        RCSRichContent | None,
        Field(description="Rich content for RCS messages (cards, suggestions, etc.)."),
    ] = None
    extra: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for RCS messages. Legacy placement. This is typically used in rich_content.cards.extra.",
            title="MessageHierarchyRcsItemExtra",
        ),
    ] = None
    image: Annotated[
        SlimImageReference | None,
        Field(
            description="Legacy top-level image reference on the RCS hierarchy row (MySQL-backed). Prefer rich_content for RCS media going forward."
        ),
    ] = None


class MessagePartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        MessageDefinition | None, Field(description="The definition of this message")
    ] = None


class MessagePartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str | None, Field(description="The ID of the message")] = None
    attributes: Annotated[
        MessagePartialUpdateQueryAttributes,
        Field(title="MessagePartialUpdateQueryAttributes"),
    ]


class MessageResponseAttributes(KlaviyoModel):
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this message was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this message was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    definition: Annotated[
        MessageDefinition, Field(description="The definition of this message")
    ]


class MessageResponseResource(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str, Field(description="The ID of the message")]
    attributes: Annotated[
        MessageResponseAttributes, Field(title="MessageResponseAttributes")
    ]
    relationships: Annotated[
        MessageResponseRelationships | None, Field(title="MessageResponseRelationships")
    ] = None
    links: Links


class PatchMessageResponseAttributes(MessageResponseAttributes):
    pass


class PatchMessageResponseData(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str, Field(description="The ID of the message")]
    attributes: Annotated[
        PatchMessageResponseAttributes, Field(title="PatchMessageResponseAttributes")
    ]
    relationships: Annotated[
        PatchMessageResponseRelationships | None,
        Field(title="PatchMessageResponseRelationships"),
    ] = None
    links: Links


class PatchMessageResponse(KlaviyoModel):
    data: Annotated[PatchMessageResponseData, Field(title="PatchMessageResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostMessageResponseAttributes(MessageResponseAttributes):
    pass


class PostMessageResponseData(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    id: Annotated[str, Field(description="The ID of the message")]
    attributes: Annotated[
        PostMessageResponseAttributes, Field(title="PostMessageResponseAttributes")
    ]
    relationships: Annotated[
        PostMessageResponseRelationships | None,
        Field(title="PostMessageResponseRelationships"),
    ] = None
    links: Links


class PostMessageResponse(KlaviyoModel):
    data: Annotated[PostMessageResponseData, Field(title="PostMessageResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class SMSChannelDetails(KlaviyoModel):
    channel: Annotated[
        Literal["sms"], Field(examples=["sms"], title="SMSChannelDetailsChannel")
    ] = "sms"
    template_id: str | None = None
    cost: Annotated[float | None, Field(description="Not allowed on create.")] = None
    mms_static_image_asset_id: int | None = None
    mms_static_media_asset_id: str | None = None
    shorten_links: bool | None = None
    include_contact_card: bool | None = None
    body: str | None = ""
    add_org_prefix: bool | None = None
    add_info_link: bool | None = None
    add_opt_out_language: bool | None = None
    use_personalized_content: bool | None = None
    mms_dynamic_image_template: str | None = None
    text_message_type: Annotated[
        SMSChannelDetailsTextMessageType | None,
        Field(
            description="A sms message variation's text message type.\n\nValues match the Django OmniSMSTextMessageType (MESSAGE_FORMAT_*)\n    constants.",
            examples=["SMS"],
            title="SMSChannelDetailsTextMessageType",
        ),
    ] = "SMS"
    message_hierarchy: (
        list[
            MessageHierarchyRcsItem
            | MessageHierarchySmsItem
            | Annotated[UnknownVariant, KnownKinds("message_format", "RCS", "SMS")]
        ]
        | None
    ) = None


class VariationDefinition(KlaviyoModel):
    name: Annotated[str | None, Field(description="The name of the variation")] = None
    details: Annotated[
        EmailChannelDetails
        | SMSChannelDetails
        | PushChannelDetails
        | WhatsappChannelDetails
        | None
        | Annotated[
            UnknownVariant, KnownKinds("channel", "email", "push", "sms", "whatsapp")
        ],
        Field(
            description="The channel-specific content details for this variation. For SMS, `message_hierarchy` must contain exactly two items in this order: an RCS item (`message_format` `RCS`), then an SMS fallback item (`message_format` `SMS`). The RCS item needs non-blank `message` text, or `rich_content` with at least one card or a file."
        ),
    ] = None


class VariationInlineCreate(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        VariationDefinition, Field(description="The definition of this variation")
    ]


class VariationPartialUpdateQueryAttributes(VariationInlineCreate):
    pass


class VariationPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-variation"], Field(title="CampaignVariationEnum")
    ] = "campaign-variation"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the variation",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ] = None
    attributes: Annotated[
        VariationPartialUpdateQueryAttributes,
        Field(title="VariationPartialUpdateQueryAttributes"),
    ]


class VariationResponseAttributes(KlaviyoModel):
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this variation was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this variation was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    definition: Annotated[
        VariationDefinition, Field(description="The definition of this variation")
    ]


class VariationResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["campaign-variation"], Field(title="CampaignVariationEnum")
    ] = "campaign-variation"
    id: Annotated[
        str,
        Field(
            description="The ID of the variation",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        VariationResponseAttributes, Field(title="VariationResponseAttributes")
    ]
    relationships: Annotated[
        VariationResponseRelationships | None,
        Field(title="VariationResponseRelationships"),
    ] = None
    links: Links


class GetAudienceResponse(KlaviyoModel):
    data: AudienceResponseResource
    included: (
        list[
            Annotated[
                OmniCampaignResponseResource | MessageResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "campaign", "campaign-message")
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMessageResponseCollection(KlaviyoModel):
    data: list[MessageResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                OmniCampaignResponseResource | VariationResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "campaign", "campaign-variation")
            ]
        ]
        | None
    ) = None


class GetMessageResponse(KlaviyoModel):
    data: MessageResponseResource
    included: (
        list[
            Annotated[
                OmniCampaignResponseResource | VariationResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "campaign", "campaign-variation")
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetOmniCampaignResponseCollection(KlaviyoModel):
    data: list[OmniCampaignResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                TagResponseResource
                | MessageResponseResource
                | AudienceResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "campaign-audience", "campaign-message", "tag"),
            ]
        ]
        | None
    ) = None


class GetOmniCampaignResponse(KlaviyoModel):
    data: OmniCampaignResponseResource
    included: (
        list[
            Annotated[
                TagResponseResource
                | MessageResponseResource
                | AudienceResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "campaign-audience", "campaign-message", "tag"),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetVariationResponseCollection(KlaviyoModel):
    data: list[VariationResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetVariationResponse(KlaviyoModel):
    data: VariationResponseResource
    included: (
        list[
            Annotated[
                ImageResponseResource
                | MessageResponseResource
                | TranslationResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "campaign-message", "image", "translation"),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class MessageCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        MessageDefinition, Field(description="The definition of this message")
    ]
    variations: Annotated[
        list[VariationInlineCreate] | None,
        Field(description="The variations for this message"),
    ] = None


class MessageCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")] = (
        "campaign-message"
    )
    attributes: Annotated[
        MessageCreateQueryAttributes, Field(title="MessageCreateQueryAttributes")
    ]
    relationships: Annotated[
        MessageCreateQueryRelationships, Field(title="MessageCreateQueryRelationships")
    ]


class MessageInlineCreate(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    audience_temporary_id: Annotated[
        str,
        Field(
            description="Must match a temporary_id in the attributes.audiences array."
        ),
    ]
    name: Annotated[str | None, Field(description="Message display name")] = None
    is_add_utm: Annotated[
        bool | None,
        Field(description="Whether to add UTM parameters to links in this message"),
    ] = None
    tracking_params: Annotated[
        list[
            Annotated[
                StaticMessageTrackingParam | DynamicMessageTrackingParam,
                Field(discriminator="type"),
            ]
        ]
        | None,
        Field(
            description="Custom UTM tracking parameters for this message. Each entry is a static or dynamic parameter. Requires at least one variation."
        ),
    ] = None
    throttling_type: Annotated[
        MessageInlineCreateThrottlingType | None,
        Field(
            description="Smart sending throttling configuration for this message",
            title="MessageInlineCreateThrottlingType",
        ),
    ] = None
    variations: Annotated[
        list[VariationInlineCreate] | None,
        Field(
            description="Inline variations for this message. If omitted, the message has no variation; add one with the create campaign variation endpoint."
        ),
    ] = None


class MessagePartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: MessagePartialUpdateQueryResource


class PatchVariationResponseAttributes(VariationResponseAttributes):
    pass


class PatchVariationResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-variation"], Field(title="CampaignVariationEnum")
    ] = "campaign-variation"
    id: Annotated[
        str,
        Field(
            description="The ID of the variation",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PatchVariationResponseAttributes,
        Field(title="PatchVariationResponseAttributes"),
    ]
    relationships: Annotated[
        PatchVariationResponseRelationships | None,
        Field(title="PatchVariationResponseRelationships"),
    ] = None
    links: Links


class PatchVariationResponse(KlaviyoModel):
    data: Annotated[
        PatchVariationResponseData, Field(title="PatchVariationResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostVariationResponseAttributes(VariationResponseAttributes):
    pass


class PostVariationResponseData(KlaviyoModel):
    type: Annotated[
        Literal["campaign-variation"], Field(title="CampaignVariationEnum")
    ] = "campaign-variation"
    id: Annotated[
        str,
        Field(
            description="The ID of the variation",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PostVariationResponseAttributes, Field(title="PostVariationResponseAttributes")
    ]
    relationships: Annotated[
        PostVariationResponseRelationships | None,
        Field(title="PostVariationResponseRelationships"),
    ] = None
    links: Links


class PostVariationResponse(KlaviyoModel):
    data: Annotated[PostVariationResponseData, Field(title="PostVariationResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class VariationCreateQueryAttributes(VariationInlineCreate):
    pass


class VariationCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["campaign-variation"], Field(title="CampaignVariationEnum")
    ] = "campaign-variation"
    attributes: Annotated[
        VariationCreateQueryAttributes, Field(title="VariationCreateQueryAttributes")
    ]
    relationships: Annotated[
        VariationCreateQueryRelationships,
        Field(title="VariationCreateQueryRelationships"),
    ]


class VariationPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: VariationPartialUpdateQueryResource


class CampaignCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        CampaignDefinition,
        Field(
            description="The campaign name, builder, display settings, and default send settings. Audiences and messages go in the top-level audiences and messages arrays."
        ),
    ]
    messages: Annotated[
        list[MessageInlineCreate] | None,
        Field(
            description="Messages to create on this campaign. Each references an audience via audience_temporary_id."
        ),
    ] = None
    audiences: Annotated[
        list[AudienceInlineCreate] | None,
        Field(
            description="Audiences to create on this campaign. Maximum of 10. At least one is required. Audience names must be unique. An audience with no name gets a default name. Messages reference an audience via audience_temporary_id."
        ),
    ] = None


class CampaignCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    attributes: Annotated[
        CampaignCreateQueryAttributes, Field(title="CampaignCreateQueryAttributes")
    ]
    relationships: Annotated[
        CampaignCreateQueryRelationships | None,
        Field(title="CampaignCreateQueryRelationships"),
    ] = None


class MessageCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: MessageCreateQueryResource


class VariationCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: VariationCreateQueryResource


class CampaignCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CampaignCreateQueryResource
