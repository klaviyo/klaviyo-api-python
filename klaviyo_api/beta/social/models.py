from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Literal, cast
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import ConfigDict, Field, RootModel


class AutoReplyConfigRequestDateFormat(StrEnum):
    """
    Supported public date formats.
    """

    m_d = "%m/%d"
    d_m = "%d/%m"
    m_d_y = "%m/%d/%Y"
    d_m_y = "%d/%m/%Y"
    y_m_d = "%Y/%m/%d"


class AutoReplyOption(KlaviyoModel):
    prompt: Annotated[
        int,
        Field(
            description="One-based answer position in conversation order, not a prompt ID."
        ),
    ]
    description: str
    profile_property_value: str | None = None
    id: str
    prompt_id: str
    is_archived: bool | None = False


class AutoReplyOptionCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    prompt: Annotated[
        int,
        Field(
            description="One-based answer position in conversation order, not a prompt ID."
        ),
    ]
    description: str
    profile_property_value: str | None = None


class AutoReplySavedButton(KlaviyoModel):
    type: Annotated[
        str | None,
        Field(
            description="Known values: web_url, tap_to_text. Newer values may be returned."
        ),
    ] = None
    title: str | None = None
    url: str | None = None


class AutoReplySavedTapToTextKeyword(KlaviyoModel):
    keyword_id: str | None = None
    keyword_text: str | None = None


class AutoReplySavedTemplateMessage(KlaviyoModel):
    title: str | None = None
    subtitle: str | None = None
    image_url: str | None = None
    button_actions: list[AutoReplySavedButton] | None = None


class AutoReplySavedTerminationConfig(KlaviyoModel):
    message: str | None = None
    template_message: Annotated[
        AutoReplySavedTemplateMessage | None,
        Field(title="AutoReplySavedTerminationConfigTemplateMessage"),
    ] = None


class AutoReplyTapToTextKeywordRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    keyword_id: str
    keyword_text: str


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class CommentsMessagesEnum(StrEnum):
    comments = "comments"
    messages = "messages"


class DraftActiveEnum(OpenStrEnum):
    draft = "draft"
    active = "active"


class EmailMarketingSmsMarketingSmsTransactionalWhatsappMarketingWhatsappTransactionalEnum(
    StrEnum
):
    email_marketing = "EMAIL_MARKETING"
    sms_marketing = "SMS_MARKETING"
    sms_transactional = "SMS_TRANSACTIONAL"
    whatsapp_marketing = "WHATSAPP_MARKETING"
    whatsapp_transactional = "WHATSAPP_TRANSACTIONAL"


class EmailPhoneNumberTapToTextOptionsFreeTextDateEnum(OpenStrEnum):
    email = "EMAIL"
    phone_number = "PHONE_NUMBER"
    tap_to_text = "TAP_TO_TEXT"
    options = "OPTIONS"
    free_text = "FREE_TEXT"
    date = "DATE"


class EqualsNotEqualsContainsGreaterThanLessThanEnum(OpenStrEnum):
    equals = "equals"
    not_equals = "not_equals"
    contains = "contains"
    greater_than = "greater_than"
    less_than = "less_than"


class ListResourceName(RootModel[Literal["list"]]):
    root: Annotated[Literal["list"], Field(title="ListResourceName")]


class Links(KlaviyoModel):
    self: str


class PlainTextTemplateEnum(OpenStrEnum):
    plain_text = "PLAIN_TEXT"
    template = "TEMPLATE"


class SmsWhatsappEnum(StrEnum):
    sms = "sms"
    whatsapp = "whatsapp"


class WebUrlTapToTextEnum(StrEnum):
    web_url = "web_url"
    tap_to_text = "tap_to_text"


class AutoReplyButtonRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: WebUrlTapToTextEnum
    title: str
    url: str | None = None


class SocialAutoReplyPromptResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["social-auto-reply-prompt"],
        Field(title="SocialAutoReplyPromptResourceName"),
    ]
    id: str


