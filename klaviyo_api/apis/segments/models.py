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


class AlltimeDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="AlltimeDateFilterType")]
    operator: Annotated[
        Literal["alltime"],
        Field(
            description="Operators for alltime date filters.",
            title="AlltimeDateFilterOperator",
        ),
    ]


class AlltimeUntilNowDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="AlltimeUntilNowDateFilterType")]
    operator: Annotated[
        Literal["alltime-until-now"],
        Field(
            description="Operators for alltime-until-now date filters.",
            title="AlltimeUntilNowDateFilterOperator",
        ),
    ]


class AnniversaryDateFilterOperator(OpenStrEnum):
    """
    Operators for anniversary date filters.
    """

    anniversary = "anniversary"
    anniversary_month = "anniversary-month"


class AnniversaryDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="AnniversaryDateFilterType")]
    operator: Annotated[
        AnniversaryDateFilterOperator,
        Field(
            description="Operators for anniversary date filters.",
            title="AnniversaryDateFilterOperator",
        ),
    ]


class BackInStockMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="BackInStockMethodFilterField")]
    method: Annotated[
        Literal["back_in_stock"], Field(title="BackInStockMethodFilterMethod")
    ]


class BooleanFilter(KlaviyoModel):
    type: Annotated[Literal["boolean"], Field(title="BooleanFilterType")]
    operator: Annotated[
        Literal["equals"],
        Field(
            description="Operators for boolean filters.", title="BooleanFilterOperator"
        ),
    ]
    value: bool


class BulkRemoveMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="BulkRemoveMethodFilterField")]
    method: Annotated[
        Literal["bulk_remove"], Field(title="BulkRemoveMethodFilterMethod")
    ]


class CalendarDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="CalendarDateFilterType")]
    operator: Annotated[
        Literal["calendar-month"],
        Field(
            description="Operators for calendar date filters.",
            title="CalendarDateFilterOperator",
        ),
    ]
    value: int


class CarrierDeactivationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="CarrierDeactivationMethodFilterField")
    ]
    method: Annotated[
        Literal["carrier_deactivation"],
        Field(title="CarrierDeactivationMethodFilterMethod"),
    ]


class CheckoutMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="CheckoutMethodFilterField")]
    method: Annotated[Literal["checkout"], Field(title="CheckoutMethodFilterMethod")]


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


class ConstantContactIntegrationFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="ConstantContactIntegrationFilterType")
    ]
    operator: Annotated[
        Literal["in"], Field(title="ConstantContactIntegrationFilterOperator")
    ]
    value: list[Literal["constant_contact"]]


class ConstantContactIntegrationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ConstantContactIntegrationMethodFilterField")
    ]
    method: Annotated[
        Literal["integration"],
        Field(title="ConstantContactIntegrationMethodFilterMethod"),
    ]
    filter: ConstantContactIntegrationFilter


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


class DataWarehouseImportMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="DataWarehouseImportMethodFilterField")
    ]
    method: Annotated[
        Literal["data_warehouse_import"],
        Field(title="DataWarehouseImportMethodFilterMethod"),
    ]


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


class DoubleOptinFilter(KlaviyoModel):
    field: Annotated[Literal["is_double_opt_in"], Field(title="DoubleOptinFilterField")]
    filter: BooleanFilter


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


class EqualsStringFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="EqualsStringFilterType")]
    operator: Annotated[Literal["equals"], Field(title="EqualsStringFilterOperator")]
    value: Annotated[str | None, Field(...)]


class ExistenceOperatorExistenceFilterOperator(OpenStrEnum):
    """
    Operators for existence filters.
    """

    is_set = "is-set"
    not_set = "not-set"


class ExistenceOperatorExistenceFilter(KlaviyoModel):
    type: Annotated[
        Literal["existence"], Field(title="ExistenceOperatorExistenceFilterType")
    ]
    operator: Annotated[
        ExistenceOperatorExistenceFilterOperator,
        Field(
            description="Operators for existence filters.",
            title="ExistenceOperatorExistenceFilterOperator",
        ),
    ]


class FailedAgeGateMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="FailedAgeGateMethodFilterField")]
    method: Annotated[
        Literal["failed_age_gate"], Field(title="FailedAgeGateMethodFilterMethod")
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


class GreaterThanPositiveNumericFilter(KlaviyoModel):
    type: Annotated[
        Literal["numeric"], Field(title="GreaterThanPositiveNumericFilterType")
    ]
    operator: Annotated[
        Literal["greater-than"], Field(title="GreaterThanPositiveNumericFilterOperator")
    ]
    value: int | float


class HasEmailMarketing(KlaviyoModel):
    subscription: Annotated[
        Literal["any"], Field(title="HasEmailMarketingSubscription")
    ]
    filters: Any | None = None


class HasEmailMarketingNeverSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["never_subscribed"],
        Field(title="HasEmailMarketingNeverSubscribedSubscription"),
    ]
    filters: Any | None = None


class ImplicitlyOrExplicitlyReachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_or_explicitly_reachable"],
        Field(title="ImplicitlyOrExplicitlyReachableReachableStatus"),
    ]


class ImplicitlyOrExplicitlyUnreachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_or_explicitly_unreachable"],
        Field(title="ImplicitlyOrExplicitlyUnreachableReachableStatus"),
    ]


class ImplicitlyReachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_reachable"],
        Field(title="ImplicitlyReachableReachableStatus"),
    ]


class ImplicitlyUnreachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_unreachable"],
        Field(title="ImplicitlyUnreachableReachableStatus"),
    ]


class InStringArrayFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="InStringArrayFilterType")]
    operator: Annotated[Literal["in"], Field(title="InStringArrayFilterOperator")]
    value: list[str]


class InboundMessageMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="InboundMessageMethodFilterField")]
    method: Annotated[
        Literal["inbound_message"], Field(title="InboundMessageMethodFilterMethod")
    ]


class IntegerFilterOperator(OpenStrEnum):
    """
    Operators for numeric filters.
    """

    equals = "equals"
    greater_than = "greater-than"
    greater_than_or_equal = "greater-than-or-equal"
    less_than = "less-than"
    less_than_or_equal = "less-than-or-equal"
    not_equals = "not-equals"


class IntegerFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="IntegerFilterType")]
    operator: Annotated[
        IntegerFilterOperator,
        Field(
            description="Operators for numeric filters.", title="IntegerFilterOperator"
        ),
    ]
    value: int


class IsSetExistenceFilter(KlaviyoModel):
    type: Annotated[Literal["existence"], Field(title="IsSetExistenceFilterType")]
    operator: Annotated[Literal["is-set"], Field(title="IsSetExistenceFilterOperator")]


