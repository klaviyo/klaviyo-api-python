from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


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


class BlockDisplayOptionsShowOn(OpenStrEnum):
    """
    Show on.
    """

    all = "all"
    desktop = "desktop"
    mobile = "mobile"


class ButtonBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="ButtonBlockV0ContentType")]
    type: Annotated[Literal["button"], Field(title="ButtonBlockV0Type")]
    data: Annotated[Any | None, Field(...)]


class CampaignVariationEnum(RootModel[Literal["campaign-variation"]]):
    root: Annotated[Literal["campaign-variation"], Field(title="CampaignVariationEnum")]


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class ConsentPageEnum(RootModel[Literal["consent-page"]]):
    root: Annotated[Literal["consent-page"], Field(title="ConsentPageEnum")]


class ContentRepeatV0(KlaviyoModel):
    repeat_for: str
    item_alias: str


class CouponBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="CouponBlockV0ContentType")]
    type: Annotated[Literal["coupon"], Field(title="CouponBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class DropShadowBlockV0(KlaviyoModel):
    content_type: Annotated[
        Literal["block"], Field(title="DropShadowBlockV0ContentType")
    ]
    type: Annotated[Literal["drop_shadow"], Field(title="DropShadowBlockV0Type")]
    data: Annotated[Any | None, Field(...)]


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


class EmailMessageContent(KlaviyoModel):
    subject: str
    preview_text: str
    from_email: str
    from_label: str
    reply_to_email: str | None = None
    cc_email: str | None = None
    bcc_email: str | None = None


class FlowMessageEnum(RootModel[Literal["flow-message"]]):
    root: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")]


class FlowActionResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")]
    id: str


class CampaignVariationResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["campaign-variation"], Field(title="CampaignVariationEnum")
    ] = "campaign-variation"
    id: str


class FlowMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")] = (
        "flow-message"
    )
    id: str


class TranslationRetrieveResponseChannel(OpenStrEnum):
    """
    The channel for this translation
    """

    email = "email"
    mobile_push = "mobile_push"
    smartling = "smartling"
    sms = "sms"
    web = "web"
    whatsapp = "whatsapp"


class GetTranslationRetrieveResponseAttributes(KlaviyoModel):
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
        TranslationRetrieveResponseChannel,
        Field(
            description="The channel for this translation",
            title="TranslationRetrieveResponseChannel",
        ),
    ]
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for this translation",
            title="TranslationRetrieveResponseMetadata",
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
    values: Annotated[
        list[dict[str, Any]] | None,
        Field(
            description="The translation values for this resource. Each entry contains the value block ID, its source text, and a map of target locale codes to translated strings. Only returned when requested via additional-fields[translation]=values."
        ),
    ] = None


class HeaderBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="HeaderBlockV0ContentType")]
    type: Annotated[Literal["header"], Field(title="HeaderBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class HorizontalRuleBlockV0(KlaviyoModel):
    content_type: Annotated[
        Literal["block"], Field(title="HorizontalRuleBlockV0ContentType")
    ]
    type: Annotated[
        Literal["horizontal_rule"], Field(title="HorizontalRuleBlockV0Type")
    ]
    data: Annotated[Any | None, Field(...)]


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


class ImageBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="ImageBlockV0ContentType")]
    type: Annotated[Literal["image"], Field(title="ImageBlockV0Type")]
    data: Annotated[Any | None, Field(...)]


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


class Links(KlaviyoModel):
    self: str


class PatchTranslationRetrieveResponseAttributes(KlaviyoModel):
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
        TranslationRetrieveResponseChannel,
        Field(
            description="The channel for this translation",
            title="PatchTranslationRetrieveResponseChannel",
        ),
    ]
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for this translation",
            title="PatchTranslationRetrieveResponseMetadata",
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
    values: Annotated[
        list[dict[str, Any]] | None,
        Field(
            description="The translation values for this resource. Each entry contains the value block ID, its source text, and a map of target locale codes to translated strings. Only returned when requested via additional-fields[translation]=values."
        ),
    ] = None


class ConsentPageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["consent-page"], Field(title="ConsentPageEnum")] = (
        "consent-page"
    )
    id: str


