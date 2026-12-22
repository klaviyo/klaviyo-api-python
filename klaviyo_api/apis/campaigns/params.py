# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class AssignTemplateToCampaignMessageRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    template: Required[str]


class CancelCampaignSendAttributes(TypedDict, total=False):
    action: Required[Literal["cancel", "revert"]]


class CloneCampaignAttributes(TypedDict, total=False):
    name: str | None


class CloneCampaignAudienceAttributes(TypedDict, total=False):
    id: Required[str]
    name: str | None


class CloneCampaignAudienceRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    campaign: str


class CloneCampaignMessageAttributes(TypedDict, total=False):
    id: Required[str]
    name: str | None


CloneCampaignMessageRelationships = TypedDict(
    "CloneCampaignMessageRelationships",
    {"campaign-audience": "Required[str]"},
    total=False,
)


class SendSettingsParam(TypedDict, total=False):
    send_timezone: str | None
    send_strategy: (
        Literal[
            "content_variation",
            "content_variation_local_timezone",
            "personalized_send_time_optimization",
            "send_time_optimization",
            "simple",
            "throttled",
            "timezone",
            "variation",
            "variation_per_second_throttled",
            "variation_send_time",
        ]
        | None
    )
    send_passed_rltz_immediately: bool | None
    exit_condition_enabled: bool | None
    exit_condition_conversion_metric_id: str | None


class CampaignDefinitionParam(TypedDict, total=False):
    name: str | None
    builder: str | None
    archived: bool | None
    color: str | None
    description: str | None
    send_settings: SendSettingsParam | None


class StaticMessageTrackingParamParam(TypedDict, total=False):
    type: Literal["static"]
    name: Required[str]
    value: Required[str]


class DynamicMessageTrackingParamParam(TypedDict, total=False):
    type: Literal["dynamic"]
    name: Required[str]
    value: Required[str]


class EmailChannelDetailsParam(TypedDict, total=False):
    channel: Literal["email"]
    template_id: str | None
    from_label: str
    from_email: str
    reply_to_email: str
    cc_email: str
    bcc_email: str
    subject: str
    preview_text: str


class ImageAssetParam(TypedDict, total=False):
    id: Required[int]
    file_path: Required[str]
    name: Required[str]
    format: Required[Literal["gif", "jpeg", "jpg", "png", "webp"]]
    file_size: Required[int]
    updated: Required[str | datetime]
    origin: (
        Literal[
            "ADOPTION_SMS_FORM_FROM_EMAIL_FORM",
            "ADOPTION_SMS_MULTI_STEP_FORM_FROM_EMAIL_FORM",
            "AI",
            "API",
            "APPLICATION",
            "CLONED",
            "COMPOSER",
            "COMPOSER_AI_EDITED",
            "COMPOSER_AI_GENERATED",
            "COMPOSER_USED_IN_KLAVIYO_OBJECT",
            "COMPOSER_USER_UPLOADED",
            "COMPOSER_WEB_SCRAPED",
            "HELPDESK_ATTACHMENT",
            "INTEGRATION",
            "KLAVIYO",
            "KVYO_GROW",
            "LIBRARY",
            "MARKETING_AGENT",
            "SANDBOX",
            "SOCIAL_INSTAGRAM",
            "SOCIAL_INSTAGRAM_OVERLAID",
            "UI",
            "WEB_SCRAPE",
        ]
        | None
    )
    url: Required[str]
    image_type: Required[Literal["dynamic", "static"]]
    l10n_key: str | None


class SlimImageReferenceParam(TypedDict, total=False):
    static_image_asset_id: int | None
    dynamic_image_template: str | None
    rendered_asset_url: str | None


class MediaAssetParam(TypedDict, total=False):
    id: Required[str]
    company_id: Required[str]
    url: Required[str]
    media_type: str
    name: Required[str]
    file_size: Required[int]
    thumbnail_url: str | None
    l10n_key: str | None


class MediaAssetReferenceParam(TypedDict, total=False):
    static_asset_id: str | None
    dynamic_template: str | None
    thumbnail: SlimImageReferenceParam | None


class RCSSuggestionParam(TypedDict, total=False):
    id: Required[str]
    text: Required[str]
    type: Required[Literal["OPEN_URL", "REPLY"]]
    url: str | None
    open_mode: Literal["BROWSER", "WEBVIEW_FULL", "WEBVIEW_HALF", "WEBVIEW_TALL"] | None


class RCSCardParam(TypedDict, total=False):
    id: Required[str]
    title: str | None
    text: str | None
    extra: Mapping[str, Any] | None
    image: ImageAssetParam | SlimImageReferenceParam | None
    video: MediaAssetParam | MediaAssetReferenceParam | None
    buttons: Sequence[RCSSuggestionParam] | None