class LessThanPositiveNumericFilter(KlaviyoModel):
    type: Annotated[
        Literal["numeric"], Field(title="LessThanPositiveNumericFilterType")
    ]
    operator: Annotated[
        Literal["less-than"], Field(title="LessThanPositiveNumericFilterOperator")
    ]
    value: int | float


class ListContainsOperatorListContainsFilterOperator(OpenStrEnum):
    """
    Operators for list contains filters.
    """

    contains = "contains"
    not_contains = "not-contains"


class ListContainsOperatorListContainsFilter(KlaviyoModel):
    type: Annotated[
        Literal["list"], Field(title="ListContainsOperatorListContainsFilterType")
    ]
    operator: Annotated[
        ListContainsOperatorListContainsFilterOperator,
        Field(
            description="Operators for list contains filters.",
            title="ListContainsOperatorListContainsFilterOperator",
        ),
    ]
    value: Annotated[int | str | None, Field(...)]


class ListEnum(RootModel[Literal["list"]]):
    root: Annotated[Literal["list"], Field(title="ListEnum")]


class ListLengthFilterOperator(OpenStrEnum):
    """
    Operators for list length filters.
    """

    length_equals = "length-equals"
    length_greater_than = "length-greater-than"
    length_greater_than_or_equal = "length-greater-than-or-equal"
    length_less_than = "length-less-than"
    length_less_than_or_equal = "length-less-than-or-equal"


class ListLengthFilter(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListLengthFilterType")]
    operator: Annotated[
        ListLengthFilterOperator,
        Field(
            description="Operators for list length filters.",
            title="ListLengthFilterOperator",
        ),
    ]
    value: int


class ListSetFilterOperator(OpenStrEnum):
    """
    Operators for list contains set filters.
    """

    contains_all = "contains-all"
    contains_any = "contains-any"
    not_contains_all = "not-contains-all"
    not_contains_any = "not-contains-any"


class ListSetFilter(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListSetFilterType")]
    operator: Annotated[
        ListSetFilterOperator,
        Field(
            description="Operators for list contains set filters.",
            title="ListSetFilterOperator",
        ),
    ]
    value: list[str]


class ListSubstringFilterOperator(OpenStrEnum):
    """
    Operators for list substring filters.
    """

    contains_substring = "contains-substring"
    not_contains_substring = "not-contains-substring"


class ListSubstringFilter(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListSubstringFilterType")]
    operator: Annotated[
        ListSubstringFilterOperator,
        Field(
            description="Operators for list substring filters.",
            title="ListSubstringFilterOperator",
        ),
    ]
    value: Annotated[str | None, Field(...)]


class MailboxProviderMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="MailboxProviderMethodFilterField")]
    method: Annotated[
        Literal["mailbox_provider"], Field(title="MailboxProviderMethodFilterMethod")
    ]


class ManualAddManualMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ManualAddManualMethodFilterField")]
    method: Annotated[
        Literal["manual_add"], Field(title="ManualAddManualMethodFilterMethod")
    ]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(
            description="Optional filter on a specific list of user email addresses who initiated the manual action"
        ),
    ] = None


class ManualImportManualMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ManualImportManualMethodFilterField")
    ]
    method: Annotated[
        Literal["manual_import"], Field(title="ManualImportManualMethodFilterMethod")
    ]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(
            description="Optional filter on a specific list of user email addresses who initiated the manual action"
        ),
    ] = None


class ManualImportMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ManualImportMethodFilterField")]
    method: Annotated[
        Literal["manual_import"], Field(title="ManualImportMethodFilterMethod")
    ]


class ManualRemoveMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ManualRemoveMethodFilterField")]
    method: Annotated[
        Literal["manual_remove"], Field(title="ManualRemoveMethodFilterMethod")
    ]


class MessageBlockedMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="MessageBlockedMethodFilterField")]
    method: Annotated[
        Literal["message_blocked"], Field(title="MessageBlockedMethodFilterMethod")
    ]


class MethodFilterMethod(OpenStrEnum):
    """
    Method for subscribing / unsubscribing.
    """

    api = "api"
    back_in_stock = "back_in_stock"
    bigcommerce = "bigcommerce"
    bulk_remove = "bulk_remove"
    campaign_monitor = "campaign_monitor"
    carrier_deactivation = "carrier_deactivation"
    checkout = "checkout"
    constant_contact = "constant_contact"
    exact_target = "exact_target"
    facebook = "facebook"
    failed_age_gate = "failed_age_gate"
    inbound_message = "inbound_message"
    integration = "integration"
    mad_mimi = "mad_mimi"
    magento_two = "magento_two"
    mailbox_provider = "mailbox_provider"
    manual_add = "manual_add"
    manual_import = "manual_import"
    manual_remove = "manual_remove"
    message_blocked = "message_blocked"
    netsuite = "netsuite"
    preference_page = "preference_page"
    provided_landline = "provided_landline"
    provided_no_age = "provided_no_age"
    sftp = "sftp"
    shopify = "shopify"
    social_instagram_message = "social_instagram_message"
    spam_complaint = "spam_complaint"
    square = "square"
    wix = "wix"
    woocommerce = "woocommerce"


class MethodFilter(KlaviyoModel):
    field: Annotated[Literal["subscribe_method"], Field(title="MethodFilterField")]
    method: Annotated[
        MethodFilterMethod,
        Field(
            description="Method for subscribing / unsubscribing.",
            title="MethodFilterMethod",
        ),
    ]


class NoPushMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="NoPushMarketingSubscription")]


class NoPushMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["push"], Field(title="NoPushMarketingConsentChannel")]
    can_receive_marketing: Literal[False]
    consent_status: NoPushMarketing


class NoSMSMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="NoSMSMarketingSubscription")]


class NoSMSMarketingNeverSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["never_subscribed"],
        Field(title="NoSMSMarketingNeverSubscribedSubscription"),
    ]


class NumericOperatorNumericFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="NumericOperatorNumericFilterType")]
    operator: Annotated[
        IntegerFilterOperator,
        Field(
            description="Operators for numeric filters.",
            title="NumericOperatorNumericFilterOperator",
        ),
    ]
    value: int | float


class NumericRangeFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="NumericRangeFilterType")]
    operator: Annotated[
        Literal["between"],
        Field(
            description="Operators for numeric range filters.",
            title="NumericRangeFilterOperator",
        ),
    ]
    start: int | float
    end: int | float


class Links(KlaviyoModel):
    self: str


class OneClickUnsubscribeMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="OneClickUnsubscribeMethodFilterField")
    ]
    method: Annotated[
        Literal["one_click_unsubscribe"],
        Field(title="OneClickUnsubscribeMethodFilterMethod"),
    ]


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


class PreferencePageFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="PreferencePageFilterField")]
    method: Annotated[
        Literal["preference_page"], Field(title="PreferencePageFilterMethod")
    ]
    filter: Annotated[
        EqualsStringFilter | None,
        Field(description="Optional filter on a specific subscribe page url"),
    ] = None


class PreferencePageMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="PreferencePageMethodFilterField")]
    method: Annotated[
        Literal["preference_page"], Field(title="PreferencePageMethodFilterMethod")
    ]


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


class ProfileModificationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ProfileModificationMethodFilterField")
    ]
    method: Annotated[
        Literal["profile_modification"],
        Field(title="ProfileModificationMethodFilterMethod"),
    ]


class ProfileNoGroupMembershipCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-group-membership"],
        Field(title="ProfileNoGroupMembershipConditionType"),
    ]
    is_member: Literal[False]
    group_ids: list[str]


class ProfilePermissionsConditionChannel(OpenStrEnum):
    """
    Possible channels for profile permissions criterion.
    """

    email_click_tracking = "email_click_tracking"
    email_open_tracking = "email_open_tracking"
    whatsapp_marketing = "whatsapp_marketing"
    whatsapp_transactional = "whatsapp_transactional"


class ProfilePostalCodeDistanceConditionUnit(OpenStrEnum):
    """
    Units for profile postal code distance conditions.
    """

    kilometers = "kilometers"
    miles = "miles"


class ProfilePostalCodeDistanceCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-postal-code-distance"],
        Field(title="ProfilePostalCodeDistanceConditionType"),
    ]
    country_code: str
    postal_code: str
    unit: Annotated[
        ProfilePostalCodeDistanceConditionUnit,
        Field(
            description="Units for profile postal code distance conditions.",
            title="ProfilePostalCodeDistanceConditionUnit",
        ),
    ]
    filter: (
        GreaterThanPositiveNumericFilter
        | LessThanPositiveNumericFilter
        | Annotated[UnknownVariant, KnownKinds("operator", "greater-than", "less-than")]
    )


class ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel(
    OpenStrEnum
):
    """
    Possible channels in a channel affinity definition.
    """

    email = "email"
    push = "push"
    sms = "sms"
    whatsapp = "whatsapp"


class ProfilePredictiveAnalyticsChannelAffinityPriorityFilter(KlaviyoModel):
    type: Annotated[
        Literal["numeric"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityPriorityFilterType"),
    ]
    operator: Annotated[
        Literal["equals"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityPriorityFilterOperator"),
    ]
    value: int


class ProfilePredictiveAnalyticsChannelAffinityRankFilterValue(OpenStrEnum):
    """
    Possible rank values in a channel affinity definition.
    """

    high = "high"
    low = "low"
    medium = "medium"


class ProfilePredictiveAnalyticsChannelAffinityRankFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityRankFilterType"),
    ]
    operator: Literal["equals"] | Literal["not-equals"]
    value: Annotated[
        ProfilePredictiveAnalyticsChannelAffinityRankFilterValue,
        Field(
            description="Possible rank values in a channel affinity definition.",
            title="ProfilePredictiveAnalyticsChannelAffinityRankFilterValue",
        ),
    ]


class ProfilePredictiveAnalyticsNumericConditionDimension(OpenStrEnum):
    """
    Dimensions for numeric profile predictive analytics conditions.
    """

    average_days_between_orders = "average_days_between_orders"
    average_order_value = "average_order_value"
    churn_probability = "churn_probability"
    historic_clv = "historic_clv"
    historic_number_of_orders = "historic_number_of_orders"
    predicted_clv = "predicted_clv"
    predicted_number_of_orders = "predicted_number_of_orders"
    total_clv = "total_clv"


class ProfilePredictiveAnalyticsNumericCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsNumericConditionType"),
    ]
    dimension: Annotated[
        ProfilePredictiveAnalyticsNumericConditionDimension,
        Field(
            description="Dimensions for numeric profile predictive analytics conditions.",
            title="ProfilePredictiveAnalyticsNumericConditionDimension",
        ),
    ]
    filter: NumericOperatorNumericFilter


class ProfilePredictiveAnalyticsStringFilterValue(OpenStrEnum):
    """
    Values for profile predictive analytics gender conditions.
    """

    likely_female = "likely_female"
    likely_male = "likely_male"
    uncertain = "uncertain"


class ProfilePredictiveAnalyticsStringFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="ProfilePredictiveAnalyticsStringFilterType")
    ]
    operator: Literal["equals"] | Literal["not-equals"]
    value: Annotated[
        ProfilePredictiveAnalyticsStringFilterValue,
        Field(
            description="Values for profile predictive analytics gender conditions.",
            title="ProfilePredictiveAnalyticsStringFilterValue",
        ),
    ]


class ProfileRegionConditionRegion(OpenStrEnum):
    """
    Regions for profile region conditions.
    """

    european_union = "european_union"
    united_states = "united_states"


class ProfileRegionCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-region"], Field(title="ProfileRegionConditionType")
    ]
    in_region: bool
    region: Annotated[
        ProfileRegionConditionRegion,
        Field(
            description="Regions for profile region conditions.",
            title="ProfileRegionConditionRegion",
        ),
    ]


class ProvidedLandlineMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ProvidedLandlineMethodFilterField")
    ]
    method: Annotated[
        Literal["provided_landline"], Field(title="ProvidedLandlineMethodFilterMethod")
    ]


class ProvidedNoAgeMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ProvidedNoAgeMethodFilterField")]
    method: Annotated[
        Literal["provided_no_age"], Field(title="ProvidedNoAgeMethodFilterMethod")
    ]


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


class RelativeAnniversaryDateFilterOperator(OpenStrEnum):
    """
    Operators for relative anniversary date filters.

    e.g. "anniversary in the last 10 days". For date property filters
        only, not for metric or list/segment membership timeframes.
    """

    anniversary_last = "anniversary-last"
    anniversary_next = "anniversary-next"


class RelativeAnniversaryDateFilterUnit(OpenStrEnum):
    """
    Units for relative date filters.
    """

    day = "day"
    hour = "hour"
    week = "week"


class RelativeAnniversaryDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="RelativeAnniversaryDateFilterType")]
    operator: Annotated[
        RelativeAnniversaryDateFilterOperator,
        Field(
            description='Operators for relative anniversary date filters.\n\ne.g. "anniversary in the last 10 days". For date property filters\n    only, not for metric or list/segment membership timeframes.',
            title="RelativeAnniversaryDateFilterOperator",
        ),
    ]
    unit: Annotated[
        RelativeAnniversaryDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="RelativeAnniversaryDateFilterUnit",
        ),
    ]
    quantity: int