class PostTranslationRetrieveResponseAttributes(KlaviyoModel):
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
        TranslationRetrieveResponseChannel,
        Field(
            description="The channel for this translation",
            title="PostTranslationRetrieveResponseChannel",
        ),
    ]
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for this translation",
            title="PostTranslationRetrieveResponseMetadata",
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
    values: Annotated[
        list[dict[str, Any]] | None,
        Field(
            description="The translation values for this resource. Each entry contains the value block ID, its source text, and a map of target locale codes to translated strings. Only returned when requested via additional-fields[translation]=values."
        ),
    ] = None


class ProductBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="ProductBlockV0ContentType")]
    type: Annotated[Literal["product"], Field(title="ProductBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class PushActionButtonDefinition(KlaviyoModel):
    label: Annotated[str, Field(description="The button label (max 40 characters)")]
    action_type: Annotated[
        str,
        Field(description="The action type: open_app, deep_link, open_url, or dismiss"),
    ]
    position: Annotated[
        int | None,
        Field(
            description="The display order of the button (0-indexed). If omitted, inferred from the button's order in the list."
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL for deep_link or open_url action types (max 2048 characters). Used as a fallback on platforms without a more specific ios_deep_link or android_deep_link."
        ),
    ] = None
    ios_deep_link: Annotated[
        str | None,
        Field(
            description="iOS-specific URL for deep_link or open_url action types (max 2048 characters). Overrides url on iOS."
        ),
    ] = None
    android_deep_link: Annotated[
        str | None,
        Field(
            description="Android-specific URL for deep_link or open_url action types (max 2048 characters). Overrides url on Android."
        ),
    ] = None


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


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class ReviewBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="ReviewBlockV0ContentType")]
    type: Annotated[Literal["review"], Field(title="ReviewBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class SMSChannelDetailsTextMessageType(OpenStrEnum):
    """
    A sms message variation's text message type.

    Values match the Django OmniSMSTextMessageType (MESSAGE_FORMAT_*)
        constants.
    """

    mms = "MMS"
    rcs = "RCS"
    sms = "SMS"


class SMSMessageContent(KlaviyoModel):
    body: str
    media_url: str | None = None


class SectionV0(KlaviyoModel):
    content_type: Annotated[Literal["section"], Field(title="SectionV0ContentType")]
    type: Annotated[Literal["section"], Field(title="SectionV0Type")]
    data: Any | None = None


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


class SocialBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="SocialBlockV0ContentType")]
    type: Annotated[Literal["social"], Field(title="SocialBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class SpacerBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="SpacerBlockV0ContentType")]
    type: Annotated[Literal["spacer"], Field(title="SpacerBlockV0Type")]
    data: Annotated[Any | None, Field(...)]


class SplitBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="SplitBlockV0ContentType")]
    type: Annotated[Literal["split"], Field(title="SplitBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class StaticSMSImage(KlaviyoModel):
    dynamic: Literal[False] | None = False
    static_image_asset_id: Annotated[
        int, Field(description="The ID of the static image asset to include.")
    ]


class TableBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="TableBlockV0ContentType")]
    type: Annotated[Literal["table"], Field(title="TableBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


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


class TemplateUniversalContentEnum(RootModel[Literal["template-universal-content"]]):
    root: Annotated[
        Literal["template-universal-content"],
        Field(title="TemplateUniversalContentEnum"),
    ]


class TextBlockStylesV0BlockBorderStyle(OpenStrEnum):
    """
    Border style.
    """

    dashed = "dashed"
    dotted = "dotted"
    groove = "groove"
    inset = "inset"
    none_ = "none"
    outset = "outset"
    ridge = "ridge"
    solid = "solid"


class TextBlockStylesV0FontStyle(OpenStrEnum):
    """
    Font style.
    """

    italic = "italic"
    normal = "normal"


class TextBlockStylesV0TextAlign(OpenStrEnum):
    """
    Text Alignment.
    """

    center = "center"
    left = "left"
    right = "right"


class TextBlockStylesV0TextTableLayout(OpenStrEnum):
    """
    Text table layout.
    """

    auto = "auto"
    fixed = "fixed"
    inherit = "inherit"
    initial = "initial"


class TextBlockStylesV0(KlaviyoModel):
    background_color: str | None = None
    block_background_color: str | None = None
    block_border_color: str | None = None
    block_border_style: Annotated[
        TextBlockStylesV0BlockBorderStyle | None,
        Field(description="Border style.", title="TextBlockStylesV0BlockBorderStyle"),
    ] = None
    block_border_width: int | None = None
    block_padding_bottom: int | None = None
    block_padding_left: int | None = None
    block_padding_right: int | None = None
    block_padding_top: int | None = None
    color: str | None = None
    extra_css_class: str | None = None
    font_family: str | None = None
    font_size: int | None = None
    font_style: Annotated[
        TextBlockStylesV0FontStyle | None,
        Field(description="Font style.", title="TextBlockStylesV0FontStyle"),
    ] = None
    font_weight: str | None = None
    inner_padding_bottom: int | None = None
    inner_padding_left: int | None = None
    inner_padding_right: int | None = None
    inner_padding_top: int | None = None
    letter_spacing: int | None = None
    line_height: float | None = None
    mobile_stretch_content: bool | None = None
    text_align: Annotated[
        TextBlockStylesV0TextAlign | None,
        Field(description="Text Alignment.", title="TextBlockStylesV0TextAlign"),
    ] = None
    text_decoration: str | None = None
    text_table_layout: Annotated[
        TextBlockStylesV0TextTableLayout | None,
        Field(
            description="Text table layout.", title="TextBlockStylesV0TextTableLayout"
        ),
    ] = None


class TranslationCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    source_locale: Annotated[
        str,
        Field(description="The source locale for this translation", examples=["en"]),
    ]
    target_locales: Annotated[
        list[str], Field(description="The target locales for this translation")
    ]
    fallback_locale: Annotated[
        str,
        Field(
            description="The fallback locale for this translation. Must be the source locale or one of the target locales.",
            examples=["en"],
        ),
    ]
    channel: Annotated[
        TranslationRetrieveResponseChannel,
        Field(
            description="The channel for this translation",
            title="TranslationCreateQueryChannel",
        ),
    ]


class TranslationCreateQueryRelationshipsCampaignVariation(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CampaignVariationResourceIdentifier,
        Field(title="CampaignVariationResourceIdentifier"),
    ]


class TranslationCreateQueryRelationshipsFlowMessage(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        FlowMessageResourceIdentifier, Field(title="FlowMessageResourceIdentifier")
    ]


class TemplateResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["template"], Field(title="TemplateEnum")] = "template"
    id: str


class TranslationCreateQueryRelationshipsTemplate(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        TemplateResourceIdentifier, Field(title="TemplateResourceIdentifier")
    ]


class TemplateUniversalContentResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["template-universal-content"],
        Field(title="TemplateUniversalContentEnum"),
    ] = "template-universal-content"
    id: str