class RCSRichContentParam(TypedDict, total=False):
    cards: Sequence[RCSCardParam] | None
    suggestions: Sequence[RCSSuggestionParam] | None
    file: MediaAssetReferenceParam | None


class MessageHierarchyRcsItemParam(TypedDict, total=False):
    message: str
    message_format: Literal["RCS"]
    rich_content: RCSRichContentParam | None
    extra: Mapping[str, Any] | None
    image: SlimImageReferenceParam | None


class StaticSMSImageParam(TypedDict, total=False):
    dynamic: Literal[False] | None
    static_image_asset_id: Required[int]


class DynamicSMSImageParam(TypedDict, total=False):
    dynamic: Literal[True]
    dynamic_image_template: Required[str]


class MessageHierarchySmsItemParam(TypedDict, total=False):
    message: Required[str]
    message_format: Literal["SMS"]
    extra: Mapping[str, Any] | None
    image: StaticSMSImageParam | DynamicSMSImageParam | None
    media: MediaAssetParam | MediaAssetReferenceParam | None


class SMSChannelDetailsParam(TypedDict, total=False):
    channel: Literal["sms"]
    template_id: str | None
    cost: float | None
    mms_static_image_asset_id: int | None
    mms_static_media_asset_id: str | None
    shorten_links: bool | None
    include_contact_card: bool | None
    body: str
    add_org_prefix: bool | None
    add_info_link: bool | None
    add_opt_out_language: bool | None
    use_personalized_content: bool | None
    mms_dynamic_image_template: str | None
    text_message_type: Literal["MMS", "RCS", "SMS"]
    message_hierarchy: (
        Sequence[MessageHierarchyRcsItemParam | MessageHierarchySmsItemParam] | None
    )


class PushActionButtonV0Param(TypedDict, total=False):
    label: Required[str]
    action_type: Required[Literal["deep_link", "dismiss", "open_app", "open_url"]]
    url: str | None
    icon: str | None
    custom_action_id: str | None
    ios_deep_link: str | None
    android_deep_link: str | None


class PushCarouselCardV0Param(TypedDict, total=False):
    image_asset_id: Required[str]
    action_type: Required[Literal["deep_link", "dismiss", "open_app", "open_url"]]
    title: str | None
    description: str | None
    url: str | None
    ios_deep_link: str | None
    android_deep_link: str | None


class PushChannelDetailsParam(TypedDict, total=False):
    channel: Literal["push"]
    title: str
    body: str
    badge: bool
    badge_config: Literal["increment-one", "set-count", "set-property"]
    badge_value: str
    sound_file_name: str
    static_asset_id: int | None
    static_media_asset_id: str | None
    sound: bool
    open_action: int
    dynamic_media_template: str
    kv_pairs: Mapping[str, Any] | None
    push_type: Literal["silent", "standard"]
    ios_deep_link: str | None
    android_deep_link: str | None
    web_url: str | None
    content_available: bool | None
    send_to_inbox: bool | None
    inbox_ttl_seconds: int | None
    mutable_content: bool | None
    video_asset_id: str | None
    action_buttons: Sequence[PushActionButtonV0Param] | None
    carousel_cards: Sequence[PushCarouselCardV0Param] | None
    fallback_title: str | None
    fallback_body: str | None
    push_platform_target: int | None
    send_to_primary: bool | None


class WhatsappChannelDetailsParam(TypedDict, total=False):
    channel: Literal["whatsapp"]
    template_id: str | None
    shorten_links: bool


class VariationDefinitionParam(TypedDict, total=False):
    name: str | None
    details: (
        EmailChannelDetailsParam
        | SMSChannelDetailsParam
        | PushChannelDetailsParam
        | WhatsappChannelDetailsParam
        | None
    )


class VariationInlineCreateParam(TypedDict, total=False):
    definition: Required[VariationDefinitionParam]


class MessageInlineCreateParam(TypedDict, total=False):
    audience_temporary_id: Required[str]
    name: str | None
    is_add_utm: bool | None
    tracking_params: (
        Sequence[StaticMessageTrackingParamParam | DynamicMessageTrackingParamParam]
        | None
    )
    throttling_type: (
        Literal["FOR_CAMPAIGNS", "FOR_CAMPAIGNS_AND_FLOWS", "FOR_FLOWS", "NONE"] | None
    )
    variations: Sequence[VariationInlineCreateParam] | None


class AudienceInlineCreateParam(TypedDict, total=False):
    temporary_id: Required[str]
    name: str | None
    included: list[str] | tuple[str, ...] | None
    excluded: list[str] | tuple[str, ...] | None


