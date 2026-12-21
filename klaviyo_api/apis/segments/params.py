# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class StaticDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["after", "before"]]
    date: Required[str | datetime]


class StaticDateRangeFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["between-static"]]
    start: Required[str | datetime]
    end: Required[str | datetime]


class RelativeDateOperatorBaseRelativeDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["at-least", "in-the-last", "in-the-next"]]
    unit: Required[Literal["day", "hour", "week"]]
    quantity: Required[int]


class RelativeDateRangeFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["between"]]
    start: Required[int]
    end: Required[int]
    unit: Required[Literal["day", "hour", "week"]]


class ProfileHasGroupMembershipConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-group-membership"]]
    is_member: Required[Literal[True]]
    group_ids: Required[list[str] | tuple[str, ...]]
    timeframe_filter: (
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeDateRangeFilterParam
        | None
    )


class ProfileNoGroupMembershipConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-group-membership"]]
    is_member: Required[Literal[False]]
    group_ids: Required[list[str] | tuple[str, ...]]


class NumericOperatorNumericFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[
        Literal[
            "equals",
            "greater-than",
            "greater-than-or-equal",
            "less-than",
            "less-than-or-equal",
            "not-equals",
        ]
    ]
    value: Required[int | float]


class RelativeAnniversaryDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["anniversary-last", "anniversary-next"]]
    unit: Required[Literal["day", "hour", "week"]]
    quantity: Required[int]


class AlltimeDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["alltime"]]


class AlltimeUntilNowDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["alltime-until-now"]]


class StringOperatorStringFilterParam(TypedDict, total=False):
    type: Required[Literal["string"]]
    operator: Required[
        Literal[
            "contains",
            "ends-with",
            "equals",
            "not-contains",
            "not-ends-with",
            "not-equals",
            "not-starts-with",
            "nregex",
            "regex",
            "starts-with",
        ]
    ]
    value: Required[str | None]


class StringArrayOperatorStringArrayFilterParam(TypedDict, total=False):
    type: Required[Literal["string"]]
    operator: Required[Literal["in", "not-in"]]
    value: Required[list[str] | tuple[str, ...]]


class ExistenceOperatorExistenceFilterParam(TypedDict, total=False):
    type: Required[Literal["existence"]]
    operator: Required[Literal["is-set", "not-set"]]


class ListSetFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[
        Literal["contains-all", "contains-any", "not-contains-all", "not-contains-any"]
    ]
    value: Required[list[str] | tuple[str, ...]]


class ListLengthFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[
        Literal[
            "length-equals",
            "length-greater-than",
            "length-greater-than-or-equal",
            "length-less-than",
            "length-less-than-or-equal",
        ]
    ]
    value: Required[int]


class ListSubstringFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[Literal["contains-substring", "not-contains-substring"]]
    value: Required[str | None]


class BooleanFilterParam(TypedDict, total=False):
    type: Required[Literal["boolean"]]
    operator: Required[Literal["equals"]]
    value: Required[bool]


class ProfileMetricPropertyFilterParam(TypedDict, total=False):
    property: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | ExistenceOperatorExistenceFilterParam
        | ListSetFilterParam
        | ListLengthFilterParam
        | ListSubstringFilterParam
        | BooleanFilterParam
        | NumericOperatorNumericFilterParam
    ]


class SegmentsProfileMetricConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-metric"]]
    metric_id: Required[str]
    measurement: Required[Literal["count", "sum"]]
    measurement_filter: Required[NumericOperatorNumericFilterParam]
    timeframe_filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | AlltimeDateFilterParam
        | AlltimeUntilNowDateFilterParam
    ]
    metric_filters: Sequence[ProfileMetricPropertyFilterParam] | None


class HasEmailMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]
    filters: None


class DoubleOptinFilterParam(TypedDict, total=False):
    field: Required[Literal["is_double_opt_in"]]
    filter: Required[BooleanFilterParam]


class CalendarDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["calendar-month"]]
    value: Required[int]


class AnniversaryDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["anniversary", "anniversary-month"]]


class StatusDateFilterParam(TypedDict, total=False):
    field: Required[Literal["status_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]


class EqualsStringFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["equals"]]
    value: Required[str | None]


class CustomSourceFilterParam(TypedDict, total=False):
    field: Required[Literal["custom_source"]]
    filter: Required[EqualsStringFilterParam]


class InStringArrayFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["in"]]
    value: Required[list[str] | tuple[str, ...]]


class FormMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["form"]]
    filter: InStringArrayFilterParam | None


class PreferencePageFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["preference_page"]]
    filter: EqualsStringFilterParam | None


class APIMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["api"]]
    filter: InStringArrayFilterParam | None


class InboundMessageMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["inbound_message"]]


class BackInStockMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["back_in_stock"]]


class SftpMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["sftp"]]


class ManualImportManualMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_import"]]
    filter: InStringArrayFilterParam | None


class ManualAddManualMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_add"]]
    filter: InStringArrayFilterParam | None


class ShopifyIntegrationFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["in"]]
    value: Required[Sequence[Literal["shopify"]]]


class ShopifyIntegrationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["integration"]]
    filter: Required[ShopifyIntegrationFilterParam]


class HasEmailMarketingSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["subscribed"]]
    filters: (
        Sequence[
            DoubleOptinFilterParam
            | StatusDateFilterParam
            | CustomSourceFilterParam
            | FormMethodFilterParam
            | PreferencePageFilterParam
            | APIMethodFilterParam
            | InboundMessageMethodFilterParam
            | BackInStockMethodFilterParam
            | SftpMethodFilterParam
            | ManualImportManualMethodFilterParam
            | ManualAddManualMethodFilterParam
            | ShopifyIntegrationMethodFilterParam
        ]
        | None
    )


class HasEmailMarketingNeverSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["never_subscribed"]]
    filters: None


class HasEmailMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["email"]]
    can_receive_marketing: Required[Literal[True]]
    consent_status: Required[
        HasEmailMarketingParam
        | HasEmailMarketingSubscribedParam
        | HasEmailMarketingNeverSubscribedParam
    ]


class IsSetExistenceFilterParam(TypedDict, total=False):
    type: Required[Literal["existence"]]
    operator: Required[Literal["is-set"]]


class BounceDateFilterParam(TypedDict, total=False):
    field: Required[Literal["bounce_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | IsSetExistenceFilterParam
    ]


class ManualSuppressionDateFilterParam(TypedDict, total=False):
    field: Required[Literal["manual_suppression_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | IsSetExistenceFilterParam
    ]


class InvalidEmailDateFilterParam(TypedDict, total=False):
    field: Required[Literal["invalid_email_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | IsSetExistenceFilterParam
    ]


class NoEmailMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]
    filters: (
        Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
        | None
    )


class PreferencePageMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["preference_page"]]


class ManualRemoveMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_remove"]]


class SpamComplaintMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["spam_complaint"]]


class MailboxProviderMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["mailbox_provider"]]


class OneClickUnsubscribeMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["one_click_unsubscribe"]]


class ManualImportMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_import"]]


class DataWarehouseImportMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["data_warehouse_import"]]


class ProfileModificationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["profile_modification"]]


class ConstantContactIntegrationFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["in"]]
    value: Required[Sequence[Literal["constant_contact"]]]


class ConstantContactIntegrationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["integration"]]
    filter: Required[ConstantContactIntegrationFilterParam]


class NoEmailMarketingUnsubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["unsubscribed"]]
    filters: (
        Sequence[
            StatusDateFilterParam
            | APIMethodFilterParam
            | InboundMessageMethodFilterParam
            | PreferencePageMethodFilterParam
            | ManualRemoveMethodFilterParam
            | SpamComplaintMethodFilterParam
            | MailboxProviderMethodFilterParam
            | OneClickUnsubscribeMethodFilterParam
            | ManualImportMethodFilterParam
            | SftpMethodFilterParam
            | DataWarehouseImportMethodFilterParam
            | ProfileModificationMethodFilterParam
            | ConstantContactIntegrationMethodFilterParam
        ]
        | Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
        | None
    )


class NoEmailMarketingNeverSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["never_subscribed"]]
    filters: Required[
        Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
    ]


class NoEmailMarketingSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["subscribed"]]
    filters: Required[
        Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
    ]


class NoEmailMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["email"]]
    can_receive_marketing: Required[Literal[False]]
    consent_status: Required[
        NoEmailMarketingParam
        | NoEmailMarketingUnsubscribedParam
        | NoEmailMarketingNeverSubscribedParam
        | NoEmailMarketingSubscribedParam
    ]


class CheckoutMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["checkout"]]


class SubscribedSMSIsRcsCapableFilterParam(TypedDict, total=False):
    field: Required[Literal["is_rcs_capable"]]
    filter: Required[BooleanFilterParam]


class HasSMSMarketingSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["subscribed"]]
    filters: (
        Sequence[
            StatusDateFilterParam
            | FormMethodFilterParam
            | ManualImportManualMethodFilterParam
            | ManualAddManualMethodFilterParam
            | CheckoutMethodFilterParam
            | InboundMessageMethodFilterParam
            | PreferencePageMethodFilterParam
            | SftpMethodFilterParam
            | ShopifyIntegrationMethodFilterParam
            | SubscribedSMSIsRcsCapableFilterParam
        ]
        | None
    )


class HasSMSMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["sms"]]
    can_receive_marketing: Required[Literal[True]]
    consent_status: Required[HasSMSMarketingSubscribedParam]


class NoSMSMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]


class BulkRemoveMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["bulk_remove"]]


class CarrierDeactivationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["carrier_deactivation"]]


class ProvidedLandlineMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["provided_landline"]]


class MessageBlockedMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["message_blocked"]]


class ProvidedNoAgeMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["provided_no_age"]]


class FailedAgeGateMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["failed_age_gate"]]


class NoSMSMarketingUnsubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["unsubscribed"]]
    filters: (
        Sequence[
            StatusDateFilterParam
            | FormMethodFilterParam
            | ManualImportManualMethodFilterParam
            | ManualAddManualMethodFilterParam
            | ManualRemoveMethodFilterParam
            | BulkRemoveMethodFilterParam
            | CheckoutMethodFilterParam
            | InboundMessageMethodFilterParam
            | PreferencePageMethodFilterParam
            | SftpMethodFilterParam
            | CarrierDeactivationMethodFilterParam
            | ProvidedLandlineMethodFilterParam
            | MessageBlockedMethodFilterParam
            | ProvidedNoAgeMethodFilterParam
            | FailedAgeGateMethodFilterParam
            | ShopifyIntegrationMethodFilterParam
        ]
        | None
    )


class NoSMSMarketingNeverSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["never_subscribed"]]


class NoSMSMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["sms"]]
    can_receive_marketing: Required[Literal[False]]
    consent_status: Required[
        NoSMSMarketingParam
        | NoSMSMarketingUnsubscribedParam
        | NoSMSMarketingNeverSubscribedParam
    ]


class HasPushMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]
    filters: Sequence[StatusDateFilterParam] | None


class HasPushMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["push"]]
    can_receive_marketing: Required[Literal[True]]
    consent_status: Required[HasPushMarketingParam]


class NoPushMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]


class NoPushMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["push"]]
    can_receive_marketing: Required[Literal[False]]
    consent_status: Required[NoPushMarketingParam]


class ProfileMarketingConsentConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-marketing-consent"]]
    consent: Required[
        HasEmailMarketingConsentParam
        | NoEmailMarketingConsentParam
        | HasSMSMarketingConsentParam
        | NoSMSMarketingConsentParam
        | HasPushMarketingConsentParam
        | NoPushMarketingConsentParam
    ]


class GreaterThanPositiveNumericFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[Literal["greater-than"]]
    value: Required[int | float]


class LessThanPositiveNumericFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[Literal["less-than"]]
    value: Required[int | float]


class ProfilePostalCodeDistanceConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-postal-code-distance"]]
    country_code: Required[str]
    postal_code: Required[str]
    unit: Required[Literal["kilometers", "miles"]]
    filter: Required[
        GreaterThanPositiveNumericFilterParam | LessThanPositiveNumericFilterParam
    ]


class StringPhoneOperatorStringArrayFilterParam(TypedDict, total=False):
    type: Required[Literal["string"]]
    operator: Required[Literal["phone-country-code-in", "phone-country-code-not-in"]]
    value: Required[list[str] | tuple[str, ...]]


class ListContainsOperatorListContainsFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[Literal["contains", "not-contains"]]
    value: Required[int | str | None]


class ProfilePropertyConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-property"]]
    property: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | StringPhoneOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class ProfileRegionConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-region"]]
    in_region: Required[bool]
    region: Required[Literal["european_union", "united_states"]]


class ProfilePredictiveAnalyticsDateConditionParam(TypedDict, total=False):
    dimension: Required[Literal["expected_date_of_next_purchase"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]
    type: Required[Literal["profile-predictive-analytics"]]


class ProfilePredictiveAnalyticsNumericConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[
        Literal[
            "average_days_between_orders",
            "average_order_value",
            "churn_probability",
            "historic_clv",
            "historic_number_of_orders",
            "predicted_clv",
            "predicted_number_of_orders",
            "total_clv",
        ]
    ]
    filter: Required[NumericOperatorNumericFilterParam]


class ProfilePredictiveAnalyticsStringFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["equals"] | Literal["not-equals"]]
    value: Required[Literal["likely_female", "likely_male", "uncertain"]]


class ProfilePredictiveAnalyticsStringConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[Literal["predicted_gender"]]
    filter: Required[ProfilePredictiveAnalyticsStringFilterParam]


class ProfilePredictiveAnalyticsChannelAffinityPriorityFilterParam(
    TypedDict, total=False
):
    type: Literal["numeric"]
    operator: Required[Literal["equals"]]
    value: Required[int]


class ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam(
    TypedDict, total=False
):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[Literal["channel_affinity"]]
    measurement: Required[Literal["priority"]]
    predicted_channel: Required[Literal["email", "push", "sms", "whatsapp"]]
    filter: Required[ProfilePredictiveAnalyticsChannelAffinityPriorityFilterParam]


class ProfilePredictiveAnalyticsChannelAffinityRankFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["equals"] | Literal["not-equals"]]
    value: Required[Literal["high", "low", "medium"]]


class ProfilePredictiveAnalyticsChannelAffinityRankConditionParam(
    TypedDict, total=False
):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[Literal["channel_affinity"]]
    measurement: Required[Literal["rank"]]
    predicted_channel: Required[Literal["email", "push", "sms", "whatsapp"]]
    filter: Required[ProfilePredictiveAnalyticsChannelAffinityRankFilterParam]


class IntegerFilterParam(TypedDict, total=False):
    type: Literal["numeric"]
    operator: Required[
        Literal[
            "equals",
            "greater-than",
            "greater-than-or-equal",
            "less-than",
            "less-than-or-equal",
            "not-equals",
        ]
    ]
    value: Required[int]


class NumericRangeFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[Literal["between"]]
    start: Required[int | float]
    end: Required[int | float]


class ProfileHasCustomObjectFilterParam(TypedDict, total=False):
    property_id: Required[int]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class ProfileHasCustomObjectConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-has-custom-object"]]
    object_type_id: Required[str]
    object_type_relationship_id: Required[str]
    filter: Required[IntegerFilterParam]
    filters: Required[Sequence[ProfileHasCustomObjectFilterParam]]