class AutoReplyRelationshipsSocialAutoReplyPrompts(KlaviyoModel):
    data: list[AutoReplyPromptData | SocialAutoReplyPromptResourceIdentifier] | None = (
        None
    )


class AutoReplyRelationships(KlaviyoModel):
    social_auto_reply_prompts: Annotated[
        AutoReplyRelationshipsSocialAutoReplyPrompts,
        Field(
            alias="social-auto-reply-prompts",
            title="AutoReplyRelationshipsSocialAutoReplyPrompts",
        ),
    ]


class AutoReplyFollowerCountFilter(KlaviyoModel):
    operator: EqualsNotEqualsContainsGreaterThanLessThanEnum
    value: int


class AutoReplyFollowerCountFilterRequest(AutoReplyFollowerCountFilter):
    pass


class AutoReplyFollowsFilter(KlaviyoModel):
    operator: EqualsNotEqualsContainsGreaterThanLessThanEnum
    value: bool


class AutoReplyFollowsFilterRequest(AutoReplyFollowsFilter):
    pass


class AutoReplyInboundMessageTypeFilterRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    operator: Annotated[
        Literal["contains"],
        Field(
            examples=["contains"],
            title="AutoReplyInboundMessageTypeFilterRequestOperator",
        ),
    ] = "contains"
    value: list[CommentsMessagesEnum]


class AutoReplyKeywordFiltersCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    inbound_message_type: Annotated[
        AutoReplyInboundMessageTypeFilterRequest | None,
        Field(title="AutoReplyKeywordFiltersCreateRequestInboundMessageType"),
    ] = None
    social_follower_count: Annotated[
        AutoReplyFollowerCountFilterRequest | None,
        Field(title="AutoReplyKeywordFiltersCreateRequestSocialFollowerCount"),
    ] = None
    social_profile_follows_company: Annotated[
        AutoReplyFollowsFilterRequest | None,
        Field(title="AutoReplyKeywordFiltersCreateRequestSocialProfileFollowsCompany"),
    ] = None
    social_company_follows_profile: Annotated[
        AutoReplyFollowsFilterRequest | None,
        Field(title="AutoReplyKeywordFiltersCreateRequestSocialCompanyFollowsProfile"),
    ] = None


class AutoReplyKeywordSettingsCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    channel: Annotated[
        Literal["INSTAGRAM"],
        Field(
            examples=["INSTAGRAM"], title="AutoReplyKeywordSettingsCreateRequestChannel"
        ),
    ] = "INSTAGRAM"
    filters: Annotated[
        AutoReplyKeywordFiltersCreateRequest | None,
        Field(title="AutoReplyKeywordSettingsCreateRequestFilters"),
    ] = None


class AutoReplyMessageFilter(KlaviyoModel):
    operator: EqualsNotEqualsContainsGreaterThanLessThanEnum
    value: list[str]


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListResourceName")] = "list"
    id: str