class RelativeDateOperatorBaseRelativeDateFilterOperator(OpenStrEnum):
    """
    Operators for relative date filters.

    e.g. "in the last 10 days"
    """

    at_least = "at-least"
    in_the_last = "in-the-last"
    in_the_next = "in-the-next"


class RelativeDateOperatorBaseRelativeDateFilter(KlaviyoModel):
    type: Annotated[
        Literal["date"], Field(title="RelativeDateOperatorBaseRelativeDateFilterType")
    ]
    operator: Annotated[
        RelativeDateOperatorBaseRelativeDateFilterOperator,
        Field(
            description='Operators for relative date filters.\n\ne.g. "in the last 10 days"',
            title="RelativeDateOperatorBaseRelativeDateFilterOperator",
        ),
    ]
    unit: Annotated[
        RelativeAnniversaryDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="RelativeDateOperatorBaseRelativeDateFilterUnit",
        ),
    ]
    quantity: int


class RelativeDateRangeFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="RelativeDateRangeFilterType")]
    operator: Annotated[
        Literal["between"],
        Field(
            description='Operators for relative date range filters.\n\ne.g. "between 10 and 20 days ago"',
            title="RelativeDateRangeFilterOperator",
        ),
    ]
    start: int
    end: int
    unit: Annotated[
        RelativeAnniversaryDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="RelativeDateRangeFilterUnit",
        ),
    ]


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


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")]
    id: str


class SegmentListResponseRelationshipsProfiles(KlaviyoModel):
    data: list[SegmentMemberResponseResource | ProfileResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentListResponseRelationshipsFlowTriggers(KlaviyoModel):
    data: list[FlowResponseResource | FlowResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentMemberResponseAttributes(KlaviyoModel):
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
            title="SegmentMemberResponseProperties",
        ),
    ] = None
    joined_group_at: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this profile most recently joined the segment.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")]
    id: str


class SegmentMemberResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")]
    id: str


class SegmentMemberResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class PushTokenResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["push-token"], Field(title="PushTokenEnum")]
    id: str


class SegmentMemberResponseRelationshipsPushTokens(KlaviyoModel):
    data: list[PushTokenResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentMemberResponseRelationships(KlaviyoModel):
    lists: Annotated[
        SegmentMemberResponseRelationshipsLists | None,
        Field(title="SegmentMemberResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        SegmentMemberResponseRelationshipsSegments | None,
        Field(title="SegmentMemberResponseRelationshipsSegments"),
    ] = None
    push_tokens: Annotated[
        SegmentMemberResponseRelationshipsPushTokens | None,
        Field(
            alias="push-tokens", title="SegmentMemberResponseRelationshipsPushTokens"
        ),
    ] = None


class SegmentMemberResponseResource(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        SegmentMemberResponseAttributes, Field(title="SegmentMemberResponseAttributes")
    ]
    relationships: Annotated[
        SegmentMemberResponseRelationships | None,
        Field(title="SegmentMemberResponseRelationships"),
    ] = None
    links: Links


class SegmentRetrieveResponseRelationshipsProfiles(
    SegmentListResponseRelationshipsProfiles
):
    pass


class SegmentRetrieveResponseRelationshipsFlowTriggers(
    SegmentListResponseRelationshipsFlowTriggers
):
    pass


class SegmentsProfileMetricConditionMeasurement(OpenStrEnum):
    """
    Measurements for profile metrics.
    """

    count = "count"
    sum = "sum"


class SegmentsProfileMetricFunnelConditionCompletionWindowSeconds(OpenStrEnum):
    """
    Allowed completion window durations for funnel conditions (in
        seconds).
    """

    days_1 = "DAYS_1"
    days_180 = "DAYS_180"
    days_3 = "DAYS_3"
    days_30 = "DAYS_30"
    days_5 = "DAYS_5"
    days_90 = "DAYS_90"
    hours_1 = "HOURS_1"
    weeks_1 = "WEEKS_1"
    years_1 = "YEARS_1"


class SftpMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="SftpMethodFilterField")]
    method: Annotated[Literal["sftp"], Field(title="SftpMethodFilterMethod")]


class ShopifyIntegrationFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="ShopifyIntegrationFilterType")]
    operator: Annotated[Literal["in"], Field(title="ShopifyIntegrationFilterOperator")]
    value: list[Literal["shopify"]]


class ShopifyIntegrationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ShopifyIntegrationMethodFilterField")
    ]
    method: Annotated[
        Literal["integration"], Field(title="ShopifyIntegrationMethodFilterMethod")
    ]
    filter: ShopifyIntegrationFilter


class SpamComplaintMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="SpamComplaintMethodFilterField")]
    method: Annotated[
        Literal["spam_complaint"], Field(title="SpamComplaintMethodFilterMethod")
    ]


class StaticDateFilterOperator(OpenStrEnum):
    """
    Operators for static date filters.

    E.g. "before 2023-01-01"
    """

    after = "after"
    before = "before"


class StaticDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="StaticDateFilterType")]
    operator: Annotated[
        StaticDateFilterOperator,
        Field(
            description='Operators for static date filters.\n\nE.g. "before 2023-01-01"',
            title="StaticDateFilterOperator",
        ),
    ]
    date: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]


class StaticDateRangeFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="StaticDateRangeFilterType")]
    operator: Annotated[
        Literal["between-static"],
        Field(
            description='Operators for static date range filters.\n\nE.g. "between 2023-01-01 and 2023-02-01"',
            title="StaticDateRangeFilterOperator",
        ),
    ]
    start: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]
    end: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]


class StatusDateFilter(KlaviyoModel):
    field: Annotated[Literal["status_date"], Field(title="StatusDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )


class StringArrayOperatorStringArrayFilterOperator(OpenStrEnum):
    """
    Operators for string-in-array filters.
    """

    in_ = "in"
    not_in = "not-in"


class StringArrayOperatorStringArrayFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="StringArrayOperatorStringArrayFilterType")
    ]
    operator: Annotated[
        StringArrayOperatorStringArrayFilterOperator,
        Field(
            description="Operators for string-in-array filters.",
            title="StringArrayOperatorStringArrayFilterOperator",
        ),
    ]
    value: list[str]