class TranslationCreateQueryRelationshipsTemplateUniversalContent(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        TemplateUniversalContentResourceIdentifier,
        Field(title="TemplateUniversalContentResourceIdentifier"),
    ]


class TranslationCreateQueryRelationshipsConsentPage(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        ConsentPageResourceIdentifier, Field(title="ConsentPageResourceIdentifier")
    ]


class TranslationCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    campaign_variation: Annotated[
        TranslationCreateQueryRelationshipsCampaignVariation | None,
        Field(
            alias="campaign-variation",
            title="TranslationCreateQueryRelationshipsCampaignVariation",
        ),
    ] = None
    flow_message: Annotated[
        TranslationCreateQueryRelationshipsFlowMessage | None,
        Field(
            alias="flow-message", title="TranslationCreateQueryRelationshipsFlowMessage"
        ),
    ] = None
    template: Annotated[
        TranslationCreateQueryRelationshipsTemplate | None,
        Field(title="TranslationCreateQueryRelationshipsTemplate"),
    ] = None
    template_universal_content: Annotated[
        TranslationCreateQueryRelationshipsTemplateUniversalContent | None,
        Field(
            alias="template-universal-content",
            title="TranslationCreateQueryRelationshipsTemplateUniversalContent",
        ),
    ] = None
    consent_page: Annotated[
        TranslationCreateQueryRelationshipsConsentPage | None,
        Field(
            alias="consent-page", title="TranslationCreateQueryRelationshipsConsentPage"
        ),
    ] = None