class EffectiveDateFilterParam(TypedDict, total=False):
    field: Required[Literal["effective_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]


class RecordedDateFilterParam(TypedDict, total=False):
    field: Required[Literal["recorded_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]


class MethodFilterParam(TypedDict, total=False):
    field: Required[Literal["subscribe_method"]]
    method: Required[
        Literal[
            "api",
            "back_in_stock",
            "bigcommerce",
            "bulk_remove",
            "campaign_monitor",
            "carrier_deactivation",
            "checkout",
            "constant_contact",
            "exact_target",
            "facebook",
            "failed_age_gate",
            "inbound_message",
            "integration",
            "mad_mimi",
            "magento_two",
            "mailbox_provider",
            "manual_add",
            "manual_import",
            "manual_remove",
            "message_blocked",
            "netsuite",
            "preference_page",
            "provided_landline",
            "provided_no_age",
            "sftp",
            "shopify",
            "social_instagram_message",
            "spam_complaint",
            "square",
            "wix",
            "woocommerce",
        ]
    ]


class FormSubscribeFilterParam(TypedDict, total=False):
    field: Required[Literal["subscribe_method"]]
    method: Required[Literal["form"]]
    filter: InStringArrayFilterParam | None


class ExplicitlyReachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["explicitly_reachable"]]
    filters: Required[
        Sequence[
            EffectiveDateFilterParam
            | RecordedDateFilterParam
            | MethodFilterParam
            | FormSubscribeFilterParam
        ]
    ]


class ImplicitlyReachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_reachable"]]


class ImplicitlyOrExplicitlyReachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_or_explicitly_reachable"]]


class ExplicitlyUnreachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["explicitly_unreachable"]]
    filters: Required[
        Sequence[
            EffectiveDateFilterParam
            | RecordedDateFilterParam
            | MethodFilterParam
            | FormSubscribeFilterParam
        ]
    ]


class ImplicitlyUnreachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_unreachable"]]


class ImplicitlyOrExplicitlyUnreachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_or_explicitly_unreachable"]]


class ProfilePermissionsConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-permissions"]]
    permission: Required[
        ExplicitlyReachableParam
        | ImplicitlyReachableParam
        | ImplicitlyOrExplicitlyReachableParam
        | ExplicitlyUnreachableParam
        | ImplicitlyUnreachableParam
        | ImplicitlyOrExplicitlyUnreachableParam
    ]
    channel: Required[
        Literal[
            "email_click_tracking",
            "email_open_tracking",
            "whatsapp_marketing",
            "whatsapp_transactional",
        ]
    ]


class ProfileMetricFunnelStepsParam(TypedDict, total=False):
    metric_exists: Required[bool]
    metric_id: Required[str]
    metric_filters: Sequence[ProfileMetricPropertyFilterParam] | None


class SegmentsProfileMetricFunnelConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-metric-funnel"]]
    timeframe_filter: Required[
        StaticDateRangeFilterParam
        | RelativeDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
    ]
    completion_window_seconds: (
        Literal[
            "DAYS_1",
            "DAYS_180",
            "DAYS_3",
            "DAYS_30",
            "DAYS_5",
            "DAYS_90",
            "HOURS_1",
            "WEEKS_1",
            "YEARS_1",
        ]
        | None
    )
    steps: Required[Sequence[ProfileMetricFunnelStepsParam]]


class ConditionGroupParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | SegmentsProfileMetricConditionParam
            | ProfileMarketingConsentConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePropertyConditionParam
            | ProfileRegionConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | SegmentsProfileMetricFunnelConditionParam
        ]
    ]


class SegmentDefinitionParam(TypedDict, total=False):
    condition_groups: Required[Sequence[ConditionGroupParam]]


class CreateSegmentAttributes(TypedDict, total=False):
    name: Required[str]
    definition: Required[SegmentDefinitionParam]
    is_starred: bool | None


class UpdateSegmentAttributes(TypedDict, total=False):
    definition: SegmentDefinitionParam | None
    name: str | None
    is_starred: bool | None
    is_active: bool | None
