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


class ClickTrackingConsent(KlaviyoModel):
    consent: Annotated[
        str,
        Field(
            description="The consent status for the channel.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for the channel, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    created_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Channel-specific metadata containing additional information about the permission.",
            title="ClickTrackingConsentMetadata",
        ),
    ] = None
    can_receive: Annotated[
        bool,
        Field(description="Whether the profile can receive messages on this channel."),
    ]
    valid_until: Annotated[
        AwareDatetime | None,
        Field(
            description="Optional expiration date for the permission, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2024-02-21T20:07:38+00:00"],
        ),
    ] = None


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class DataSharingAndSellingConsent(KlaviyoModel):
    consent: Annotated[
        str,
        Field(
            description="The consent status for the channel.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for the channel, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    created_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Channel-specific metadata containing additional information about the permission.",
            title="DataSharingAndSellingConsentMetadata",
        ),
    ] = None
    can_receive: Annotated[
        bool,
        Field(description="Whether the profile can receive messages on this channel."),
    ]
    valid_until: Annotated[
        AwareDatetime | None,
        Field(
            description="Optional expiration date for the permission, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2024-02-21T20:07:38+00:00"],
        ),
    ] = None


class DiscountAffinityPredictiveAnalyticsPredictedRank(OpenStrEnum):
    """
    How often this profile has purchased with a discount or offer, relative to others in the account. One of Deal seeker, Mixed buyer, Full-price buyer, or Unknown (not enough history to estimate)
    """

    deal_seeker = "Deal seeker"
    full_price_buyer = "Full-price buyer"
    mixed_buyer = "Mixed buyer"
    unknown = "Unknown"


class DiscountAffinityPredictiveAnalytics(KlaviyoModel):
    predicted_rank: Annotated[
        DiscountAffinityPredictiveAnalyticsPredictedRank | None,
        Field(
            description="How often this profile has purchased with a discount or offer, relative to others in the account. One of Deal seeker, Mixed buyer, Full-price buyer, or Unknown (not enough history to estimate)",
            examples=["Deal seeker"],
            title="DiscountAffinityPredictiveAnalyticsPredictedRank",
        ),
    ] = None
    is_control: Annotated[
        bool | None,
        Field(
            description="Whether this profile is in the discount affinity holdout group. Holdout profiles are scored, but discount affinity isn't used to personalize their messages, so results can be measured",
            examples=[True],
        ),
    ] = None