class AutoReplyPromptCreateRequestRelationshipsList(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[ListResourceIdentifier, Field(title="ListResourceIdentifier")]


class AutoReplyPromptCreateRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    list: Annotated[
        AutoReplyPromptCreateRequestRelationshipsList | None,
        Field(title="AutoReplyPromptCreateRequestRelationshipsList"),
    ] = None


class AutoReplyPromptRelationshipsList(KlaviyoModel):
    data: Annotated[
        ListResourceIdentifier | None, Field(title="ListResourceIdentifier")
    ] = None


class AutoReplyPromptRelationships(KlaviyoModel):
    list: Annotated[
        AutoReplyPromptRelationshipsList | None,
        Field(title="AutoReplyPromptRelationshipsList"),
    ] = None


class AutoReplySavedConfig(KlaviyoModel):
    message: str | None = None
    country_code: str | None = None
    text_message_body: str | None = None
    sending_number: str | None = None
    max_response_length: int | None = None
    invalid_response_message: str | None = None
    template_message: Annotated[
        AutoReplySavedTemplateMessage | None,
        Field(title="AutoReplySavedConfigTemplateMessage"),
    ] = None
    subscription_types: Annotated[
        list[str] | None,
        Field(
            description="Known values: EMAIL_MARKETING, SMS_MARKETING, SMS_TRANSACTIONAL, WHATSAPP_MARKETING, WHATSAPP_TRANSACTIONAL. Unknown saved consent IDs are numeric strings."
        ),
    ] = None
    keyword: Annotated[
        AutoReplySavedTapToTextKeyword | None,
        Field(title="AutoReplySavedConfigKeyword"),
    ] = None
    click_to_text_channel: Annotated[
        str | None,
        Field(description="Known values: sms, whatsapp. Newer values may be returned."),
    ] = None
    date_format: Annotated[
        str | None,
        Field(
            description="Known values: %m/%d, %d/%m, %m/%d/%Y, %d/%m/%Y, %Y/%m/%d. Newer values may be returned."
        ),
    ] = None


class AutoReplyStatusUpdateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    status: DraftActiveEnum


class AutoReplyStatusUpdateRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["social-auto-reply"], Field(title="SocialAutoReplyResourceName")
    ] = "social-auto-reply"
    id: str | None = None
    attributes: AutoReplyStatusUpdateRequest


class AutoReplyStatusUpdateRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: AutoReplyStatusUpdateRequestData


class AutoReplyTemplateMessageRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: str
    subtitle: str | None = None
    image_url: str | None = None
    button_actions: list[AutoReplyButtonRequest] | None = None


class AutoReplyTermination(KlaviyoModel):
    id: str
    message_content_type: PlainTextTemplateEnum
    config: Annotated[
        AutoReplySavedTerminationConfig | None,
        Field(title="AutoReplyTerminationConfig"),
    ] = None
    termination_type: Annotated[
        Literal["MESSAGE"],
        Field(
            description="Final node types supported by the public auto-reply API.",
            examples=["MESSAGE"],
            title="AutoReplyTerminationTerminationType",
        ),
    ] = "MESSAGE"


class AutoReplyTerminationConfigRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    message: str | None = None
    template_message: Annotated[
        AutoReplyTemplateMessageRequest | None,
        Field(title="AutoReplyTerminationConfigRequestTemplateMessage"),
    ] = None


class AutoReplyTerminationCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    message_content_type: PlainTextTemplateEnum
    config: AutoReplyTerminationConfigRequest
    termination_type: Annotated[
        Literal["MESSAGE"],
        Field(
            description="Final node types supported by the public auto-reply API.",
            examples=["MESSAGE"],
            title="AutoReplyTerminationCreateRequestTerminationType",
        ),
    ] = "MESSAGE"


class AutoReplyConfigRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    message: str | None = None
    country_code: str | None = None
    text_message_body: str | None = None
    sending_number: str | None = None
    max_response_length: int | None = None
    invalid_response_message: str | None = None
    template_message: Annotated[
        AutoReplyTemplateMessageRequest | None,
        Field(title="AutoReplyConfigRequestTemplateMessage"),
    ] = None
    subscription_types: (
        list[
            EmailMarketingSmsMarketingSmsTransactionalWhatsappMarketingWhatsappTransactionalEnum
        ]
        | None
    ) = None
    keyword: Annotated[
        AutoReplyTapToTextKeywordRequest | None,
        Field(title="AutoReplyConfigRequestKeyword"),
    ] = None
    click_to_text_channel: Annotated[
        SmsWhatsappEnum | None, Field(title="AutoReplyConfigRequestClickToTextChannel")
    ] = None
    date_format: Annotated[
        AutoReplyConfigRequestDateFormat | None,
        Field(
            description="Supported public date formats.",
            title="AutoReplyConfigRequestDateFormat",
        ),
    ] = None


class AutoReplyKeywordCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    keyword: str
    settings: Annotated[
        AutoReplyKeywordSettingsCreateRequest | None,
        Field(title="AutoReplyKeywordCreateRequestSettings"),
    ] = None


class AutoReplyKeywordFilters(KlaviyoModel):
    inbound_message_type: Annotated[
        AutoReplyMessageFilter | None,
        Field(title="AutoReplyKeywordFiltersInboundMessageType"),
    ] = None
    social_follower_count: Annotated[
        AutoReplyFollowerCountFilter | None,
        Field(title="AutoReplyKeywordFiltersSocialFollowerCount"),
    ] = None
    social_profile_follows_company: Annotated[
        AutoReplyFollowsFilter | None,
        Field(title="AutoReplyKeywordFiltersSocialProfileFollowsCompany"),
    ] = None
    social_company_follows_profile: Annotated[
        AutoReplyFollowsFilter | None,
        Field(title="AutoReplyKeywordFiltersSocialCompanyFollowsProfile"),
    ] = None


class AutoReplyKeywordSettings(KlaviyoModel):
    channel: Annotated[
        Literal["INSTAGRAM"],
        Field(examples=["INSTAGRAM"], title="AutoReplyKeywordSettingsChannel"),
    ] = "INSTAGRAM"
    filters: Annotated[
        AutoReplyKeywordFilters | None, Field(title="AutoReplyKeywordSettingsFilters")
    ] = None


class AutoReplyPrompt(KlaviyoModel):
    name: str
    prompt: str
    prompt_type: EmailPhoneNumberTapToTextOptionsFreeTextDateEnum
    message_content_type: Annotated[
        PlainTextTemplateEnum | None,
        Field(examples=["PLAIN_TEXT"], title="AutoReplyPromptMessageContentType"),
    ] = "PLAIN_TEXT"
    profile_property: str | None = None
    options: Annotated[list[AutoReplyOption] | None, Field(validate_default=True)] = []
    config: Annotated[
        AutoReplySavedConfig | None, Field(title="AutoReplyPromptConfig")
    ] = None
    is_archived: bool | None = False


class AutoReplyPromptCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    prompt_type: EmailPhoneNumberTapToTextOptionsFreeTextDateEnum
    prompt: str = ""
    message_content_type: Annotated[
        PlainTextTemplateEnum | None,
        Field(
            description="Defaults to TEMPLATE for TAP_TO_TEXT, otherwise PLAIN_TEXT.",
            title="AutoReplyPromptCreateRequestMessageContentType",
        ),
    ] = None
    profile_property: str | None = None
    options: Annotated[
        list[AutoReplyOptionCreateRequest], Field(validate_default=True)
    ] = []
    config: Annotated[
        AutoReplyConfigRequest,
        Field(
            examples=[
                {
                    "message": None,
                    "country_code": None,
                    "text_message_body": None,
                    "sending_number": None,
                    "max_response_length": None,
                    "invalid_response_message": None,
                    "template_message": None,
                    "subscription_types": None,
                    "keyword": None,
                    "click_to_text_channel": None,
                    "date_format": None,
                }
            ],
            title="AutoReplyPromptCreateRequestConfig",
            validate_default=True,
        ),
    ] = cast(
        "AutoReplyConfigRequest",
        {
            "message": None,
            "country_code": None,
            "text_message_body": None,
            "sending_number": None,
            "max_response_length": None,
            "invalid_response_message": None,
            "template_message": None,
            "subscription_types": None,
            "keyword": None,
            "click_to_text_channel": None,
            "date_format": None,
        },
    )


class AutoReplyPromptCreateRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["social-auto-reply-prompt"],
        Field(title="SocialAutoReplyPromptResourceName"),
    ] = "social-auto-reply-prompt"
    attributes: AutoReplyPromptCreateRequest
    relationships: Annotated[
        AutoReplyPromptCreateRequestRelationships | None,
        Field(title="AutoReplyPromptCreateRequestRelationships"),
    ] = None