class StringOperatorStringFilterOperator(OpenStrEnum):
    """
    Operators for string filters.
    """

    contains = "contains"
    ends_with = "ends-with"
    equals = "equals"
    not_contains = "not-contains"
    not_ends_with = "not-ends-with"
    not_equals = "not-equals"
    not_starts_with = "not-starts-with"
    nregex = "nregex"
    regex = "regex"
    starts_with = "starts-with"


class StringOperatorStringFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="StringOperatorStringFilterType")]
    operator: Annotated[
        StringOperatorStringFilterOperator,
        Field(
            description="Operators for string filters.",
            title="StringOperatorStringFilterOperator",
        ),
    ]
    value: Annotated[str | None, Field(...)]


class StringPhoneOperatorStringArrayFilterOperator(OpenStrEnum):
    """
    Operators for phone string array filters.

    Example condition using this filter:
            {
                "type": "profile-property",
                "field": "phone",
                "filter": {
                    "type": "string",
                    "operator": "phone-country-code-in",
                    "value": ["US", "GB"]
                }
            }
    """

    phone_country_code_in = "phone-country-code-in"
    phone_country_code_not_in = "phone-country-code-not-in"


class StringPhoneOperatorStringArrayFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="StringPhoneOperatorStringArrayFilterType")
    ]
    operator: Annotated[
        StringPhoneOperatorStringArrayFilterOperator,
        Field(
            description='Operators for phone string array filters.\n\nExample condition using this filter:\n        {\n            "type": "profile-property",\n            "field": "phone",\n            "filter": {\n                "type": "string",\n                "operator": "phone-country-code-in",\n                "value": ["US", "GB"]\n            }\n        }',
            title="StringPhoneOperatorStringArrayFilterOperator",
        ),
    ]
    value: list[str]


class SubscribedSMSIsRcsCapableFilter(KlaviyoModel):
    field: Annotated[
        Literal["is_rcs_capable"], Field(title="SubscribedSMSIsRcsCapableFilterField")
    ]
    filter: BooleanFilter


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


class TagResponseRelationshipsLists(SegmentMemberResponseRelationshipsLists):
    pass


class TagResponseRelationshipsSegments(SegmentMemberResponseRelationshipsSegments):
    pass


class CampaignResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")]
    id: str


class TagResponseRelationshipsCampaigns(KlaviyoModel):
    data: list[CampaignResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsFlows(SegmentListResponseRelationshipsFlowTriggers):
    pass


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


class APIMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="APIMethodFilterField")]
    method: Annotated[Literal["api"], Field(title="APIMethodFilterMethod")]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(
            description="Optional filter on a specific list of API keys (using last 4 digits of the key)"
        ),
    ] = None


class BounceDateFilter(KlaviyoModel):
    field: Annotated[Literal["bounce_date"], Field(title="BounceDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | IsSetExistenceFilter
        | UnknownVariant
    )


class CustomSourceFilter(KlaviyoModel):
    field: Annotated[Literal["custom_source"], Field(title="CustomSourceFilterField")]
    filter: EqualsStringFilter


class EffectiveDateFilter(KlaviyoModel):
    field: Annotated[Literal["effective_date"], Field(title="EffectiveDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )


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


class FormMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="FormMethodFilterField")]
    method: Annotated[Literal["form"], Field(title="FormMethodFilterMethod")]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(description="Optional filter on a specific list of form ids"),
    ] = None


class FormSubscribeFilter(KlaviyoModel):
    field: Annotated[
        Literal["subscribe_method"], Field(title="FormSubscribeFilterField")
    ]
    method: Annotated[Literal["form"], Field(title="FormSubscribeFilterMethod")]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(description="Optional filter on a specific list of form IDs"),
    ] = None


class GetFlowResponseCollection(KlaviyoModel):
    data: list[FlowResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetSegmentFlowTriggersRelationshipsResponseCollection(KlaviyoModel):
    data: list[FlowResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetSegmentProfilesRelationshipsResponseCollection(KlaviyoModel):
    data: list[ProfileResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetSegmentTagsRelationshipsResponseCollection(KlaviyoModel):
    data: list[TagResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagResponseCollection(KlaviyoModel):
    data: list[TagResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class HasEmailMarketingSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["subscribed"], Field(title="HasEmailMarketingSubscribedSubscription")
    ]
    filters: (
        list[
            DoubleOptinFilter
            | StatusDateFilter
            | CustomSourceFilter
            | FormMethodFilter
            | PreferencePageFilter
            | APIMethodFilter
            | InboundMessageMethodFilter
            | BackInStockMethodFilter
            | SftpMethodFilter
            | ManualImportManualMethodFilter
            | ManualAddManualMethodFilter
            | ShopifyIntegrationMethodFilter
            | UnknownVariant
        ]
        | None
    ) = None


class HasPushMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="HasPushMarketingSubscription")]
    filters: list[StatusDateFilter] | None = None


class HasPushMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["push"], Field(title="HasPushMarketingConsentChannel")]
    can_receive_marketing: Literal[True]
    consent_status: HasPushMarketing


class HasSMSMarketingSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["subscribed"], Field(title="HasSMSMarketingSubscribedSubscription")
    ]
    filters: (
        list[
            StatusDateFilter
            | FormMethodFilter
            | ManualImportManualMethodFilter
            | ManualAddManualMethodFilter
            | CheckoutMethodFilter
            | InboundMessageMethodFilter
            | PreferencePageMethodFilter
            | SftpMethodFilter
            | ShopifyIntegrationMethodFilter
            | SubscribedSMSIsRcsCapableFilter
            | UnknownVariant
        ]
        | None
    ) = None


class InvalidEmailDateFilter(KlaviyoModel):
    field: Annotated[
        Literal["invalid_email_date"], Field(title="InvalidEmailDateFilterField")
    ]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | IsSetExistenceFilter
        | UnknownVariant
    )


class ManualSuppressionDateFilter(KlaviyoModel):
    field: Annotated[
        Literal["manual_suppression_date"],
        Field(title="ManualSuppressionDateFilterField"),
    ]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | IsSetExistenceFilter
        | UnknownVariant
    )


class NoEmailMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="NoEmailMarketingSubscription")]
    filters: (
        list[
            BounceDateFilter
            | ManualSuppressionDateFilter
            | InvalidEmailDateFilter
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "field",
                    "bounce_date",
                    "invalid_email_date",
                    "manual_suppression_date",
                ),
            ]
        ]
        | None
    ) = None


class NoEmailMarketingNeverSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["never_subscribed"],
        Field(title="NoEmailMarketingNeverSubscribedSubscription"),
    ]
    filters: list[
        BounceDateFilter
        | ManualSuppressionDateFilter
        | InvalidEmailDateFilter
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "field", "bounce_date", "invalid_email_date", "manual_suppression_date"
            ),
        ]
    ]


class NoEmailMarketingSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["subscribed"], Field(title="NoEmailMarketingSubscribedSubscription")
    ]
    filters: list[
        BounceDateFilter
        | ManualSuppressionDateFilter
        | InvalidEmailDateFilter
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "field", "bounce_date", "invalid_email_date", "manual_suppression_date"
            ),
        ]
    ]


class NoEmailMarketingUnsubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["unsubscribed"], Field(title="NoEmailMarketingUnsubscribedSubscription")
    ]
    filters: (
        list[
            StatusDateFilter
            | APIMethodFilter
            | InboundMessageMethodFilter
            | PreferencePageMethodFilter
            | ManualRemoveMethodFilter
            | SpamComplaintMethodFilter
            | MailboxProviderMethodFilter
            | OneClickUnsubscribeMethodFilter
            | ManualImportMethodFilter
            | SftpMethodFilter
            | DataWarehouseImportMethodFilter
            | ProfileModificationMethodFilter
            | ConstantContactIntegrationMethodFilter
            | UnknownVariant
        ]
        | list[
            BounceDateFilter
            | ManualSuppressionDateFilter
            | InvalidEmailDateFilter
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "field",
                    "bounce_date",
                    "invalid_email_date",
                    "manual_suppression_date",
                ),
            ]
        ]
        | None
    ) = None


class NoSMSMarketingUnsubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["unsubscribed"], Field(title="NoSMSMarketingUnsubscribedSubscription")
    ]
    filters: (
        list[
            StatusDateFilter
            | FormMethodFilter
            | ManualImportManualMethodFilter
            | ManualAddManualMethodFilter
            | ManualRemoveMethodFilter
            | BulkRemoveMethodFilter
            | CheckoutMethodFilter
            | InboundMessageMethodFilter
            | PreferencePageMethodFilter
            | SftpMethodFilter
            | CarrierDeactivationMethodFilter
            | ProvidedLandlineMethodFilter
            | MessageBlockedMethodFilter
            | ProvidedNoAgeMethodFilter
            | FailedAgeGateMethodFilter
            | ShopifyIntegrationMethodFilter
            | UnknownVariant
        ]
        | None
    ) = None


class PatchSegmentPartialUpdateResponseRelationshipsProfiles(
    SegmentListResponseRelationshipsProfiles
):
    pass


class PatchSegmentPartialUpdateResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class PatchSegmentPartialUpdateResponseRelationshipsFlowTriggers(
    SegmentListResponseRelationshipsFlowTriggers
):
    pass


class PatchSegmentPartialUpdateResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        PatchSegmentPartialUpdateResponseRelationshipsProfiles | None,
        Field(title="PatchSegmentPartialUpdateResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        PatchSegmentPartialUpdateResponseRelationshipsTags | None,
        Field(title="PatchSegmentPartialUpdateResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        PatchSegmentPartialUpdateResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers",
            title="PatchSegmentPartialUpdateResponseRelationshipsFlowTriggers",
        ),
    ] = None


class PostSegmentCreateResponseRelationshipsProfiles(
    SegmentListResponseRelationshipsProfiles
):
    pass


class PostSegmentCreateResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class PostSegmentCreateResponseRelationshipsFlowTriggers(
    SegmentListResponseRelationshipsFlowTriggers
):
    pass


class PostSegmentCreateResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        PostSegmentCreateResponseRelationshipsProfiles | None,
        Field(title="PostSegmentCreateResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        PostSegmentCreateResponseRelationshipsTags | None,
        Field(title="PostSegmentCreateResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        PostSegmentCreateResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers",
            title="PostSegmentCreateResponseRelationshipsFlowTriggers",
        ),
    ] = None


class ProfileHasCustomFilter(KlaviyoModel):
    property_id: int
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class ProfileHasGroupMembershipCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-group-membership"],
        Field(title="ProfileHasGroupMembershipConditionType"),
    ]
    is_member: Literal[True]
    group_ids: list[str]
    timeframe_filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeDateRangeFilter
        | None
        | UnknownVariant
    ) = None


class ProfileMetricPropertyFilter(KlaviyoModel):
    property: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | ExistenceOperatorExistenceFilter
        | ListSetFilter
        | ListLengthFilter
        | ListSubstringFilter
        | BooleanFilter
        | NumericOperatorNumericFilter
        | UnknownVariant
    )


class ProfilePredictiveAnalyticsChannelAffinityPriorityCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionType"),
    ]
    dimension: Annotated[
        Literal["channel_affinity"],
        Field(
            description="Possible dimension for channel affinity criterion.",
            title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionDimension",
        ),
    ]
    measurement: Annotated[
        Literal["priority"],
        Field(
            title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionMeasurement"
        ),
    ]
    predicted_channel: Annotated[
        ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel,
        Field(
            description="Possible channels in a channel affinity definition.",
            title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel",
        ),
    ]
    filter: ProfilePredictiveAnalyticsChannelAffinityPriorityFilter


class ProfilePredictiveAnalyticsChannelAffinityRankCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityRankConditionType"),
    ]
    dimension: Annotated[
        Literal["channel_affinity"],
        Field(
            description="Possible dimension for channel affinity criterion.",
            title="ProfilePredictiveAnalyticsChannelAffinityRankConditionDimension",
        ),
    ]
    measurement: Annotated[
        Literal["rank"],
        Field(
            title="ProfilePredictiveAnalyticsChannelAffinityRankConditionMeasurement"
        ),
    ]
    predicted_channel: Annotated[
        ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel,
        Field(
            description="Possible channels in a channel affinity definition.",
            title="ProfilePredictiveAnalyticsChannelAffinityRankConditionPredictedChannel",
        ),
    ]
    filter: ProfilePredictiveAnalyticsChannelAffinityRankFilter


class ProfilePredictiveAnalyticsDateCondition(KlaviyoModel):
    dimension: Annotated[
        Literal["expected_date_of_next_purchase"],
        Field(
            description="Dimension for date profile predictive analytics conditions.",
            title="ProfilePredictiveAnalyticsDateConditionDimension",
        ),
    ]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsDateConditionType"),
    ]


class ProfilePredictiveAnalyticsStringCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsStringConditionType"),
    ]
    dimension: Annotated[
        Literal["predicted_gender"],
        Field(
            description="Dimension for string profile predictive analytics conditions.",
            title="ProfilePredictiveAnalyticsStringConditionDimension",
        ),
    ]
    filter: ProfilePredictiveAnalyticsStringFilter


class ProfilePropertyCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-property"], Field(title="ProfilePropertyConditionType")
    ]
    property: Annotated[
        str,
        Field(
            description="The profile property to check. Use one of the well-known property names (e.g. `email`, `first_name`) or, for custom profile properties, the form `properties['property name']`.",
            examples=["properties['Favorite Color']"],
        ),
    ]
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | StringPhoneOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class PushChannel(KlaviyoModel):
    marketing: Annotated[
        PushMarketing | None,
        Field(description="The mobile push marketing subscription."),
    ] = None


class RecordedDateFilter(KlaviyoModel):
    field: Annotated[Literal["recorded_date"], Field(title="RecordedDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )


class SMSChannel(KlaviyoModel):
    marketing: Annotated[
        SMSMarketing | None, Field(description="The SMS marketing subscription.")
    ] = None
    transactional: Annotated[
        SMSTransactional | None,
        Field(description="The SMS transactional subscription."),
    ] = None


class SegmentListResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class SegmentListResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        SegmentListResponseRelationshipsProfiles | None,
        Field(title="SegmentListResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        SegmentListResponseRelationshipsTags | None,
        Field(title="SegmentListResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        SegmentListResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers", title="SegmentListResponseRelationshipsFlowTriggers"
        ),
    ] = None


class SegmentRetrieveResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class SegmentRetrieveResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        SegmentRetrieveResponseRelationshipsProfiles | None,
        Field(title="SegmentRetrieveResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        SegmentRetrieveResponseRelationshipsTags | None,
        Field(title="SegmentRetrieveResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        SegmentRetrieveResponseRelationshipsFlowTriggers | None,
        Field(
            alias="flow-triggers",
            title="SegmentRetrieveResponseRelationshipsFlowTriggers",
        ),
    ] = None


class SegmentsProfileMetricCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-metric"], Field(title="SegmentsProfileMetricConditionType")
    ]
    metric_id: str
    measurement: Annotated[
        SegmentsProfileMetricConditionMeasurement,
        Field(
            description="Measurements for profile metrics.",
            title="SegmentsProfileMetricConditionMeasurement",
        ),
    ]
    measurement_filter: NumericOperatorNumericFilter
    timeframe_filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeDateRangeFilter
        | AlltimeDateFilter
        | AlltimeUntilNowDateFilter
        | UnknownVariant
    )
    metric_filters: list[ProfileMetricPropertyFilter] | None = None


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


class ExplicitlyReachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["explicitly_reachable"],
        Field(title="ExplicitlyReachableReachableStatus"),
    ]
    filters: list[
        EffectiveDateFilter
        | RecordedDateFilter
        | MethodFilter
        | FormSubscribeFilter
        | UnknownVariant
    ]


class ExplicitlyUnreachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["explicitly_unreachable"],
        Field(title="ExplicitlyUnreachableReachableStatus"),
    ]
    filters: list[
        EffectiveDateFilter
        | RecordedDateFilter
        | MethodFilter
        | FormSubscribeFilter
        | UnknownVariant
    ]


class HasEmailMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["email"], Field(title="HasEmailMarketingConsentChannel")]
    can_receive_marketing: Literal[True]
    consent_status: (
        HasEmailMarketing
        | HasEmailMarketingSubscribed
        | HasEmailMarketingNeverSubscribed
        | Annotated[
            UnknownVariant,
            KnownKinds("subscription", "any", "never_subscribed", "subscribed"),
        ]
    )


class HasSMSMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["sms"], Field(title="HasSMSMarketingConsentChannel")]
    can_receive_marketing: Literal[True]
    consent_status: HasSMSMarketingSubscribed


class NoEmailMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["email"], Field(title="NoEmailMarketingConsentChannel")]
    can_receive_marketing: Literal[False]
    consent_status: (
        NoEmailMarketing
        | NoEmailMarketingUnsubscribed
        | NoEmailMarketingNeverSubscribed
        | NoEmailMarketingSubscribed
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "subscription", "any", "never_subscribed", "subscribed", "unsubscribed"
            ),
        ]
    )


class NoSMSMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["sms"], Field(title="NoSMSMarketingConsentChannel")]
    can_receive_marketing: Literal[False]
    consent_status: (
        NoSMSMarketing
        | NoSMSMarketingUnsubscribed
        | NoSMSMarketingNeverSubscribed
        | Annotated[
            UnknownVariant,
            KnownKinds("subscription", "any", "never_subscribed", "unsubscribed"),
        ]
    )


class ProfileHasCustomCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-has-custom-object"],
        Field(title="ProfileHasCustomConditionType"),
    ]
    object_type_id: str
    object_type_relationship_id: str
    filter: IntegerFilter
    filters: list[ProfileHasCustomFilter]


class ProfileMarketingConsentCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-marketing-consent"],
        Field(title="ProfileMarketingConsentConditionType"),
    ]
    consent: (
        HasEmailMarketingConsent
        | NoEmailMarketingConsent
        | HasSMSMarketingConsent
        | NoSMSMarketingConsent
        | HasPushMarketingConsent
        | NoPushMarketingConsent
        | UnknownVariant
    )


class ProfileMetricFunnelSteps(KlaviyoModel):
    metric_exists: bool
    metric_id: str
    metric_filters: list[ProfileMetricPropertyFilter] | None = None


class ProfilePermissionsCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-permissions"], Field(title="ProfilePermissionsConditionType")
    ]
    permission: (
        ExplicitlyReachable
        | ImplicitlyReachable
        | ImplicitlyOrExplicitlyReachable
        | ExplicitlyUnreachable
        | ImplicitlyUnreachable
        | ImplicitlyOrExplicitlyUnreachable
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "reachable_status",
                "explicitly_reachable",
                "explicitly_unreachable",
                "implicitly_or_explicitly_reachable",
                "implicitly_or_explicitly_unreachable",
                "implicitly_reachable",
                "implicitly_unreachable",
            ),
        ]
    )
    channel: Annotated[
        ProfilePermissionsConditionChannel,
        Field(
            description="Possible channels for profile permissions criterion.",
            title="ProfilePermissionsConditionChannel",
        ),
    ]


class SegmentsProfileMetricFunnelCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-metric-funnel"],
        Field(title="SegmentsProfileMetricFunnelConditionType"),
    ]
    timeframe_filter: (
        StaticDateRangeFilter
        | RelativeDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | UnknownVariant
    )
    completion_window_seconds: Annotated[
        SegmentsProfileMetricFunnelConditionCompletionWindowSeconds | None,
        Field(
            description="Allowed completion window durations for funnel conditions (in\n    seconds).",
            title="SegmentsProfileMetricFunnelConditionCompletionWindowSeconds",
        ),
    ] = None
    steps: list[ProfileMetricFunnelSteps]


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