class EmailMarketingListSuppression(KlaviyoModel):
    list_id: Annotated[
        str,
        Field(
            description="The ID of list to which the suppression applies.",
            examples=["Y6nRLr"],
        ),
    ]
    reason: Annotated[
        str,
        Field(
            description="The reason the profile was suppressed from the list.",
            examples=["USER_SUPPRESSED"],
        ),
    ]
    timestamp: Annotated[
        AwareDatetime,
        Field(
            description="The timestamp when the profile was suppressed from the list, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ]


class EmailMarketingSuppressionReason(OpenStrEnum):
    """
    The reason the profile was suppressed.
    """

    hard_bounce = "HARD_BOUNCE"
    invalid_email = "INVALID_EMAIL"
    spam_complaint = "SPAM_COMPLAINT"
    unsubscribe = "UNSUBSCRIBE"
    user_suppressed = "USER_SUPPRESSED"


class EmailMarketingSuppression(KlaviyoModel):
    reason: Annotated[
        EmailMarketingSuppressionReason,
        Field(
            description="The reason the profile was suppressed.",
            examples=["HARD_BOUNCE"],
            title="EmailMarketingSuppressionReason",
        ),
    ]
    timestamp: Annotated[
        AwareDatetime,
        Field(
            description="The timestamp when the profile was suppressed, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ]


class FlowEnum(RootModel[Literal["flow"]]):
    root: Annotated[Literal["flow"], Field(title="FlowEnum")]


class FlowResponseTriggerType(OpenStrEnum):
    """
    Corresponds to the object which triggered the flow.
    """

    added_to_list = "Added to List"
    date_based = "Date Based"
    low_inventory = "Low Inventory"
    metric = "Metric"
    price_drop = "Price Drop"
    unconfigured = "Unconfigured"


class FlowResponseAttributes(KlaviyoModel):
    name: str | None = None
    status: str | None = None
    archived: bool | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    trigger_type: Annotated[
        FlowResponseTriggerType | None,
        Field(
            description="Corresponds to the object which triggered the flow.",
            title="FlowResponseTriggerType",
        ),
    ] = None


class FlowActionResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")]
    id: str


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")]
    id: str


class ListRetrieveResponseOptInProcess(OpenStrEnum):
    """
    The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.
    """

    double_opt_in = "double_opt_in"
    single_opt_in = "single_opt_in"


class GetListRetrieveResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    opt_in_process: Annotated[
        ListRetrieveResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="ListRetrieveResponseOptInProcess",
        ),
    ] = None
    profile_count: int | None = None


class ListCreateQueryOptInProcess(StrEnum):
    """
    The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'. If not provided, uses account default.
    """

    double_opt_in = "double_opt_in"
    single_opt_in = "single_opt_in"


class ListCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ]
    opt_in_process: Annotated[
        ListCreateQueryOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'. If not provided, uses account default.",
            examples=["double_opt_in"],
            title="ListCreateQueryOptInProcess",
        ),
    ] = None


class ListEnum(RootModel[Literal["list"]]):
    root: Annotated[Literal["list"], Field(title="ListEnum")]


class ListListResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    opt_in_process: Annotated[
        ListRetrieveResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="ListListResponseOptInProcess",
        ),
    ] = None


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")]
    id: str


class ListPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ] = None
    opt_in_process: Annotated[
        ListRetrieveResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="ListPartialUpdateQueryOptInProcess",
        ),
    ] = None


class ListPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this list. Generated by Klaviyo.",
            examples=["Y6nRLr"],
        ),
    ] = None
    attributes: Annotated[
        ListPartialUpdateQueryAttributes,
        Field(title="ListPartialUpdateQueryAttributes"),
    ]


class ListRetrieveResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    opt_in_process: Annotated[
        ListRetrieveResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="ListRetrieveResponseOptInProcess",
        ),
    ] = None


class Links(KlaviyoModel):
    self: str


class OpenTrackingConsent(KlaviyoModel):
    consent: Annotated[
        str,
        Field(
            description="The consent status for the channel.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for the channel, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    created_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Channel-specific metadata containing additional information about the permission.",
            title="OpenTrackingConsentMetadata",
        ),
    ] = None
    can_receive: Annotated[
        bool,
        Field(description="Whether the profile can receive messages on this channel."),
    ]
    valid_until: Annotated[
        AwareDatetime | None,
        Field(
            description="Optional expiration date for the permission, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2024-02-21T20:07:38+00:00"],
        ),
    ] = None


class PatchListPartialUpdateResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    opt_in_process: Annotated[
        ListRetrieveResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="PatchListPartialUpdateResponseOptInProcess",
        ),
    ] = None


class PostListCreateResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(description="A helpful name to label the list", examples=["Newsletter"]),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the list was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    opt_in_process: Annotated[
        ListRetrieveResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="PostListCreateResponseOptInProcess",
        ),
    ] = None


class PredictiveAnalyticsRankedChannelAffinity(OpenStrEnum):
    """
    Enum for channel name return values used in the V3 API for channel affinity for the field `ranked_channel_affinity`.
    """

    email = "email"
    push = "push"
    sms = "sms"
    whatsapp = "whatsapp"


