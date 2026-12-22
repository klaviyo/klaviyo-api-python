# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class AutoReplyInboundMessageTypeFilterRequestParam(TypedDict, total=False):
    operator: Literal["contains"]
    value: Required[Sequence[Literal["comments", "messages"]]]


class AutoReplyFollowerCountFilterRequestParam(TypedDict, total=False):
    operator: Required[
        Literal["equals", "not_equals", "contains", "greater_than", "less_than"]
    ]
    value: Required[int]


class AutoReplyFollowsFilterRequestParam(TypedDict, total=False):
    operator: Required[
        Literal["equals", "not_equals", "contains", "greater_than", "less_than"]
    ]
    value: Required[bool]


class AutoReplyKeywordFiltersCreateRequestParam(TypedDict, total=False):
    inbound_message_type: AutoReplyInboundMessageTypeFilterRequestParam | None
    social_follower_count: AutoReplyFollowerCountFilterRequestParam | None
    social_profile_follows_company: AutoReplyFollowsFilterRequestParam | None
    social_company_follows_profile: AutoReplyFollowsFilterRequestParam | None


class AutoReplyKeywordSettingsCreateRequestParam(TypedDict, total=False):
    channel: Literal["INSTAGRAM"]
    filters: AutoReplyKeywordFiltersCreateRequestParam | None


class AutoReplyKeywordCreateRequestParam(TypedDict, total=False):
    keyword: Required[str]
    settings: AutoReplyKeywordSettingsCreateRequestParam | None


class AutoReplyOptionCreateRequestParam(TypedDict, total=False):
    prompt: Required[int]
    description: Required[str]
    profile_property_value: str | None


class AutoReplyButtonRequestParam(TypedDict, total=False):
    type: Required[Literal["web_url", "tap_to_text"]]
    title: Required[str]
    url: str | None


class AutoReplyTemplateMessageRequestParam(TypedDict, total=False):
    title: Required[str]
    subtitle: str | None
    image_url: str | None
    button_actions: Sequence[AutoReplyButtonRequestParam] | None


class AutoReplyTapToTextKeywordRequestParam(TypedDict, total=False):
    keyword_id: Required[str]
    keyword_text: Required[str]


class AutoReplyConfigRequestParam(TypedDict, total=False):
    message: str | None
    country_code: str | None
    text_message_body: str | None
    sending_number: str | None
    max_response_length: int | None
    invalid_response_message: str | None
    template_message: AutoReplyTemplateMessageRequestParam | None
    subscription_types: (
        Sequence[
            Literal[
                "EMAIL_MARKETING",
                "SMS_MARKETING",
                "SMS_TRANSACTIONAL",
                "WHATSAPP_MARKETING",
                "WHATSAPP_TRANSACTIONAL",
            ]
        ]
        | None
    )
    keyword: AutoReplyTapToTextKeywordRequestParam | None
    click_to_text_channel: Literal["sms", "whatsapp"] | None
    date_format: Literal["%m/%d", "%d/%m", "%m/%d/%Y", "%d/%m/%Y", "%Y/%m/%d"] | None


class AutoReplyPromptCreateRequestParam(TypedDict, total=False):
    name: Required[str]
    prompt_type: Required[
        Literal["EMAIL", "PHONE_NUMBER", "TAP_TO_TEXT", "OPTIONS", "FREE_TEXT", "DATE"]
    ]
    prompt: str
    message_content_type: Literal["PLAIN_TEXT", "TEMPLATE"] | None
    profile_property: str | None
    options: Sequence[AutoReplyOptionCreateRequestParam]
    config: AutoReplyConfigRequestParam


class ListResourceIdentifierParam(TypedDict, total=False):
    type: Literal["list"]
    id: Required[str]


class AutoReplyPromptCreateRequestRelationshipsListParam(TypedDict, total=False):
    data: Required[ListResourceIdentifierParam]


class AutoReplyPromptCreateRequestRelationshipsParam(TypedDict, total=False):
    list: AutoReplyPromptCreateRequestRelationshipsListParam


class AutoReplyPromptCreateRequestDataParam(TypedDict, total=False):
    type: Literal["social-auto-reply-prompt"]
    attributes: Required[AutoReplyPromptCreateRequestParam]
    relationships: AutoReplyPromptCreateRequestRelationshipsParam


class AutoReplyCreateRequestSocialAutoReplyPromptsParam(TypedDict, total=False):
    data: Required[Sequence[AutoReplyPromptCreateRequestDataParam]]


class AutoReplyTerminationConfigRequestParam(TypedDict, total=False):
    message: str | None
    template_message: AutoReplyTemplateMessageRequestParam | None


class AutoReplyTerminationCreateRequestParam(TypedDict, total=False):
    message_content_type: Required[Literal["PLAIN_TEXT", "TEMPLATE"]]
    config: Required[AutoReplyTerminationConfigRequestParam]
    termination_type: Literal["MESSAGE"]


CreateSocialAutoReplyAttributes = TypedDict(
    "CreateSocialAutoReplyAttributes",
    {
        "name": "Required[str]",
        "description": "Required[str]",
        "reprompt_message": "Required[str]",
        "fallback_message": "Required[str]",
        "trigger_keywords": "Required[Sequence[AutoReplyKeywordCreateRequestParam]]",
        "social-auto-reply-prompts": "Required[AutoReplyCreateRequestSocialAutoReplyPromptsParam]",
        "termination": "Required[AutoReplyTerminationCreateRequestParam]",
        "abandonment_timeout": "int",
        "max_reprompt_count": "int",
        "channel_filters": "Sequence[Literal['instagram']]",
    },
    total=False,
)


class UpdateSocialAutoReplyStatusAttributes(TypedDict, total=False):
    status: Required[Literal["draft", "active"]]
