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


class EventEnum(RootModel[Literal["event"]]):
    root: Annotated[Literal["event"], Field(title="EventEnum")]


class EventResponseAttributes(KlaviyoModel):
    timestamp: Annotated[
        int | None, Field(description="Event timestamp in seconds")
    ] = None
    event_properties: Annotated[
        dict[str, Any] | None,
        Field(
            description="Event properties, can include identifiers and extra properties",
            title="EventResponseEventProperties",
        ),
    ] = None
    datetime: Annotated[
        AwareDatetime | None,
        Field(
            description="Event timestamp in ISO8601 format (YYYY-MM-DDTHH:MM:SS+hh:mm)",
            examples=["2022-11-08T01:23:45+00:00"],
        ),
    ] = None
    uuid: Annotated[
        str | None,
        Field(
            description="A unique identifier for the event, this can be used as a cursor in pagination"
        ),
    ] = None


class AttributionResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["attribution"], Field(title="AttributionEnum")]
    id: str


class FlowEnum(RootModel[Literal["flow"]]):
    root: Annotated[Literal["flow"], Field(title="FlowEnum")]


class FlowMessageEnum(RootModel[Literal["flow-message"]]):
    root: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")]


class MetricCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(
            description="Name of the event. Must be less than 128 characters.",
            examples=["Viewed Product"],
        ),
    ]
    service: Annotated[
        str | None,
        Field(
            description="This is for advanced usage. For api requests, this should use the default, which is set to api."
        ),
    ] = None


class MetricEnum(RootModel[Literal["metric"]]):
    root: Annotated[Literal["metric"], Field(title="MetricEnum")]


class MetricResponseMetricType(OpenStrEnum):
    """
    Profile metrics have individual events available through the Events API. Aggregate metrics are pre-aggregated counts with no individual events.
    """

    aggregate = "Aggregate"
    profile = "Profile"


class MetricResponseAttributes(KlaviyoModel):
    metric_type: Annotated[
        MetricResponseMetricType,
        Field(
            description="Profile metrics have individual events available through the Events API. Aggregate metrics are pre-aggregated counts with no individual events.",
            title="MetricResponseMetricType",
        ),
    ]
    name: Annotated[str | None, Field(description="The name of the metric")] = None
    created: Annotated[
        str | None,
        Field(
            description="Creation time in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)"
        ),
    ] = None
    updated: Annotated[
        str | None,
        Field(
            description="Last updated time in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)"
        ),
    ] = None
    integration: Annotated[
        dict[str, Any] | None,
        Field(
            description="The integration associated with the event",
            title="MetricResponseIntegration",
        ),
    ] = None


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")]
    id: str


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


class PatchIdentifiers(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    append: Annotated[dict[str, Any] | None, Field(title="PatchIdentifiersAppend")] = (
        None
    )
    unappend: Annotated[
        dict[str, Any] | None, Field(title="PatchIdentifiersUnappend")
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


class ProfileMetaPatchProperties(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    append: Annotated[
        dict[str, Any] | None,
        Field(
            description="Append a simple value or values to this property array",
            examples=[{"skus": "92538"}],
            title="ProfileMetaPatchPropertiesAppend",
        ),
    ] = None
    unappend: Annotated[
        dict[str, Any] | None,
        Field(
            description="Remove a simple value or values from this property array",
            examples=[{"skus": "40571"}],
            title="ProfileMetaPatchPropertiesUnappend",
        ),
    ] = None
    unset: Annotated[
        str | list[str] | None,
        Field(
            description="Remove a key or keys (and their values) completely from properties",
            examples=["skus"],
        ),
    ] = None


class ProfileResponseAttributes(KlaviyoModel):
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
            title="ProfileResponseProperties",
        ),
    ] = None


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")]
    id: str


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


class EventResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["event"], Field(title="EventEnum")]
    id: str