class CreateCampaignAttributes(TypedDict, total=False):
    definition: Required[CampaignDefinitionParam]
    messages: Sequence[MessageInlineCreateParam] | None
    audiences: Sequence[AudienceInlineCreateParam] | None


CreateCampaignRelationships = TypedDict(
    "CreateCampaignRelationships",
    {
        "campaign-audiences": "list[str] | tuple[str, ...]",
        "campaign-messages": "list[str] | tuple[str, ...]",
        "tags": "list[str] | tuple[str, ...]",
    },
    total=False,
)


class AudienceDefinitionParam(TypedDict, total=False):
    name: str | None
    included: list[str] | tuple[str, ...] | None
    excluded: list[str] | tuple[str, ...] | None
    priority: int | None


class CreateCampaignAudienceAttributes(TypedDict, total=False):
    definition: Required[AudienceDefinitionParam]


CreateCampaignAudienceRelationships = TypedDict(
    "CreateCampaignAudienceRelationships",
    {"campaign": "Required[str]", "campaign-messages": "list[str] | tuple[str, ...]"},
    total=False,
)


class MessageTrackingOptionsParam(TypedDict, total=False):
    is_add_utm: bool | None
    is_tracking_clicks: bool | None
    is_tracking_opens: bool | None
    tracking_params: (
        Sequence[StaticMessageTrackingParamParam | DynamicMessageTrackingParamParam]
        | None
    )


class MessageSendOptionsParam(TypedDict, total=False):
    send_time: str | datetime | None
    send_times: Mapping[str, Any] | None
    send_strategy: (
        Literal[
            "ab_send_time_test",
            "content_variation",
            "content_variation_local_timezone",
            "local_timezone",
            "personalized_send_time_optimization",
            "send_time_optimization",
            "static",
            "throttled",
            "variation_per_second_throttled",
        ]
        | None
    )
    recipient_percentage: int | None
    throttling_type: (
        Literal[
            "none",
            "throttle-for-campaigns",
            "throttle-for-campaigns-and-flows",
            "throttle-for-flows",
        ]
        | None
    )
    throttle_unit: Literal["hour", "minute"] | None
    throttle_interval: int | None
    is_ignoring_unsubscribes: bool | None


class ABTestSettingsParam(TypedDict, total=False):
    winner_metric: (
        Literal["clicks_unique", "opens_unique", "placed_orders_unique"] | None
    )
    winner_percentage: int | None
    winner_wait_hours: int | None


class MessageDefinitionParam(TypedDict, total=False):
    name: str | None
    status: Literal["cancelled", "draft", "scheduled", "sending", "sent"] | None
    tracking_options: MessageTrackingOptionsParam | None
    send_options: MessageSendOptionsParam | None
    ab_test: ABTestSettingsParam | None


class CreateCampaignMessageAttributes(TypedDict, total=False):
    definition: Required[MessageDefinitionParam]
    variations: Sequence[VariationInlineCreateParam] | None


CreateCampaignMessageRelationships = TypedDict(
    "CreateCampaignMessageRelationships",
    {"campaign": "Required[str]", "campaign-audience": "Required[str]"},
    total=False,
)


class CreateCampaignVariationAttributes(TypedDict, total=False):
    definition: Required[VariationDefinitionParam]


CreateCampaignVariationRelationships = TypedDict(
    "CreateCampaignVariationRelationships",
    {"campaign-message": "Required[str]"},
    total=False,
)


class ThrottledOptionsParam(TypedDict, total=False):
    throttling_percentage: Required[int]
    throttle_unit: Literal["hour", "minute"]
    throttle_interval: int | None


class TimezoneOptionsParam(TypedDict, total=False):
    send_past_timezones_tomorrow: bool | None


class ScheduleCampaignMessageAttributes(TypedDict, total=False):
    send_time: str | datetime | None
    send_date: str | date | None
    strategy: Required[
        Literal["local_timezone", "smart_send_time", "static", "throttled"]
    ]
    throttled_options: ThrottledOptionsParam | None
    timezone_options: TimezoneOptionsParam | None


ScheduleCampaignMessageRelationships = TypedDict(
    "ScheduleCampaignMessageRelationships",
    {"campaign-message": "Required[str]"},
    total=False,
)


class UpdateCampaignAttributes(TypedDict, total=False):
    definition: Required[CampaignDefinitionParam]


class UpdateCampaignAudienceAttributes(TypedDict, total=False):
    definition: AudienceDefinitionParam | None


class UpdateCampaignMessageAttributes(TypedDict, total=False):
    definition: MessageDefinitionParam | None


class UpdateCampaignMessageScheduleAttributes(TypedDict, total=False):
    action: Required[Literal["cancel", "revert"]]


class UpdateCampaignVariationAttributes(TypedDict, total=False):
    definition: Required[VariationDefinitionParam]
