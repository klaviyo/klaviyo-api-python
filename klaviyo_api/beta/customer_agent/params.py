# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class AgentKnowledgeSnippetCreateSourceRequestParam(TypedDict, total=False):
    source_type: Required[Literal["snippet"]]
    title: Required[str]
    content: Required[str]


class AgentKnowledgeWebpageCreateSourceRequestParam(TypedDict, total=False):
    source_type: Required[Literal["webpage"]]
    url: Required[str]
    scope: Literal["single-page", "entire-site", "selected-pages"]
    auto_reindex: bool | None
    exclude_prefixes: list[str] | tuple[str, ...] | None


class AgentKnowledgeQaCreateSourceRequestParam(TypedDict, total=False):
    source_type: Required[Literal["qa"]]
    question: Required[str]
    answer: Required[str]


class AgentKnowledgeFolderCreateSourceRequestParam(TypedDict, total=False):
    source_type: Required[Literal["folder"]]
    title: Required[str]


class CreateAgentKnowledgeItemAttributes(TypedDict, total=False):
    source: Required[
        AgentKnowledgeSnippetCreateSourceRequestParam
        | AgentKnowledgeWebpageCreateSourceRequestParam
        | AgentKnowledgeQaCreateSourceRequestParam
        | AgentKnowledgeFolderCreateSourceRequestParam
    ]


class CreateAgentKnowledgeItemRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    parent: str


class CreateAgentSecretAttributes(TypedDict, total=False):
    name: Required[str]
    value: Required[str]


class AgentSkillReferencesRequestParam(TypedDict, total=False):
    tools: Mapping[str, Any]


class CreateAgentSkillAttributes(TypedDict, total=False):
    display_name: Required[str]
    description: Required[str]
    instructions: Required[str]
    status: Required[Literal["draft", "live"]]
    handoff: Literal["none", "offer", "immediate", "all", "custom"] | None
    references: AgentSkillReferencesRequestParam | None
    countries: list[str] | tuple[str, ...] | None


CreateAgentSkillRelationships = TypedDict(
    "CreateAgentSkillRelationships",
    {"agent-tools": "list[str] | tuple[str, ...]"},
    total=False,
)


class AgentToolKeyValueParameterRequestParam(TypedDict, total=False):
    name: Required[str]
    value: Required[str]


class AgentToolHTTPSRequestTemplateRequestParam(TypedDict, total=False):
    url_template: Required[str]
    http_method: Required[Literal["GET", "POST", "PUT", "PATCH", "DELETE"]]
    request_timeout_seconds: int
    query_parameters: Sequence[AgentToolKeyValueParameterRequestParam] | None
    headers: Sequence[AgentToolKeyValueParameterRequestParam] | None
    body_template: Mapping[str, Any] | None


class AgentToolVariableRequestParam(TypedDict, total=False):
    name: Required[str]
    type: Required[Literal["string", "number", "boolean"]]
    required: bool
    description: str | None
    source: Literal["dynamic", "klaviyo", "secret"]
    value: str | None


class AgentToolCustomCreateDetailsRequestParam(TypedDict, total=False):
    type: Literal["custom"]
    protocol: Literal["https"]
    request_template: Required[AgentToolHTTPSRequestTemplateRequestParam]
    variables: Sequence[AgentToolVariableRequestParam]
    timeout_seconds: int
    max_retries: int


class CreateAgentToolAttributes(TypedDict, total=False):
    name: Required[str]
    public_description: Required[str]
    details: Required[AgentToolCustomCreateDetailsRequestParam]


class CreateCustomerAgentAttributes(TypedDict, total=False):
    storefront_url: str | None


class CustomerRequestParam(TypedDict, total=False):
    email: str | None
    first_name: str | None
    last_name: str | None
    phone_number: str | None


class CreateCustomerAgentConversationAttributes(TypedDict, total=False):
    mode: Required[Literal["preview", "live"]]
    channel: Literal["web-chat", "sms", "email", "whatsapp"]
    customer: CustomerRequestParam | None


CreateCustomerAgentConversationRelationships = TypedDict(
    "CreateCustomerAgentConversationRelationships",
    {"profile": "str", "service-ticket": "str"},
    total=False,
)


class SurveyResponseEntryRequestParam(TypedDict, total=False):
    question: Required[str]
    answer: Required[str]


class CreateCustomerAgentConversationContextAttributes(TypedDict, total=False):
    event_type: Required[Literal["survey-response"]]
    entries: Required[Sequence[SurveyResponseEntryRequestParam]]


class CreateCustomerAgentConversationContextRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    conversation: Required[str]


class MessageImageRequestParam(TypedDict, total=False):
    url: Required[str]


class MessageRequestParam(TypedDict, total=False):
    content: Required[str]
    role: Required[Literal["user", "agent"]]
    images: Sequence[MessageImageRequestParam] | None


class CreateCustomerAgentResponseAttributes(TypedDict, total=False):
    mode: Literal["preview", "live"] | None
    channel: Literal["web-chat", "sms", "email", "whatsapp"] | None
    messages: Required[Sequence[MessageRequestParam]]


class CreateCustomerAgentResponseRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    conversation: Required[str]