class AutoReplyPromptData(KlaviyoModel):
    type: Annotated[
        Literal["social-auto-reply-prompt"],
        Field(title="SocialAutoReplyPromptResourceName"),
    ] = "social-auto-reply-prompt"
    id: str
    attributes: AutoReplyPrompt
    relationships: Annotated[
        AutoReplyPromptRelationships | None, Field(title="AutoReplyPromptRelationships")
    ] = None
    links: Links


class AutoReplyCreateRequestSocialAutoReplyPrompts(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[AutoReplyPromptCreateRequestData]


class AutoReplyCreateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    description: str
    reprompt_message: str
    fallback_message: str
    trigger_keywords: list[AutoReplyKeywordCreateRequest]
    social_auto_reply_prompts: Annotated[
        AutoReplyCreateRequestSocialAutoReplyPrompts,
        Field(
            alias="social-auto-reply-prompts",
            title="AutoReplyCreateRequestSocialAutoReplyPrompts",
        ),
    ]
    termination: AutoReplyTerminationCreateRequest
    abandonment_timeout: Annotated[
        int, Field(description="Minutes before abandonment (10–1440).", examples=[1380])
    ] = 1380
    max_reprompt_count: Annotated[
        int, Field(description="Maximum reprompts (0–3).", examples=[2])
    ] = 2
    channel_filters: Annotated[
        list[Literal["instagram"]], Field(examples=[["instagram"]])
    ] = ["instagram"]


class AutoReplyCreateRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["social-auto-reply"], Field(title="SocialAutoReplyResourceName")
    ] = "social-auto-reply"
    attributes: AutoReplyCreateRequest


class AutoReplyCreateRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: AutoReplyCreateRequestData


class AutoReplyKeyword(KlaviyoModel):
    id: str
    keyword: str
    settings: Annotated[
        AutoReplyKeywordSettings | None, Field(title="AutoReplyKeywordSettings")
    ] = None


class AutoReplySummary(KlaviyoModel):
    name: str
    status: Annotated[
        DraftActiveEnum, Field(examples=["draft"], title="AutoReplySummaryStatus")
    ]
    description: str | None = ""
    trigger_keywords: Annotated[
        list[AutoReplyKeyword] | None, Field(validate_default=True)
    ] = []


class AutoReplySummaryData(KlaviyoModel):
    type: Annotated[
        Literal["social-auto-reply"], Field(title="SocialAutoReplyResourceName")
    ] = "social-auto-reply"
    id: str
    attributes: AutoReplySummary
    links: Links


class AutoReplySummaryDataListWrapper(KlaviyoModel):
    data: list[AutoReplySummaryData]
    links: CollectionLinks | None = None


class AutoReply(KlaviyoModel):
    status: Annotated[
        DraftActiveEnum, Field(examples=["draft"], title="AutoReplyStatus")
    ]
    name: str
    description: str | None = ""
    reprompt_message: str | None = None
    fallback_message: str | None = None
    abandonment_timeout: int | None = None
    max_reprompt_count: int | None = None
    trigger_keywords: Annotated[
        list[AutoReplyKeyword] | None, Field(validate_default=True)
    ] = []
    termination: Annotated[
        AutoReplyTermination | None, Field(title="AutoReplyTermination")
    ] = None
    channel_filters: Annotated[
        list[str] | None,
        Field(description="Known value: instagram. Newer values may be returned."),
    ] = []


class AutoReplyData(KlaviyoModel):
    type: Annotated[
        Literal["social-auto-reply"], Field(title="SocialAutoReplyResourceName")
    ] = "social-auto-reply"
    id: str
    attributes: AutoReply
    relationships: Annotated[
        AutoReplyRelationships, Field(title="AutoReplyRelationships")
    ]
    links: Links


class AutoReplyDocument(KlaviyoModel):
    data: AutoReplyData
    links: Links | None = None
    included: list[AutoReplyPromptData] | None = None