class TranslationListResponseAttributes(KlaviyoModel):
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
        TranslationRetrieveResponseChannel,
        Field(
            description="The channel for this translation",
            title="TranslationListResponseChannel",
        ),
    ]
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for this translation",
            title="TranslationListResponseMetadata",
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


class TranslationListResponseRelationshipsCampaignVariation(KlaviyoModel):
    data: Annotated[
        VariationResponseResource | CampaignVariationResourceIdentifier | None,
        Field(title="CampaignVariationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationListResponseRelationshipsFlowMessage(KlaviyoModel):
    data: Annotated[
        FlowMessageResponseResource | FlowMessageResourceIdentifier | None,
        Field(title="FlowMessageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationListResponseRelationshipsTemplate(KlaviyoModel):
    data: Annotated[
        TemplateResponseResource | TemplateResourceIdentifier | None,
        Field(title="TemplateResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationListResponseRelationshipsTemplateUniversalContent(KlaviyoModel):
    data: Annotated[
        UniversalContentResponseResource
        | TemplateUniversalContentResourceIdentifier
        | None,
        Field(title="TemplateUniversalContentResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationListResponseRelationshipsConsentPage(KlaviyoModel):
    data: Annotated[
        ConsentPageResourceIdentifier | None,
        Field(title="ConsentPageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationListResponseRelationships(KlaviyoModel):
    campaign_variation: Annotated[
        TranslationListResponseRelationshipsCampaignVariation | None,
        Field(
            alias="campaign-variation",
            title="TranslationListResponseRelationshipsCampaignVariation",
        ),
    ] = None
    flow_message: Annotated[
        TranslationListResponseRelationshipsFlowMessage | None,
        Field(
            alias="flow-message",
            title="TranslationListResponseRelationshipsFlowMessage",
        ),
    ] = None
    template: Annotated[
        TranslationListResponseRelationshipsTemplate | None,
        Field(title="TranslationListResponseRelationshipsTemplate"),
    ] = None
    template_universal_content: Annotated[
        TranslationListResponseRelationshipsTemplateUniversalContent | None,
        Field(
            alias="template-universal-content",
            title="TranslationListResponseRelationshipsTemplateUniversalContent",
        ),
    ] = None
    consent_page: Annotated[
        TranslationListResponseRelationshipsConsentPage | None,
        Field(
            alias="consent-page",
            title="TranslationListResponseRelationshipsConsentPage",
        ),
    ] = None


class TranslationListResponseResource(KlaviyoModel):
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
        TranslationListResponseAttributes,
        Field(title="TranslationListResponseAttributes"),
    ]
    relationships: Annotated[
        TranslationListResponseRelationships | None,
        Field(title="TranslationListResponseRelationships"),
    ] = None
    links: Links


class TranslationPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    source_locale: Annotated[
        str | None,
        Field(description="The source locale for this translation", examples=["en"]),
    ] = None
    target_locales: Annotated[
        list[str] | None, Field(description="The target locales for this translation")
    ] = None
    fallback_locale: Annotated[
        str | None,
        Field(
            description="The fallback locale for this translation. Must be the source locale or one of the target locales.",
            examples=["en"],
        ),
    ] = None
    values: Annotated[
        list[dict[str, Any]] | None,
        Field(
            description="Translation values to import. Each object requires an ``id`` (the value block identifier from GET with additional-fields[translation]=values) and a ``translations`` map of target locale codes to translated strings."
        ),
    ] = None


class TranslationPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["translation"], Field(title="TranslationEnum")] = (
        "translation"
    )
    id: Annotated[
        str | None,
        Field(
            description="The ID of the translation",
            examples=["campaign-variation::email::01KH00000000000000000000AB"],
        ),
    ] = None
    attributes: Annotated[
        TranslationPartialUpdateQueryAttributes,
        Field(title="TranslationPartialUpdateQueryAttributes"),
    ]


class TranslationRetrieveResponseAttributes(KlaviyoModel):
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
        TranslationRetrieveResponseChannel,
        Field(
            description="The channel for this translation",
            title="TranslationRetrieveResponseChannel",
        ),
    ]
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for this translation",
            title="TranslationRetrieveResponseMetadata",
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


class TranslationRetrieveResponseRelationshipsCampaignVariation(
    TranslationListResponseRelationshipsCampaignVariation
):
    pass


class TranslationRetrieveResponseRelationshipsFlowMessage(
    TranslationListResponseRelationshipsFlowMessage
):
    pass


class TranslationRetrieveResponseRelationshipsTemplate(
    TranslationListResponseRelationshipsTemplate
):
    pass


class TranslationRetrieveResponseRelationshipsTemplateUniversalContent(
    TranslationListResponseRelationshipsTemplateUniversalContent
):
    pass


class TranslationRetrieveResponseRelationshipsConsentPage(
    TranslationListResponseRelationshipsConsentPage
):
    pass


class TranslationRetrieveResponseRelationships(KlaviyoModel):
    campaign_variation: Annotated[
        TranslationRetrieveResponseRelationshipsCampaignVariation | None,
        Field(
            alias="campaign-variation",
            title="TranslationRetrieveResponseRelationshipsCampaignVariation",
        ),
    ] = None
    flow_message: Annotated[
        TranslationRetrieveResponseRelationshipsFlowMessage | None,
        Field(
            alias="flow-message",
            title="TranslationRetrieveResponseRelationshipsFlowMessage",
        ),
    ] = None
    template: Annotated[
        TranslationRetrieveResponseRelationshipsTemplate | None,
        Field(title="TranslationRetrieveResponseRelationshipsTemplate"),
    ] = None
    template_universal_content: Annotated[
        TranslationRetrieveResponseRelationshipsTemplateUniversalContent | None,
        Field(
            alias="template-universal-content",
            title="TranslationRetrieveResponseRelationshipsTemplateUniversalContent",
        ),
    ] = None
    consent_page: Annotated[
        TranslationRetrieveResponseRelationshipsConsentPage | None,
        Field(
            alias="consent-page",
            title="TranslationRetrieveResponseRelationshipsConsentPage",
        ),
    ] = None


class TranslationRetrieveResponseResource(KlaviyoModel):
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
        TranslationRetrieveResponseAttributes,
        Field(title="TranslationRetrieveResponseAttributes"),
    ]
    relationships: Annotated[
        TranslationRetrieveResponseRelationships | None,
        Field(title="TranslationRetrieveResponseRelationships"),
    ] = None
    links: Links


class UniversalContentResponseScreenshotStatus(OpenStrEnum):
    """
    The status of a universal content screenshot.
    """

    completed = "completed"
    failed = "failed"
    generating = "generating"
    never_generated = "never_generated"
    not_renderable = "not_renderable"
    stale = "stale"


class UnsupportedBlock(KlaviyoModel):
    content_type: Annotated[
        Literal["block"], Field(title="UnsupportedBlockContentType")
    ]
    type: Annotated[Literal["unsupported"], Field(title="UnsupportedBlockType")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class CampaignMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")]
    id: str


class VariationResponseRelationshipsCampaignMessage(KlaviyoModel):
    data: Annotated[
        CampaignMessageResourceIdentifier | None,
        Field(title="CampaignMessageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TranslationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["translation"], Field(title="TranslationEnum")]
    id: str


class VariationResponseRelationshipsTranslation(KlaviyoModel):
    data: Annotated[
        TranslationResourceIdentifier | None,
        Field(title="TranslationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ImageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["image"], Field(title="ImageEnum")]
    id: str


class VariationResponseRelationshipsImage(KlaviyoModel):
    data: Annotated[
        ImageResourceIdentifier | None, Field(title="ImageResourceIdentifier")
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


class VideoBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="VideoBlockV0ContentType")]
    type: Annotated[Literal["video"], Field(title="VideoBlockV0Type")]
    data: Annotated[int | float | str | bool | None, Field(...)]


class WhatsappChannelDetails(KlaviyoModel):
    channel: Annotated[
        Literal["whatsapp"],
        Field(examples=["whatsapp"], title="WhatsappChannelDetailsChannel"),
    ] = "whatsapp"
    template_id: str | None = None
    shorten_links: Annotated[bool | None, Field(examples=[True])] = True


class BlockDisplayOptions(KlaviyoModel):
    show_on: Annotated[
        BlockDisplayOptionsShowOn | None,
        Field(description="Show on.", title="BlockDisplayOptionsShowOn"),
    ] = None
    visible_check: str | None = None
    content_repeat: ContentRepeatV0 | None = None


class FlowMessageResponseRelationshipsFlowAction(KlaviyoModel):
    data: Annotated[
        FlowActionResourceIdentifier | None, Field(title="FlowActionResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class FlowMessageResponseRelationshipsTemplate(
    TranslationListResponseRelationshipsTemplate
):
    pass


class FlowMessageResponseRelationships(KlaviyoModel):
    flow_action: Annotated[
        FlowMessageResponseRelationshipsFlowAction | None,
        Field(alias="flow-action", title="FlowMessageResponseRelationshipsFlowAction"),
    ] = None
    template: Annotated[
        FlowMessageResponseRelationshipsTemplate | None,
        Field(title="FlowMessageResponseRelationshipsTemplate"),
    ] = None


class GetTemplateResponse(KlaviyoModel):
    data: Annotated[TemplateResponseResource, Field(title="GetTemplateResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTranslationCampaignVariationRelationshipResponse(KlaviyoModel):
    data: Annotated[
        CampaignVariationResourceIdentifier,
        Field(title="CampaignVariationResourceIdentifier"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTranslationFlowMessageRelationshipResponse(KlaviyoModel):
    data: Annotated[
        FlowMessageResourceIdentifier, Field(title="FlowMessageResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTranslationRetrieveResponseData(TranslationRetrieveResponseResource):
    type: Annotated[Literal["translation"], Field(title="TranslationEnum")] = (
        "translation"
    )
    attributes: Annotated[
        GetTranslationRetrieveResponseAttributes,
        Field(title="GetTranslationRetrieveResponseAttributes"),
    ]


class GetTranslationTemplateRelationshipResponse(KlaviyoModel):
    data: Annotated[
        TemplateResourceIdentifier, Field(title="TemplateResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTranslationTemplateUniversalContentRelationshipResponse(KlaviyoModel):
    data: Annotated[
        TemplateUniversalContentResourceIdentifier,
        Field(title="TemplateUniversalContentResourceIdentifier"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class HTMLBlockDataV0(KlaviyoModel):
    content: str
    display_options: BlockDisplayOptions


class HTMLBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="HTMLBlockV0ContentType")]
    type: Annotated[Literal["html"], Field(title="HTMLBlockV0Type")]
    data: HTMLBlockDataV0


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


class MobilePushMessageContent(KlaviyoModel):
    title: str
    body: str
    sound: bool | None = False
    badge: bool | None = False
    media_url: str | None = None
    dynamic_image: str | None = None
    ios_link: str | None = None
    android_link: str | None = None
    web_url: str | None = None
    on_open: Annotated[str | None, Field(examples=["home"])] = "home"
    action_buttons: list[PushActionButtonDefinition] | None = None
    send_to_primary: bool | None = False
    push_platform_target: Annotated[str | None, Field(examples=["all"])] = "all"


class PatchTranslationRetrieveResponseRelationshipsCampaignVariation(
    TranslationListResponseRelationshipsCampaignVariation
):
    pass


class PatchTranslationRetrieveResponseRelationshipsFlowMessage(
    TranslationListResponseRelationshipsFlowMessage
):
    pass


class PatchTranslationRetrieveResponseRelationshipsTemplate(
    TranslationListResponseRelationshipsTemplate
):
    pass


class PatchTranslationRetrieveResponseRelationshipsTemplateUniversalContent(
    TranslationListResponseRelationshipsTemplateUniversalContent
):
    pass


class PatchTranslationRetrieveResponseRelationshipsConsentPage(
    TranslationListResponseRelationshipsConsentPage
):
    pass


class PatchTranslationRetrieveResponseRelationships(KlaviyoModel):
    campaign_variation: Annotated[
        PatchTranslationRetrieveResponseRelationshipsCampaignVariation | None,
        Field(
            alias="campaign-variation",
            title="PatchTranslationRetrieveResponseRelationshipsCampaignVariation",
        ),
    ] = None
    flow_message: Annotated[
        PatchTranslationRetrieveResponseRelationshipsFlowMessage | None,
        Field(
            alias="flow-message",
            title="PatchTranslationRetrieveResponseRelationshipsFlowMessage",
        ),
    ] = None
    template: Annotated[
        PatchTranslationRetrieveResponseRelationshipsTemplate | None,
        Field(title="PatchTranslationRetrieveResponseRelationshipsTemplate"),
    ] = None
    template_universal_content: Annotated[
        PatchTranslationRetrieveResponseRelationshipsTemplateUniversalContent | None,
        Field(
            alias="template-universal-content",
            title="PatchTranslationRetrieveResponseRelationshipsTemplateUniversalContent",
        ),
    ] = None
    consent_page: Annotated[
        PatchTranslationRetrieveResponseRelationshipsConsentPage | None,
        Field(
            alias="consent-page",
            title="PatchTranslationRetrieveResponseRelationshipsConsentPage",
        ),
    ] = None


class PatchTranslationRetrieveResponseData(KlaviyoModel):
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
        PatchTranslationRetrieveResponseAttributes,
        Field(title="PatchTranslationRetrieveResponseAttributes"),
    ]
    relationships: Annotated[
        PatchTranslationRetrieveResponseRelationships | None,
        Field(title="PatchTranslationRetrieveResponseRelationships"),
    ] = None
    links: Links


class PatchTranslationRetrieveResponse(KlaviyoModel):
    data: Annotated[
        PatchTranslationRetrieveResponseData,
        Field(title="PatchTranslationRetrieveResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTranslationRetrieveResponseRelationshipsCampaignVariation(
    TranslationListResponseRelationshipsCampaignVariation
):
    pass


class PostTranslationRetrieveResponseRelationshipsFlowMessage(
    TranslationListResponseRelationshipsFlowMessage
):
    pass


class PostTranslationRetrieveResponseRelationshipsTemplate(
    TranslationListResponseRelationshipsTemplate
):
    pass


class PostTranslationRetrieveResponseRelationshipsTemplateUniversalContent(
    TranslationListResponseRelationshipsTemplateUniversalContent
):
    pass


class PostTranslationRetrieveResponseRelationshipsConsentPage(
    TranslationListResponseRelationshipsConsentPage
):
    pass


class PostTranslationRetrieveResponseRelationships(KlaviyoModel):
    campaign_variation: Annotated[
        PostTranslationRetrieveResponseRelationshipsCampaignVariation | None,
        Field(
            alias="campaign-variation",
            title="PostTranslationRetrieveResponseRelationshipsCampaignVariation",
        ),
    ] = None
    flow_message: Annotated[
        PostTranslationRetrieveResponseRelationshipsFlowMessage | None,
        Field(
            alias="flow-message",
            title="PostTranslationRetrieveResponseRelationshipsFlowMessage",
        ),
    ] = None
    template: Annotated[
        PostTranslationRetrieveResponseRelationshipsTemplate | None,
        Field(title="PostTranslationRetrieveResponseRelationshipsTemplate"),
    ] = None
    template_universal_content: Annotated[
        PostTranslationRetrieveResponseRelationshipsTemplateUniversalContent | None,
        Field(
            alias="template-universal-content",
            title="PostTranslationRetrieveResponseRelationshipsTemplateUniversalContent",
        ),
    ] = None
    consent_page: Annotated[
        PostTranslationRetrieveResponseRelationshipsConsentPage | None,
        Field(
            alias="consent-page",
            title="PostTranslationRetrieveResponseRelationshipsConsentPage",
        ),
    ] = None


class PostTranslationRetrieveResponseData(KlaviyoModel):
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
        PostTranslationRetrieveResponseAttributes,
        Field(title="PostTranslationRetrieveResponseAttributes"),
    ]
    relationships: Annotated[
        PostTranslationRetrieveResponseRelationships | None,
        Field(title="PostTranslationRetrieveResponseRelationships"),
    ] = None
    links: Links


class PostTranslationRetrieveResponse(KlaviyoModel):
    data: Annotated[
        PostTranslationRetrieveResponseData,
        Field(title="PostTranslationRetrieveResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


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


class TextBlockDataV0(KlaviyoModel):
    content: str
    display_options: BlockDisplayOptions
    styles: TextBlockStylesV0


class TextBlockV0(KlaviyoModel):
    content_type: Annotated[Literal["block"], Field(title="TextBlockV0ContentType")]
    type: Annotated[Literal["text"], Field(title="TextBlockV0Type")]
    data: TextBlockDataV0


class TranslationCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["translation"], Field(title="TranslationEnum")] = (
        "translation"
    )
    attributes: Annotated[
        TranslationCreateQueryAttributes,
        Field(title="TranslationCreateQueryAttributes"),
    ]
    relationships: Annotated[
        TranslationCreateQueryRelationships | None,
        Field(title="TranslationCreateQueryRelationships"),
    ] = None


class TranslationPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TranslationPartialUpdateQueryResource


class UniversalContentResponseAttributes(KlaviyoModel):
    name: Annotated[str, Field(description="The name for this universal content")]
    definition: (
        Annotated[
            ButtonBlockV0
            | CouponBlockV0
            | DropShadowBlockV0
            | HeaderBlockV0
            | HorizontalRuleBlockV0
            | HTMLBlockV0
            | ImageBlockV0
            | ProductBlockV0
            | ReviewBlockV0
            | SocialBlockV0
            | SpacerBlockV0
            | SplitBlockV0
            | TableBlockV0
            | TextBlockV0
            | UnsupportedBlock
            | VideoBlockV0
            | SectionV0
            | None,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "button",
                "coupon",
                "drop_shadow",
                "header",
                "horizontal_rule",
                "html",
                "image",
                "product",
                "review",
                "section",
                "social",
                "spacer",
                "split",
                "table",
                "text",
                "unsupported",
                "video",
            ),
        ]
    ) = None
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this universal content was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this universal content was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    screenshot_status: Annotated[
        UniversalContentResponseScreenshotStatus,
        Field(
            description="The status of a universal content screenshot.",
            title="UniversalContentResponseScreenshotStatus",
        ),
    ]
    screenshot_url: str


class UniversalContentResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["template-universal-content"],
        Field(title="TemplateUniversalContentEnum"),
    ] = "template-universal-content"
    id: Annotated[
        str,
        Field(
            description="The ID of the universal content",
            examples=["01HWWWKAW4RHXQJCMW4R2KRYR4"],
        ),
    ]
    attributes: Annotated[
        UniversalContentResponseAttributes,
        Field(title="UniversalContentResponseAttributes"),
    ]
    links: Links


class FlowMessageResponseAttributes(KlaviyoModel):
    name: str
    channel: str
    content: (
        EmailMessageContent
        | SMSMessageContent
        | MobilePushMessageContent
        | UnknownVariant
    )
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None


class FlowMessageResponseResource(KlaviyoModel):
    type: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")] = (
        "flow-message"
    )
    id: str
    attributes: Annotated[
        FlowMessageResponseAttributes, Field(title="FlowMessageResponseAttributes")
    ]
    relationships: Annotated[
        FlowMessageResponseRelationships | None,
        Field(title="FlowMessageResponseRelationships"),
    ] = None
    links: Links


class GetFlowMessageResponse(KlaviyoModel):
    data: Annotated[
        FlowMessageResponseResource, Field(title="GetFlowMessageResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetUniversalContentResponse(KlaviyoModel):
    data: Annotated[
        UniversalContentResponseResource, Field(title="GetUniversalContentResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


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


class TranslationCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TranslationCreateQueryResource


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


class GetTranslationListResponseCollection(KlaviyoModel):
    data: list[TranslationListResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                VariationResponseResource
                | FlowMessageResponseResource
                | TemplateResponseResource
                | UniversalContentResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type",
                    "campaign-variation",
                    "flow-message",
                    "template",
                    "template-universal-content",
                ),
            ]
        ]
        | None
    ) = None


class GetTranslationRetrieveResponse(KlaviyoModel):
    data: Annotated[
        GetTranslationRetrieveResponseData,
        Field(title="GetTranslationRetrieveResponseData"),
    ]
    included: (
        list[
            Annotated[
                VariationResponseResource
                | FlowMessageResponseResource
                | TemplateResponseResource
                | UniversalContentResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type",
                    "campaign-variation",
                    "flow-message",
                    "template",
                    "template-universal-content",
                ),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetVariationResponse(KlaviyoModel):
    data: Annotated[VariationResponseResource, Field(title="GetVariationResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None