class ReportTimeframeRequestParam(TypedDict, total=False):
    key: (
        Literal[
            "today",
            "yesterday",
            "this_week",
            "last_week",
            "last_7_days",
            "last_30_days",
            "last_90_days",
            "this_month",
            "last_month",
        ]
        | None
    )
    start: str | datetime | None
    end: str | datetime | None


class QueryCustomerAgentSkillValuesAttributes(TypedDict, total=False):
    statistics: Required[Sequence[Literal["volume"]]]
    groupings: Required[Sequence[Literal["skill"]]]
    timeframe: Required[ReportTimeframeRequestParam]
    filter: str | None


class QueryCustomerAgentToolValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[Literal["count", "last_call", "avg_duration_ms", "success_rate"]]
    ]
    groupings: Required[Sequence[Literal["tool"]]]
    timeframe: Required[ReportTimeframeRequestParam]
    filter: str | None


class QueryCustomerAgentValuesAttributes(TypedDict, total=False):
    statistics: Required[Sequence[Literal["volume", "resolution_rate"]]]
    timeframe: Required[ReportTimeframeRequestParam]
    groupings: Sequence[Literal["channel", "status"]]
    filter: str | None


class UpdateAgentKnowledgeItemAttributes(TypedDict, total=False):
    title: str | None
    content: str | None
    question: str | None
    answer: str | None


class UpdateAgentSecretAttributes(TypedDict, total=False):
    name: str | None
    value: str | None


class UpdateAgentSkillAttributes(TypedDict, total=False):
    display_name: str | None
    description: str | None
    instructions: str | None
    status: Literal["draft", "live"] | None
    handoff: Literal["none", "offer", "immediate", "all", "custom"] | None
    references: AgentSkillReferencesRequestParam | None
    countries: list[str] | tuple[str, ...] | None


UpdateAgentSkillRelationships = TypedDict(
    "UpdateAgentSkillRelationships",
    {"agent-tools": "list[str] | tuple[str, ...]"},
    total=False,
)


class AgentToolHTTPSRequestTemplateUpdateRequestParam(TypedDict, total=False):
    url_template: str | None
    http_method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"] | None
    request_timeout_seconds: int | None
    query_parameters: Sequence[AgentToolKeyValueParameterRequestParam] | None
    headers: Sequence[AgentToolKeyValueParameterRequestParam] | None
    body_template: Mapping[str, Any] | None


class AgentToolCustomUpdateDetailsRequestParam(TypedDict, total=False):
    type: Literal["custom"]
    protocol: Literal["https"] | None
    request_template: AgentToolHTTPSRequestTemplateUpdateRequestParam | None
    variables: Sequence[AgentToolVariableRequestParam] | None
    timeout_seconds: int | None
    max_retries: int | None


class UpdateAgentToolAttributes(TypedDict, total=False):
    name: str | None
    public_description: str | None
    details: AgentToolCustomUpdateDetailsRequestParam | None


class CustomerAgentToneOfVoiceUpdateRequestParam(TypedDict, total=False):
    preset: Literal["neutral", "professional", "friendly", "playful", "custom"] | None
    custom_instruction: str | None


class CustomerAgentEscalationRuleRequestParam(TypedDict, total=False):
    title: Required[str]
    description: Required[str]
    status: Required[Literal["enabled", "disabled"]]
    countries: list[str] | tuple[str, ...] | None
    languages: list[str] | tuple[str, ...] | None


class CustomerAgentCommunicationStyleRequestParam(TypedDict, total=False):
    title: Required[str]
    description: Required[str]
    status: Required[Literal["enabled", "disabled"]]
    countries: list[str] | tuple[str, ...] | None
    languages: list[str] | tuple[str, ...] | None


class CustomerAgentHandoffUpdateRequestParam(TypedDict, total=False):
    mechanism: (
        Literal[
            "gorgias",
            "zendesk",
            "kustomer",
            "gladly",
            "inbox",
            "other_email_based",
            "fallback_message",
        ]
        | None
    )
    fallback_message: str | None
    handoff_message: str | None
    include_ticket_id: bool | None
    email_address: str | None


class CustomerAgentChannelUpdateRequestParam(TypedDict, total=False):
    enabled: bool | None


class CustomerAgentChannelsUpdateRequestParam(TypedDict, total=False):
    web_chat: CustomerAgentChannelUpdateRequestParam | None
    email: CustomerAgentChannelUpdateRequestParam | None
    sms: CustomerAgentChannelUpdateRequestParam | None
    whatsapp: CustomerAgentChannelUpdateRequestParam | None


class UpdateCustomerAgentAttributes(TypedDict, total=False):
    name: str | None
    tone_of_voice: CustomerAgentToneOfVoiceUpdateRequestParam | None
    escalation_rules: Sequence[CustomerAgentEscalationRuleRequestParam] | None
    communication_styles: Sequence[CustomerAgentCommunicationStyleRequestParam] | None
    handoff: CustomerAgentHandoffUpdateRequestParam | None
    channels: CustomerAgentChannelsUpdateRequestParam | None


class UpdateCustomerAgentConversationAttributes(TypedDict, total=False):
    status: Literal["closed"] | None
    customer: CustomerRequestParam | None


class UpdateCustomerAgentConversationRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    profile: str