class ConditionGroup(KlaviyoModel):
    conditions: Annotated[
        list[
            ProfileHasGroupMembershipCondition
            | ProfileNoGroupMembershipCondition
            | SegmentsProfileMetricCondition
            | ProfileMarketingConsentCondition
            | ProfilePostalCodeDistanceCondition
            | ProfilePropertyCondition
            | ProfileRegionCondition
            | ProfilePredictiveAnalyticsDateCondition
            | ProfilePredictiveAnalyticsNumericCondition
            | ProfilePredictiveAnalyticsStringCondition
            | ProfilePredictiveAnalyticsChannelAffinityPriorityCondition
            | ProfilePredictiveAnalyticsChannelAffinityRankCondition
            | ProfileHasCustomCondition
            | ProfilePermissionsCondition
            | SegmentsProfileMetricFunnelCondition
            | UnknownVariant
        ],
        Field(
            description="Conditions within a group are combined with OR: a profile matches the group if it matches at least one condition. Do not put conditions that must all be true in the same group."
        ),
    ]


class GetSegmentMemberResponseCollectionAttributes(KlaviyoModel):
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
            title="SegmentMemberResponseProperties",
        ),
    ] = None
    joined_group_at: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this profile most recently joined the segment.",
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


class GetSegmentMemberResponseCollectionItem(SegmentMemberResponseResource):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        GetSegmentMemberResponseCollectionAttributes,
        Field(title="GetSegmentMemberResponseCollectionAttributes"),
    ]


class GetSegmentMemberResponseCollection(KlaviyoModel):
    data: list[GetSegmentMemberResponseCollectionItem]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class SegmentDefinition(KlaviyoModel):
    condition_groups: Annotated[
        list[ConditionGroup],
        Field(
            description="Condition groups are combined with AND: a profile must match every group to be in the segment. To require several conditions at once, put each condition in its own condition group."
        ),
    ]


class SegmentListResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(
            description="A helpful name to label the segment",
            examples=["Repeat Purchasers"],
        ),
    ] = None
    definition: SegmentDefinition | None = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the segment was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the segment was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    is_active: Annotated[
        bool,
        Field(
            description="Whether the segment is active. Inactive segments are not processed and their membership does not update."
        ),
    ]
    is_processing: bool
    is_starred: bool


class SegmentListResponseResource(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str
    attributes: Annotated[
        SegmentListResponseAttributes, Field(title="SegmentListResponseAttributes")
    ]
    relationships: Annotated[
        SegmentListResponseRelationships | None,
        Field(title="SegmentListResponseRelationships"),
    ] = None
    links: Links


class SegmentPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: SegmentDefinition | None = None
    name: str | None = None
    is_starred: bool | None = None
    is_active: Annotated[
        bool | None,
        Field(
            description="Set to false to deactivate the segment. When deactivating, this must be the only attribute in the request body. Deactivation cannot be combined with other updates. Marking a segment inactive will impact campaigns, flows, ad syncs, forms, helpdesk routing, and other features that reference this segment. Set to true to reactivate a deactivated segment."
        ),
    ] = None


class SegmentPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str | None = None
    attributes: Annotated[
        SegmentPartialUpdateQueryAttributes,
        Field(title="SegmentPartialUpdateQueryAttributes"),
    ]


class SegmentRetrieveResponseAttributes(SegmentListResponseAttributes):
    pass


class SegmentRetrieveResponseResource(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str
    attributes: Annotated[
        SegmentRetrieveResponseAttributes,
        Field(title="SegmentRetrieveResponseAttributes"),
    ]
    relationships: Annotated[
        SegmentRetrieveResponseRelationships | None,
        Field(title="SegmentRetrieveResponseRelationships"),
    ] = None
    links: Links


class GetSegmentListResponseCollection(KlaviyoModel):
    data: list[SegmentListResponseResource]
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


class GetSegmentRetrieveResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(
            description="A helpful name to label the segment",
            examples=["Repeat Purchasers"],
        ),
    ] = None
    definition: SegmentDefinition | None = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the segment was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the segment was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    is_active: Annotated[
        bool,
        Field(
            description="Whether the segment is active. Inactive segments are not processed and their membership does not update."
        ),
    ]
    is_processing: bool
    is_starred: bool
    profile_count: int | None = None


class GetSegmentRetrieveResponseData(SegmentRetrieveResponseResource):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    attributes: Annotated[
        GetSegmentRetrieveResponseAttributes,
        Field(title="GetSegmentRetrieveResponseAttributes"),
    ]


class GetSegmentRetrieveResponse(KlaviyoModel):
    data: Annotated[
        GetSegmentRetrieveResponseData, Field(title="GetSegmentRetrieveResponseData")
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


class PatchSegmentPartialUpdateResponseAttributes(SegmentListResponseAttributes):
    pass


class PatchSegmentPartialUpdateResponseData(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str
    attributes: Annotated[
        PatchSegmentPartialUpdateResponseAttributes,
        Field(title="PatchSegmentPartialUpdateResponseAttributes"),
    ]
    relationships: Annotated[
        PatchSegmentPartialUpdateResponseRelationships | None,
        Field(title="PatchSegmentPartialUpdateResponseRelationships"),
    ] = None
    links: Links


class PatchSegmentPartialUpdateResponse(KlaviyoModel):
    data: Annotated[
        PatchSegmentPartialUpdateResponseData,
        Field(title="PatchSegmentPartialUpdateResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostSegmentCreateResponseAttributes(SegmentListResponseAttributes):
    pass


class PostSegmentCreateResponseData(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str
    attributes: Annotated[
        PostSegmentCreateResponseAttributes,
        Field(title="PostSegmentCreateResponseAttributes"),
    ]
    relationships: Annotated[
        PostSegmentCreateResponseRelationships | None,
        Field(title="PostSegmentCreateResponseRelationships"),
    ] = None
    links: Links


class PostSegmentCreateResponse(KlaviyoModel):
    data: Annotated[
        PostSegmentCreateResponseData, Field(title="PostSegmentCreateResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class SegmentCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    definition: SegmentDefinition
    is_starred: bool | None = False


class SegmentCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    attributes: Annotated[
        SegmentCreateQueryAttributes, Field(title="SegmentCreateQueryAttributes")
    ]


class SegmentPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SegmentPartialUpdateQueryResource


class SegmentCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SegmentCreateQueryResource