class AttributionResponseRelationshipsEvent(KlaviyoModel):
    data: Annotated[
        EventResponseResource | EventResourceIdentifier | None,
        Field(title="EventResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class AttributionResponseRelationshipsAttributedEvent(
    AttributionResponseRelationshipsEvent
):
    pass


class CampaignResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")]
    id: str


class AttributionResponseRelationshipsCampaign(KlaviyoModel):
    data: Annotated[
        CampaignResourceIdentifier | None, Field(title="CampaignResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class CampaignMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign-message"], Field(title="CampaignMessageEnum")]
    id: str


class AttributionResponseRelationshipsCampaignMessage(KlaviyoModel):
    data: Annotated[
        CampaignMessageResourceIdentifier | None,
        Field(title="CampaignMessageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class AttributionResponseRelationshipsFlow(KlaviyoModel):
    data: Annotated[
        FlowResourceIdentifier | None, Field(title="FlowResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class FlowMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")]
    id: str


class AttributionResponseRelationshipsFlowMessage(KlaviyoModel):
    data: Annotated[
        FlowMessageResourceIdentifier | None,
        Field(title="FlowMessageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class AttributionResponseRelationshipsFlowMessageVariation(
    AttributionResponseRelationshipsFlowMessage
):
    pass


class AttributionResponseRelationships(KlaviyoModel):
    event: Annotated[
        AttributionResponseRelationshipsEvent | None,
        Field(title="AttributionResponseRelationshipsEvent"),
    ] = None
    attributed_event: Annotated[
        AttributionResponseRelationshipsAttributedEvent | None,
        Field(
            alias="attributed-event",
            title="AttributionResponseRelationshipsAttributedEvent",
        ),
    ] = None
    campaign: Annotated[
        AttributionResponseRelationshipsCampaign | None,
        Field(title="AttributionResponseRelationshipsCampaign"),
    ] = None
    campaign_message: Annotated[
        AttributionResponseRelationshipsCampaignMessage | None,
        Field(
            alias="campaign-message",
            title="AttributionResponseRelationshipsCampaignMessage",
        ),
    ] = None
    flow: Annotated[
        AttributionResponseRelationshipsFlow | None,
        Field(title="AttributionResponseRelationshipsFlow"),
    ] = None
    flow_message: Annotated[
        AttributionResponseRelationshipsFlowMessage | None,
        Field(
            alias="flow-message", title="AttributionResponseRelationshipsFlowMessage"
        ),
    ] = None
    flow_message_variation: Annotated[
        AttributionResponseRelationshipsFlowMessageVariation | None,
        Field(
            alias="flow-message-variation",
            title="AttributionResponseRelationshipsFlowMessageVariation",
        ),
    ] = None


class AttributionResponseResource(KlaviyoModel):
    type: Annotated[Literal["attribution"], Field(title="AttributionEnum")]
    id: Annotated[
        str,
        Field(
            description="The ID of the attribution",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    relationships: Annotated[
        AttributionResponseRelationships | None,
        Field(title="AttributionResponseRelationships"),
    ] = None
    links: Links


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


class EventProfileCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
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
    anonymous_id: str | None = None
    field_kx: Annotated[
        str | None,
        Field(
            alias="_kx",
            description="Also known as the `exchange_id`, this is an encrypted identifier used for identifying a\nprofile by Klaviyo's web tracking.\n\nYou can use this field as a filter when retrieving profiles via the Get Profiles endpoint.",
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
    location: ProfileLocation | None = None
    properties: Annotated[
        dict[str, Any] | None,
        Field(
            description="An object containing key/value pairs for any custom properties assigned to this profile",
            examples=[{"pseudonym": "Dr. Octopus"}],
            title="EventProfileCreateQueryProperties",
        ),
    ] = None


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")]
    id: str


class EventResponseRelationshipsProfile(KlaviyoModel):
    data: Annotated[
        ProfileResponseResource | ProfileResourceIdentifier | None,
        Field(title="ProfileResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class MetricResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["metric"], Field(title="MetricEnum")]
    id: str


class EventResponseRelationshipsMetric(KlaviyoModel):
    data: Annotated[
        MetricResponseResource | MetricResourceIdentifier | None,
        Field(title="MetricResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class EventResponseRelationshipsAttributions(KlaviyoModel):
    data: list[AttributionResponseResource | AttributionResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class EventResponseRelationships(KlaviyoModel):
    profile: Annotated[
        EventResponseRelationshipsProfile | None,
        Field(title="EventResponseRelationshipsProfile"),
    ] = None
    metric: Annotated[
        EventResponseRelationshipsMetric | None,
        Field(title="EventResponseRelationshipsMetric"),
    ] = None
    attributions: Annotated[
        EventResponseRelationshipsAttributions | None,
        Field(title="EventResponseRelationshipsAttributions"),
    ] = None


class EventResponseResource(KlaviyoModel):
    type: Annotated[Literal["event"], Field(title="EventEnum")] = "event"
    id: Annotated[str, Field(description="The Event ID")]
    attributes: Annotated[
        EventResponseAttributes, Field(title="EventResponseAttributes")
    ]
    relationships: Annotated[
        EventResponseRelationships | None, Field(title="EventResponseRelationships")
    ] = None
    links: Links


class GetEventMetricRelationshipResponse(KlaviyoModel):
    data: Annotated[MetricResourceIdentifier, Field(title="MetricResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetEventProfileRelationshipResponse(KlaviyoModel):
    data: Annotated[ProfileResourceIdentifier, Field(title="ProfileResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class MetricCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["metric"], Field(title="MetricEnum")] = "metric"
    attributes: Annotated[
        MetricCreateQueryAttributes, Field(title="MetricCreateQueryAttributes")
    ]


class MetricResponseRelationshipsFlowTriggers(KlaviyoModel):
    data: list[FlowResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class MetricResponseRelationships(KlaviyoModel):
    flow_triggers: Annotated[
        MetricResponseRelationshipsFlowTriggers | None,
        Field(alias="flow-triggers", title="MetricResponseRelationshipsFlowTriggers"),
    ] = None


class MetricResponseResource(KlaviyoModel):
    type: Annotated[Literal["metric"], Field(title="MetricEnum")] = "metric"
    id: Annotated[str, Field(description="The Metric ID")]
    attributes: Annotated[
        MetricResponseAttributes, Field(title="MetricResponseAttributes")
    ]
    relationships: Annotated[
        MetricResponseRelationships | None, Field(title="MetricResponseRelationships")
    ] = None
    links: Links


class OnsiteProfileCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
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
    anonymous_id: str | None = None
    field_kx: Annotated[
        str | None,
        Field(
            alias="_kx",
            description="Also known as the `exchange_id`, this is an encrypted identifier used for identifying a\nprofile by Klaviyo's web tracking.\n\nYou can use this field as a filter when retrieving profiles via the Get Profiles endpoint.",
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
    location: ProfileLocation | None = None
    properties: Annotated[
        dict[str, Any] | None,
        Field(
            description="An object containing key/value pairs for any custom properties assigned to this profile",
            examples=[{"pseudonym": "Dr. Octopus"}],
            title="OnsiteProfileCreateQueryProperties",
        ),
    ] = None


class OnsiteProfileMeta(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    patch_properties: Annotated[
        ProfileMetaPatchProperties | None,
        Field(
            description="Specify one or more patch operations to apply to existing property data",
            examples=[{"append": {"skus": "92538"}}],
        ),
    ] = None
    patch_identifiers: Annotated[
        PatchIdentifiers | None,
        Field(
            description="Specify one or more patch operations to apply to existing identifier data. Currently only `email` is supported, and it is used to add or remove secondary email addresses on a profile.",
            examples=[
                {"append": {"email": ["example@test.com", "another@example.com"]}}
            ],
        ),
    ] = None


class ProfileResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")]
    id: str


class ProfileResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class PushTokenResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["push-token"], Field(title="PushTokenEnum")]
    id: str


class ProfileResponseRelationshipsPushTokens(KlaviyoModel):
    data: list[PushTokenResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class ProfileResponseRelationships(KlaviyoModel):
    lists: Annotated[
        ProfileResponseRelationshipsLists | None,
        Field(title="ProfileResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        ProfileResponseRelationshipsSegments | None,
        Field(title="ProfileResponseRelationshipsSegments"),
    ] = None
    push_tokens: Annotated[
        ProfileResponseRelationshipsPushTokens | None,
        Field(alias="push-tokens", title="ProfileResponseRelationshipsPushTokens"),
    ] = None


class ProfileResponseResource(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ProfileResponseAttributes, Field(title="ProfileResponseAttributes")
    ]
    relationships: Annotated[
        ProfileResponseRelationships | None, Field(title="ProfileResponseRelationships")
    ] = None
    links: Links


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


class BaseEventCreateQueryBulkEntryMetric(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: MetricCreateQueryResource


class BaseEventCreateQueryBulkEntryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    properties: Annotated[
        dict[str, Any],
        Field(
            description="Properties of this event (must not exceed 400 properties). The size of the event payload must not exceed 5 MB,\nand each string cannot be larger than 100 KB. For a full list of data limits on event payloads,\nsee [Limitations](https://developers.klaviyo.com/en/reference/events_api_overview#limitations).\n\nNote any top-level property that is not an object can be\nused to create segments. The `$extra` property records any\nnon-segmentable values that can be referenced later, e.g., HTML templates are\nuseful on a segment but are not used to create a segment.",
            examples=[
                {
                    "Brand": "Kids Book",
                    "ProductID": 1111,
                    "ProductName": "Winnie the Pooh",
                }
            ],
            title="BaseEventCreateQueryBulkEntryProperties",
        ),
    ]
    time: Annotated[
        AwareDatetime | None,
        Field(
            description="When this event occurred. By default, the time the request was received will be used.\nThe time is truncated to the second. The time must be after the year 1990 and can only\nbe up to 1 year in the future.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    value: Annotated[
        float | None,
        Field(
            description="A numeric, monetary value to associate with this event. For example, the dollar amount of a purchase.",
            examples=[9.99],
        ),
    ] = None
    value_currency: Annotated[
        str | None,
        Field(
            description="The ISO 4217 currency code of the value associated with the event.",
            examples=["USD"],
        ),
    ] = None
    backfill: Annotated[
        bool | None,
        Field(
            description="When true, the event is recorded but does NOT trigger flows. Use this when backfilling\nhistorical events so existing flow definitions do not re-fire on events that already\nfired in the past."
        ),
    ] = False
    metric: Annotated[
        BaseEventCreateQueryBulkEntryMetric,
        Field(title="BaseEventCreateQueryBulkEntryMetric"),
    ]
    unique_id: Annotated[
        str | None,
        Field(
            description="A unique identifier for an event. If a unique_id is repeated for the same profile and metric,\nthe request will fail and no events will be processed. If this field is not\npresent, this field will use the time to the second. Using the default, this limits only one\nevent per profile per second."
        ),
    ] = None


class BaseEventCreateQueryBulkEntryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["event"], Field(title="EventEnum")] = "event"
    attributes: Annotated[
        BaseEventCreateQueryBulkEntryAttributes,
        Field(title="BaseEventCreateQueryBulkEntryAttributes"),
    ]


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


class EventCreateQueryV2ResourceMetric(BaseEventCreateQueryBulkEntryMetric):
    pass


class EventProfileCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo."
        ),
    ] = None
    attributes: Annotated[
        EventProfileCreateQueryAttributes,
        Field(title="EventProfileCreateQueryAttributes"),
    ]
    meta: OnsiteProfileMeta | None = None


class EventsBulkCreateQueryEvents(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[BaseEventCreateQueryBulkEntryResource]


class GetEventResponseCollection(KlaviyoModel):
    data: list[EventResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                MetricResponseResource
                | ProfileResponseResource
                | AttributionResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "attribution", "metric", "profile")
            ]
        ]
        | None
    ) = None


class GetEventResponse(KlaviyoModel):
    data: EventResponseResource
    included: (
        list[
            Annotated[
                MetricResponseResource
                | ProfileResponseResource
                | AttributionResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "attribution", "metric", "profile")
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMetricResponse(KlaviyoModel):
    data: Annotated[MetricResponseResource, Field(title="GetMetricResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class OnsiteProfileCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo."
        ),
    ] = None
    attributes: Annotated[
        OnsiteProfileCreateQueryAttributes,
        Field(title="OnsiteProfileCreateQueryAttributes"),
    ]
    meta: OnsiteProfileMeta | None = None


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


class EventCreateQueryV2ResourceProfile(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: EventProfileCreateQueryResource


class EventCreateQueryV2ResourceAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    properties: Annotated[
        dict[str, Any],
        Field(
            description="Properties of this event (must not exceed 400 properties). The size of the event payload must not exceed 5 MB,\nand each string cannot be larger than 100 KB. For a full list of data limits on event payloads,\nsee [Limitations](https://developers.klaviyo.com/en/reference/events_api_overview#limitations).\n\nNote any top-level property that is not an object can be\nused to create segments. The `$extra` property records any\nnon-segmentable values that can be referenced later, e.g., HTML templates are\nuseful on a segment but are not used to create a segment.",
            examples=[
                {
                    "Brand": "Kids Book",
                    "ProductID": 1111,
                    "ProductName": "Winnie the Pooh",
                }
            ],
            title="EventCreateQueryV2ResourceProperties",
        ),
    ]
    time: Annotated[
        AwareDatetime | None,
        Field(
            description="When this event occurred. By default, the time the request was received will be used.\nThe time is truncated to the second. The time must be after the year 1990 and can only\nbe up to 1 year in the future.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    value: Annotated[
        float | None,
        Field(
            description="A numeric, monetary value to associate with this event. For example, the dollar amount of a purchase.",
            examples=[9.99],
        ),
    ] = None
    value_currency: Annotated[
        str | None,
        Field(
            description="The ISO 4217 currency code of the value associated with the event.",
            examples=["USD"],
        ),
    ] = None
    unique_id: Annotated[
        str | None,
        Field(
            description="A unique identifier for an event. If the unique_id is repeated for the same\nprofile and metric, only the first processed event will be recorded. If this is not\npresent, this will use the time to the second. Using the default, this limits only one\nevent per profile per second."
        ),
    ] = None
    backfill: Annotated[
        bool | None,
        Field(
            description="When true, the event is recorded but does NOT trigger flows. Use this when backfilling\nhistorical events so existing flow definitions do not re-fire on events that already\nfired in the past."
        ),
    ] = False
    metric: Annotated[
        EventCreateQueryV2ResourceMetric,
        Field(title="EventCreateQueryV2ResourceMetric"),
    ]
    profile: Annotated[
        EventCreateQueryV2ResourceProfile,
        Field(title="EventCreateQueryV2ResourceProfile"),
    ]


class EventCreateQueryV2Resource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["event"], Field(title="EventEnum")] = "event"
    attributes: Annotated[
        EventCreateQueryV2ResourceAttributes,
        Field(title="EventCreateQueryV2ResourceAttributes"),
    ]


class EventsBulkCreateQueryProfile(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: OnsiteProfileCreateQueryResource


class EventsBulkCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    backfill: Annotated[
        bool | None,
        Field(
            description="When true, the event is recorded but does NOT trigger flows. Use this when backfilling\nhistorical events so existing flow definitions do not re-fire on events that already\nfired in the past."
        ),
    ] = False
    profile: Annotated[
        EventsBulkCreateQueryProfile, Field(title="EventsBulkCreateQueryProfile")
    ]
    events: Annotated[
        EventsBulkCreateQueryEvents, Field(title="EventsBulkCreateQueryEvents")
    ]


class EventsBulkCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["event-bulk-create"], Field(title="EventBulkCreateEnum")
    ] = "event-bulk-create"
    attributes: Annotated[
        EventsBulkCreateQueryAttributes, Field(title="EventsBulkCreateQueryAttributes")
    ]


class GetProfileResponseAttributes(KlaviyoModel):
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
            title="ProfileResponseProperties",
        ),
    ] = None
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


class GetProfileResponseData(ProfileResponseResource):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        GetProfileResponseAttributes, Field(title="GetProfileResponseAttributes")
    ]


class GetProfileResponse(KlaviyoModel):
    data: Annotated[GetProfileResponseData, Field(title="GetProfileResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class EventCreateQueryV2(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: EventCreateQueryV2Resource


class EventsBulkCreateJobEventsBulkCreate(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[EventsBulkCreateQueryResource]


class EventsBulkCreateJobAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    events_bulk_create: Annotated[
        EventsBulkCreateJobEventsBulkCreate,
        Field(alias="events-bulk-create", title="EventsBulkCreateJobEventsBulkCreate"),
    ]


class EventsBulkCreateJobResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["event-bulk-create-job"], Field(title="EventBulkCreateJobEnum")
    ] = "event-bulk-create-job"
    attributes: Annotated[
        EventsBulkCreateJobAttributes, Field(title="EventsBulkCreateJobAttributes")
    ]


class EventsBulkCreateJob(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: EventsBulkCreateJobResource