class PredictiveAnalytics(KlaviyoModel):
    historic_clv: Annotated[
        float | None,
        Field(
            description="Total value of all historically placed orders",
            examples=[93.87],
        ),
    ] = None
    predicted_clv: Annotated[
        float | None,
        Field(
            description="Predicted value of all placed orders in the next 365 days",
            examples=[27.24],
        ),
    ] = None
    total_clv: Annotated[
        float | None,
        Field(description="Sum of historic and predicted CLV", examples=[121.11]),
    ] = None
    historic_number_of_orders: Annotated[
        float | None, Field(description="Number of already placed orders", examples=[2])
    ] = None
    predicted_number_of_orders: Annotated[
        float | None,
        Field(
            description="Predicted number of placed orders in the next 365 days",
            examples=[0.54],
        ),
    ] = None
    average_days_between_orders: Annotated[
        float | None,
        Field(
            description="Average number of days between orders (None if only one order has been placed)",
            examples=[189],
        ),
    ] = None
    average_order_value: Annotated[
        float | None,
        Field(description="Average value of placed orders", examples=[46.94]),
    ] = None
    churn_probability: Annotated[
        float | None,
        Field(description="Probability the customer has churned", examples=[0.89]),
    ] = None
    expected_date_of_next_order: Annotated[
        AwareDatetime | None,
        Field(
            description="Expected date of next order, as calculated at the time of their most recent order",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    ranked_channel_affinity: Annotated[
        list[PredictiveAnalyticsRankedChannelAffinity] | None,
        Field(
            description="List of channels ranked by their predicted effectiveness for this profile, with the best channel being listed first at index 0",
            examples=[["sms", "email", "push"]],
        ),
    ] = None
    discount_affinity: Annotated[
        DiscountAffinityPredictiveAnalytics | None,
        Field(
            description="Discount affinity data for this profile. Included only for accounts eligible for discount affinity"
        ),
    ] = None


class ProfileEnum(RootModel[Literal["profile"]]):
    root: Annotated[Literal["profile"], Field(title="ProfileEnum")]


class ProfileLocation(KlaviyoModel):
    address1: Annotated[
        str | None,
        Field(description="First line of street address", examples=["89 E 42nd St"]),
    ] = None
    address2: Annotated[
        str | None,
        Field(description="Second line of street address", examples=["1st floor"]),
    ] = None
    city: Annotated[
        str | None, Field(description="City name", examples=["New York"])
    ] = None
    country: Annotated[
        str | None, Field(description="Country name", examples=["United States"])
    ] = None
    latitude: Annotated[
        str | float | None,
        Field(
            description="Latitude coordinate. We recommend providing a precision of four decimal places.",
            examples=["40.7128"],
        ),
    ] = None
    longitude: Annotated[
        str | float | None,
        Field(
            description="Longitude coordinate. We recommend providing a precision of four decimal places.",
            examples=["74.0060"],
        ),
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="Region within a country, such as state or province",
            examples=["NY"],
        ),
    ] = None
    zip: Annotated[str | None, Field(description="Zip code", examples=["10017"])] = None
    timezone: Annotated[
        str | None,
        Field(
            description="Time zone name. We recommend using time zones from the IANA Time Zone Database.",
            examples=["America/New_York"],
        ),
    ] = None
    ip: Annotated[
        str | None, Field(description="IP Address", examples=["127.0.0.1"])
    ] = None


class PushMarketing(KlaviyoModel):
    can_receive_push_marketing: Annotated[
        bool,
        Field(
            description="Whether or not this profile is subscribed to receive mobile push."
        ),
    ]
    consent: Annotated[
        str,
        Field(
            description="The consent status for mobile push marketing.",
            examples=["SUBSCRIBED"],
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the consent was last changed, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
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


class SMSMarketing(KlaviyoModel):
    can_receive_sms_marketing: Annotated[
        bool,
        Field(
            description="Whether or not this profile is subscribed to receive SMS marketing."
        ),
    ]
    consent: Annotated[
        str,
        Field(
            description="The consent status for SMS marketing.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for SMS marketing, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    method: Annotated[
        str | None,
        Field(
            description="The method by which the profile was subscribed to SMS marketing.",
            examples=["TEXT"],
        ),
    ] = None
    method_detail: Annotated[
        str | None,
        Field(
            description="Additional details about the method which the profile was subscribed to SMS marketing. This may be empty if no details were provided.",
            examples=["JOIN"],
        ),
    ] = ""
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the SMS consent record was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None


class SMSTransactional(KlaviyoModel):
    can_receive_sms_transactional: Annotated[
        bool,
        Field(
            description="Whether or not this profile is subscribed to receive transactional SMS."
        ),
    ]
    consent: Annotated[
        str,
        Field(
            description="The consent status for SMS Transactional.",
            examples=["SUBSCRIBED"],
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for Transactional SMS messaging , in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    method: Annotated[
        str | None,
        Field(
            description="The method by which the profile was subscribed to Transactional SMS messaging .",
            examples=["TEXT"],
        ),
    ] = None
    method_detail: Annotated[
        str | None,
        Field(
            description="Additional details about the method which the profile was subscribed to Transactional SMS messaging. This may be empty if no details were provided.",
            examples=["JOIN"],
        ),
    ] = ""
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the SMS consent record was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None


class SegmentEnum(RootModel[Literal["segment"]]):
    root: Annotated[Literal["segment"], Field(title="SegmentEnum")]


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


class TagResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")]
    id: str


class TagResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class CampaignResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")]
    id: str


class TagResponseRelationshipsCampaigns(KlaviyoModel):
    data: list[CampaignResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsFlows(KlaviyoModel):
    data: list[FlowResponseResource | FlowResourceIdentifier] | None = None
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


class WhatsappConversationalChannel(KlaviyoModel):
    consent: Annotated[
        str,
        Field(
            description="The consent status for the channel.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for the channel, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    created_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Channel-specific metadata containing additional information about the permission.",
            title="WhatsappConversationalChannelMetadata",
        ),
    ] = None
    can_receive: Annotated[
        bool,
        Field(description="Whether the profile can receive messages on this channel."),
    ]
    valid_until: Annotated[
        AwareDatetime | None,
        Field(
            description="Optional expiration date for the permission, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2024-02-21T20:07:38+00:00"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(description="Phone number to which the consent was granted for."),
    ] = None


class WhatsappMarketingChannel(KlaviyoModel):
    consent: Annotated[
        str,
        Field(
            description="The consent status for the channel.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for the channel, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    created_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Channel-specific metadata containing additional information about the permission.",
            title="WhatsappMarketingChannelMetadata",
        ),
    ] = None
    can_receive: Annotated[
        bool,
        Field(description="Whether the profile can receive messages on this channel."),
    ]
    valid_until: Annotated[
        AwareDatetime | None,
        Field(
            description="Optional expiration date for the permission, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2024-02-21T20:07:38+00:00"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(description="Phone number to which the consent was granted for."),
    ] = None


class WhatsappTransactionalChannel(KlaviyoModel):
    consent: Annotated[
        str,
        Field(
            description="The consent status for the channel.", examples=["SUBSCRIBED"]
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for the channel, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was last modified, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    created_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when the channel was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Channel-specific metadata containing additional information about the permission.",
            title="WhatsappTransactionalChannelMetadata",
        ),
    ] = None
    can_receive: Annotated[
        bool,
        Field(description="Whether the profile can receive messages on this channel."),
    ]
    valid_until: Annotated[
        AwareDatetime | None,
        Field(
            description="Optional expiration date for the permission, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2024-02-21T20:07:38+00:00"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(description="Phone number to which the consent was granted for."),
    ] = None


class EmailMarketing(KlaviyoModel):
    can_receive_email_marketing: Annotated[
        bool,
        Field(
            description="Whether or not this profile has implicit consent to receive email marketing. True if it does profile does not have any global suppressions."
        ),
    ]
    consent: Annotated[
        str,
        Field(
            description="The consent status for email marketing.",
            examples=["SUBSCRIBED"],
        ),
    ]
    consent_timestamp: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when consent was recorded or updated for email marketing, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    last_updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp when a field on the email marketing object was last modified.",
            examples=["2023-02-21T20:07:38+00:00"],
        ),
    ] = None
    method: Annotated[
        str | None,
        Field(
            description="The method by which the profile was subscribed to email marketing.",
            examples=["PREFERENCE_PAGE"],
        ),
    ] = None
    method_detail: Annotated[
        str | None,
        Field(
            description="Additional details about the method by which the profile was subscribed to email marketing. This may be empty if no details were provided.",
            examples=["mydomain.com/signup"],
        ),
    ] = ""
    custom_method_detail: Annotated[
        str | None,
        Field(
            description="Additional detail provided by the caller when the profile was subscribed. This may be empty if no details were provided.",
            examples=["marketing drive"],
        ),
    ] = None
    double_optin: Annotated[
        bool | None,
        Field(
            description="Whether the profile was subscribed to email marketing using a double opt-in.",
            examples=[True],
        ),
    ] = None
    suppression: Annotated[
        list[EmailMarketingSuppression] | None,
        Field(description="The global email marketing suppression for this profile."),
    ] = None
    list_suppressions: Annotated[
        list[EmailMarketingListSuppression] | None,
        Field(description="The list suppressions for this profile."),
    ] = None


class FlowResponseRelationshipsFlowActions(KlaviyoModel):
    data: list[FlowActionResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")]
    id: str


class FlowResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResponseResource | TagResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class FlowResponseRelationships(KlaviyoModel):
    flow_actions: Annotated[
        FlowResponseRelationshipsFlowActions | None,
        Field(alias="flow-actions", title="FlowResponseRelationshipsFlowActions"),
    ] = None
    tags: Annotated[
        FlowResponseRelationshipsTags | None,
        Field(title="FlowResponseRelationshipsTags"),
    ] = None


class FlowResponseResource(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str
    attributes: Annotated[FlowResponseAttributes, Field(title="FlowResponseAttributes")]
    relationships: Annotated[
        FlowResponseRelationships | None, Field(title="FlowResponseRelationships")
    ] = None
    links: Links


class GetFlowResponseCollection(KlaviyoModel):
    data: list[FlowResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetListFlowTriggersRelationshipsResponseCollection(KlaviyoModel):
    data: list[FlowResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: str


class GetListProfilesRelationshipsResponseCollection(KlaviyoModel):
    data: list[ProfileResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetListTagsRelationshipsResponseCollection(KlaviyoModel):
    data: list[TagResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagResponseCollection(KlaviyoModel):
    data: list[TagResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class ListCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    attributes: Annotated[
        ListCreateQueryAttributes, Field(title="ListCreateQueryAttributes")
    ]


class ListListResponseRelationshipsProfiles(KlaviyoModel):
    data: list[ListMemberResponseResource | ProfileResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class ListListResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class ListListResponseRelationshipsFlowTriggers(TagResponseRelationshipsFlows):
    pass


class ListListResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        ListListResponseRelationshipsProfiles | None,
        Field(title="ListListResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        ListListResponseRelationshipsTags | None,
        Field(title="ListListResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        ListListResponseRelationshipsFlowTriggers | None,
        Field(alias="flow-triggers", title="ListListResponseRelationshipsFlowTriggers"),
    ] = None


class ListListResponseResource(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this list. Generated by Klaviyo.",
            examples=["Y6nRLr"],
        ),
    ]
    attributes: Annotated[
        ListListResponseAttributes, Field(title="ListListResponseAttributes")
    ]
    relationships: Annotated[
        ListListResponseRelationships | None,
        Field(title="ListListResponseRelationships"),
    ] = None
    links: Links


class ListMemberResponseAttributes(KlaviyoModel):
    email: Annotated[
        str | None,
        Field(
            description="Individual's email address",
            examples=["sarah.mason@klaviyo-demo.com"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Individual's phone number in E.164 format",
            examples=["+15005550006"],
        ),
    ] = None
    external_id: Annotated[
        str | None,
        Field(
            description="A unique identifier used by customers to associate Klaviyo profiles with profiles in an external system, such as a point-of-sale system. Format varies based on the external system."
        ),
    ] = None
    first_name: Annotated[
        str | None, Field(description="Individual's first name", examples=["Sarah"])
    ] = None
    last_name: Annotated[
        str | None, Field(description="Individual's last name", examples=["Mason"])
    ] = None
    organization: Annotated[
        str | None,
        Field(
            description="Name of the company or organization within the company for whom the individual works",
            examples=["Example Corporation"],
        ),
    ] = None
    locale: Annotated[
        str | None,
        Field(
            description="The locale of the profile, in the IETF BCP 47 language tag format like (ISO 639-1/2)-(ISO 3166 alpha-2)",
            examples=["en-US"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(description="Individual's job title", examples=["Regional Manager"]),
    ] = None
    image: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a profile image",
            examples=[
                "https://images.pexels.com/photos/3760854/pexels-photo-3760854.jpeg"
            ],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the profile was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the profile was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    last_event_date: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time of the most recent event the triggered an update to the profile, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    location: ProfileLocation | None = None
    properties: Annotated[
        dict[str, Any] | None,
        Field(
            description="An object containing key/value pairs for any custom properties assigned to this profile",
            examples=[{"pseudonym": "Dr. Octopus"}],
            title="ListMemberResponseProperties",
        ),
    ] = None
    joined_group_at: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this profile most recently joined the list.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]


class ListMemberResponseRelationshipsLists(TagResponseRelationshipsLists):
    pass


class ListMemberResponseRelationshipsSegments(TagResponseRelationshipsSegments):
    pass


class PushTokenResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["push-token"], Field(title="PushTokenEnum")]
    id: str


class ListMemberResponseRelationshipsPushTokens(KlaviyoModel):
    data: list[PushTokenResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class ListMemberResponseRelationships(KlaviyoModel):
    lists: Annotated[
        ListMemberResponseRelationshipsLists | None,
        Field(title="ListMemberResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        ListMemberResponseRelationshipsSegments | None,
        Field(title="ListMemberResponseRelationshipsSegments"),
    ] = None
    push_tokens: Annotated[
        ListMemberResponseRelationshipsPushTokens | None,
        Field(alias="push-tokens", title="ListMemberResponseRelationshipsPushTokens"),
    ] = None


class ListMemberResponseResource(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ListMemberResponseAttributes, Field(title="ListMemberResponseAttributes")
    ]
    relationships: Annotated[
        ListMemberResponseRelationships | None,
        Field(title="ListMemberResponseRelationships"),
    ] = None
    links: Links


class ListMembersAddQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[ProfileResourceIdentifier]


class ListMembersDeleteQuery(ListMembersAddQuery):
    pass


class ListPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ListPartialUpdateQueryResource


class ListRetrieveResponseRelationshipsProfiles(ListListResponseRelationshipsProfiles):
    pass


class ListRetrieveResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class ListRetrieveResponseRelationshipsFlowTriggers(TagResponseRelationshipsFlows):
    pass


class ListRetrieveResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        ListRetrieveResponseRelationshipsProfiles | None,
        Field(title="ListRetrieveResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        ListRetrieveResponseRelationshipsTags | None,
        Field(title="ListRetrieveResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        ListRetrieveResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers", title="ListRetrieveResponseRelationshipsFlowTriggers"
        ),
    ] = None


class ListRetrieveResponseResource(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this list. Generated by Klaviyo.",
            examples=["Y6nRLr"],
        ),
    ]
    attributes: Annotated[
        ListRetrieveResponseAttributes, Field(title="ListRetrieveResponseAttributes")
    ]
    relationships: Annotated[
        ListRetrieveResponseRelationships | None,
        Field(title="ListRetrieveResponseRelationships"),
    ] = None
    links: Links


class PatchListPartialUpdateResponseRelationshipsProfiles(
    ListListResponseRelationshipsProfiles
):
    pass


class PatchListPartialUpdateResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class PatchListPartialUpdateResponseRelationshipsFlowTriggers(
    TagResponseRelationshipsFlows
):
    pass


class PatchListPartialUpdateResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        PatchListPartialUpdateResponseRelationshipsProfiles | None,
        Field(title="PatchListPartialUpdateResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        PatchListPartialUpdateResponseRelationshipsTags | None,
        Field(title="PatchListPartialUpdateResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        PatchListPartialUpdateResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers",
            title="PatchListPartialUpdateResponseRelationshipsFlowTriggers",
        ),
    ] = None


class PatchListPartialUpdateResponseData(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this list. Generated by Klaviyo.",
            examples=["Y6nRLr"],
        ),
    ]
    attributes: Annotated[
        PatchListPartialUpdateResponseAttributes,
        Field(title="PatchListPartialUpdateResponseAttributes"),
    ]
    relationships: Annotated[
        PatchListPartialUpdateResponseRelationships | None,
        Field(title="PatchListPartialUpdateResponseRelationships"),
    ] = None
    links: Links


class PatchListPartialUpdateResponse(KlaviyoModel):
    data: Annotated[
        PatchListPartialUpdateResponseData,
        Field(title="PatchListPartialUpdateResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostListCreateResponseRelationshipsProfiles(
    ListListResponseRelationshipsProfiles
):
    pass


class PostListCreateResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class PostListCreateResponseRelationshipsFlowTriggers(TagResponseRelationshipsFlows):
    pass


class PostListCreateResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        PostListCreateResponseRelationshipsProfiles | None,
        Field(title="PostListCreateResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        PostListCreateResponseRelationshipsTags | None,
        Field(title="PostListCreateResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        PostListCreateResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers",
            title="PostListCreateResponseRelationshipsFlowTriggers",
        ),
    ] = None


class PostListCreateResponseData(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this list. Generated by Klaviyo.",
            examples=["Y6nRLr"],
        ),
    ]
    attributes: Annotated[
        PostListCreateResponseAttributes,
        Field(title="PostListCreateResponseAttributes"),
    ]
    relationships: Annotated[
        PostListCreateResponseRelationships | None,
        Field(title="PostListCreateResponseRelationships"),
    ] = None
    links: Links


class PostListCreateResponse(KlaviyoModel):
    data: Annotated[
        PostListCreateResponseData, Field(title="PostListCreateResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PushChannel(KlaviyoModel):
    marketing: Annotated[
        PushMarketing | None,
        Field(description="The mobile push marketing subscription."),
    ] = None


class SMSChannel(KlaviyoModel):
    marketing: Annotated[
        SMSMarketing | None, Field(description="The SMS marketing subscription.")
    ] = None
    transactional: Annotated[
        SMSTransactional | None,
        Field(description="The SMS transactional subscription."),
    ] = None


class WhatsappChannel(KlaviyoModel):
    marketing: Annotated[
        WhatsappMarketingChannel | None,
        Field(description="The Whatsapp marketing subscription."),
    ] = None
    transactional: Annotated[
        WhatsappTransactionalChannel | None,
        Field(description="The Whatsapp transactional subscription."),
    ] = None
    conversational: Annotated[
        WhatsappConversationalChannel | None,
        Field(description="The Whatsapp conversational subscription."),
    ] = None


class EmailChannel(KlaviyoModel):
    marketing: Annotated[
        EmailMarketing | None, Field(description="The email marketing subscription.")
    ] = None
    open_tracking: Annotated[
        OpenTrackingConsent | None,
        Field(description="The email open tracking consent."),
    ] = None
    click_tracking: Annotated[
        ClickTrackingConsent | None,
        Field(description="The email click tracking consent."),
    ] = None


class GetListListResponseCollection(KlaviyoModel):
    data: list[ListListResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                TagResponseResource | FlowResponseResource, Field(discriminator="type")
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "flow", "tag")]
        ]
        | None
    ) = None


class GetListRetrieveResponseData(ListRetrieveResponseResource):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    attributes: Annotated[
        GetListRetrieveResponseAttributes,
        Field(title="GetListRetrieveResponseAttributes"),
    ]


class GetListRetrieveResponse(KlaviyoModel):
    data: Annotated[
        GetListRetrieveResponseData, Field(title="GetListRetrieveResponseData")
    ]
    included: (
        list[
            Annotated[
                TagResponseResource | FlowResponseResource, Field(discriminator="type")
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "flow", "tag")]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class ListCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ListCreateQueryResource


class Subscriptions(KlaviyoModel):
    email: Annotated[
        EmailChannel | None, Field(description="The email channel subscription.")
    ] = None
    sms: Annotated[
        SMSChannel | None, Field(description="The SMS channel subscription.")
    ] = None
    mobile_push: Annotated[
        PushChannel | None, Field(description="The mobile push channel subscription.")
    ] = None
    whatsapp: Annotated[
        WhatsappChannel | None, Field(description="The whatsapp channel subscription.")
    ] = None
    data_sharing_and_selling: Annotated[
        DataSharingAndSellingConsent | None,
        Field(description="The profile's data sharing and selling consent."),
    ] = None


class GetListMemberResponseCollectionAttributes(KlaviyoModel):
    email: Annotated[
        str | None,
        Field(
            description="Individual's email address",
            examples=["sarah.mason@klaviyo-demo.com"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Individual's phone number in E.164 format",
            examples=["+15005550006"],
        ),
    ] = None
    external_id: Annotated[
        str | None,
        Field(
            description="A unique identifier used by customers to associate Klaviyo profiles with profiles in an external system, such as a point-of-sale system. Format varies based on the external system."
        ),
    ] = None
    first_name: Annotated[
        str | None, Field(description="Individual's first name", examples=["Sarah"])
    ] = None
    last_name: Annotated[
        str | None, Field(description="Individual's last name", examples=["Mason"])
    ] = None
    organization: Annotated[
        str | None,
        Field(
            description="Name of the company or organization within the company for whom the individual works",
            examples=["Example Corporation"],
        ),
    ] = None
    locale: Annotated[
        str | None,
        Field(
            description="The locale of the profile, in the IETF BCP 47 language tag format like (ISO 639-1/2)-(ISO 3166 alpha-2)",
            examples=["en-US"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(description="Individual's job title", examples=["Regional Manager"]),
    ] = None
    image: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a profile image",
            examples=[
                "https://images.pexels.com/photos/3760854/pexels-photo-3760854.jpeg"
            ],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the profile was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the profile was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    last_event_date: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time of the most recent event the triggered an update to the profile, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    location: ProfileLocation | None = None
    properties: Annotated[
        dict[str, Any] | None,
        Field(
            description="An object containing key/value pairs for any custom properties assigned to this profile",
            examples=[{"pseudonym": "Dr. Octopus"}],
            title="ListMemberResponseProperties",
        ),
    ] = None
    joined_group_at: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this profile most recently joined the list.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    subscriptions: Subscriptions | None = None
    predictive_analytics: PredictiveAnalytics | None = None
    hashed_email: Annotated[
        str | None,
        Field(
            description="Lowercase hex SHA-256 hash of the individual's email address, trimmed and lowercased before hashing",
            examples=[
                "e4b42fb3f813e47f4a184542114582bf163da3c3838eea8ced2a415940d9a41f"
            ],
        ),
    ] = None
    hashed_phone_number: Annotated[
        str | None,
        Field(
            description="Lowercase hex SHA-256 hash of the individual's phone number, reduced to its digits with leading zeros removed before hashing",
            examples=[
                "af411f76144cfd1ee066118bf8f893b6f89652a547c34c4cebfc2baaf879a296"
            ],
        ),
    ] = None


class GetListMemberResponseCollectionItem(ListMemberResponseResource):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        GetListMemberResponseCollectionAttributes,
        Field(title="GetListMemberResponseCollectionAttributes"),
    ]


class GetListMemberResponseCollection(KlaviyoModel):
    data: list[GetListMemberResponseCollectionItem]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
