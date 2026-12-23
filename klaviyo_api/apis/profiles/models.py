from __future__ import annotations
from datetime import date as date_aliased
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


class BulkProfileSuppressionsCreateJobResponseStatus(OpenStrEnum):
    """
    Status of the asynchronous job.
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class BulkProfileSuppressionsCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        BulkProfileSuppressionsCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="BulkProfileSuppressionsCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    skipped_count: Annotated[
        int | None,
        Field(
            description="The total number of profiles that have been skipped as part of the job.",
            examples=[1],
        ),
    ] = 0


class BulkProfileSuppressionsRemoveJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        BulkProfileSuppressionsCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="BulkProfileSuppressionsRemoveJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    skipped_count: Annotated[
        int | None,
        Field(
            description="The total number of profiles that have been skipped as part of the job.",
            examples=[1],
        ),
    ] = 0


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


class ClickTrackingSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["SUBSCRIBED"],
        Field(
            description='The click-tracking consent to grant. Currently supports "SUBSCRIBED".',
            examples=["SUBSCRIBED"],
            title="ClickTrackingSubscriptionParametersConsent",
        ),
    ]


class ClickTrackingUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["UNSUBSCRIBED"],
        Field(
            description='The click-tracking consent to revoke. Currently supports "UNSUBSCRIBED".',
            examples=["UNSUBSCRIBED"],
            title="ClickTrackingUnsubscriptionParametersConsent",
        ),
    ]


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


class ConversationEnum(RootModel[Literal["conversation"]]):
    root: Annotated[Literal["conversation"], Field(title="ConversationEnum")]


class ConversationResponseChannel(OpenStrEnum):
    """
    The messaging channel of the conversation.
    """

    instagram = "instagram"
    sms = "sms"
    whatsapp = "whatsapp"


class ConversationResponseAttributes(KlaviyoModel):
    channel: Annotated[
        ConversationResponseChannel,
        Field(
            description="The messaging channel of the conversation.",
            title="ConversationResponseChannel",
        ),
    ]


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


class DataSharingAndSellingSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["SUBSCRIBED"],
        Field(
            description='The consent to grant. Currently supports "SUBSCRIBED".',
            examples=["SUBSCRIBED"],
            title="DataSharingAndSellingSubscriptionParametersConsent",
        ),
    ]
    consented_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp of when the consent was gathered. This should only be used when syncing over historical consent info; providing any value requires the `historical_import` flag."
        ),
    ] = None


class DataSharingAndSellingUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["UNSUBSCRIBED"],
        Field(
            description='The consent to revoke. Currently supports "UNSUBSCRIBED".',
            examples=["UNSUBSCRIBED"],
            title="DataSharingAndSellingUnsubscriptionParametersConsent",
        ),
    ]


class DataWarehouseImportMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="DataWarehouseImportMethodFilterField")
    ]
    method: Annotated[
        Literal["data_warehouse_import"],
        Field(title="DataWarehouseImportMethodFilterMethod"),
    ]


class DeviceMetadataKlaviyoSdk(OpenStrEnum):
    """
    The name of the SDK used to create the push token.
    """

    android = "android"
    flutter = "flutter"
    flutter_community = "flutter_community"
    react_native = "react_native"
    swift = "swift"


class DeviceMetadataOsName(OpenStrEnum):
    """
    The name of the operating system on the device.
    """

    android = "android"
    ios = "ios"
    ipados = "ipados"
    macos = "macos"
    tvos = "tvos"


class DeviceMetadataEnvironment(OpenStrEnum):
    """
    The environment in which the push token was created
    """

    debug = "debug"
    release = "release"


class DeviceMetadata(KlaviyoModel):
    device_id: Annotated[
        str | None,
        Field(
            description="Relatively stable ID for the device. Will update on app uninstall and reinstall",
            examples=["1234567890"],
        ),
    ] = None
    klaviyo_sdk: Annotated[
        DeviceMetadataKlaviyoSdk | None,
        Field(
            description="The name of the SDK used to create the push token.",
            examples=["swift"],
            title="DeviceMetadataKlaviyoSdk",
        ),
    ] = None
    sdk_version: Annotated[
        str | None,
        Field(
            description="The version of the SDK used to create the push token",
            examples=["1.0.0"],
        ),
    ] = None
    device_model: Annotated[
        str | None,
        Field(description="The model of the device", examples=["iPhone12,1"]),
    ] = None
    os_name: Annotated[
        DeviceMetadataOsName | None,
        Field(
            description="The name of the operating system on the device.",
            examples=["ios"],
            title="DeviceMetadataOsName",
        ),
    ] = None
    os_version: Annotated[
        str | None,
        Field(
            description="The version of the operating system on the device",
            examples=["14.0"],
        ),
    ] = None
    manufacturer: Annotated[
        str | None,
        Field(description="The manufacturer of the device", examples=["Apple"]),
    ] = None
    app_name: Annotated[
        str | None,
        Field(
            description="The name of the app that created the push token",
            examples=["Klaviyo"],
        ),
    ] = None
    app_version: Annotated[
        str | None,
        Field(
            description="The version of the app that created the push token",
            examples=["1.0.0"],
        ),
    ] = None
    app_build: Annotated[
        str | None,
        Field(
            description="The build of the app that created the push token",
            examples=["1"],
        ),
    ] = None
    app_id: Annotated[
        str | None,
        Field(
            description="The ID of the app that created the push token",
            examples=["com.klaviyo.app"],
        ),
    ] = None
    environment: Annotated[
        DeviceMetadataEnvironment | None,
        Field(
            description="The environment in which the push token was created",
            examples=["release"],
            title="DeviceMetadataEnvironment",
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


class ErrorSource(KlaviyoModel):
    pointer: Annotated[
        str | None,
        Field(
            description="A pointer to the source of the error in the request payload.",
            examples=["/data"],
        ),
    ] = "/data"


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


class ConversationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["conversation"], Field(title="ConversationEnum")]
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


class ImportErrorEnum(RootModel[Literal["import-error"]]):
    root: Annotated[Literal["import-error"], Field(title="ImportErrorEnum")]


class ImportErrorResponseAttributes(KlaviyoModel):
    code: Annotated[
        str,
        Field(
            description="A code for classifying the error type.", examples=["invalid"]
        ),
    ]
    title: Annotated[
        str,
        Field(
            description="A high-level message about the error.",
            examples=["Invalid input"],
        ),
    ]
    detail: Annotated[
        str,
        Field(
            description="Specific details about the error.",
            examples=["The payload provided in the request is invalid."],
        ),
    ]
    source: Annotated[
        ErrorSource,
        Field(description="Additional information on the source of the error."),
    ]
    original_payload: Annotated[
        dict[str, Any] | None, Field(title="ImportErrorResponseOriginalPayload")
    ] = None


class ImportErrorResponseResource(KlaviyoModel):
    type: Annotated[Literal["import-error"], Field(title="ImportErrorEnum")] = (
        "import-error"
    )
    id: Annotated[
        str,
        Field(
            description="Unique identifier for the error.",
            examples=["e4eebb08-b055-4a6f-bb13-c8cb69c9eb94"],
        ),
    ]
    attributes: Annotated[
        ImportErrorResponseAttributes, Field(title="ImportErrorResponseAttributes")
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


class ListResponseOptInProcess(OpenStrEnum):
    """
    The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.
    """

    double_opt_in = "double_opt_in"
    single_opt_in = "single_opt_in"


class ListResponseAttributes(KlaviyoModel):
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
        ListResponseOptInProcess | None,
        Field(
            description="The opt-in process for this list. Valid values: 'double_opt_in', 'single_opt_in'.",
            examples=["double_opt_in"],
            title="ListResponseOptInProcess",
        ),
    ] = None


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")]
    id: str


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


class OnlyRelatedLinks(KlaviyoModel):
    related: str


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


class OpenTrackingSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["SUBSCRIBED"],
        Field(
            description='The open-tracking consent to grant. Currently supports "SUBSCRIBED".',
            examples=["SUBSCRIBED"],
            title="OpenTrackingSubscriptionParametersConsent",
        ),
    ]


class OpenTrackingUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["UNSUBSCRIBED"],
        Field(
            description='The open-tracking consent to revoke. Currently supports "UNSUBSCRIBED".',
            examples=["UNSUBSCRIBED"],
            title="OpenTrackingUnsubscriptionParametersConsent",
        ),
    ]


class PatchIdentifiers(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    append: Annotated[dict[str, Any] | None, Field(title="PatchIdentifiersAppend")] = (
        None
    )
    unappend: Annotated[
        dict[str, Any] | None, Field(title="PatchIdentifiersUnappend")
    ] = None


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: str


class PostBulkProfileSuppressionsCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        BulkProfileSuppressionsCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostBulkProfileSuppressionsCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    skipped_count: Annotated[
        int | None,
        Field(
            description="The total number of profiles that have been skipped as part of the job.",
            examples=[1],
        ),
    ] = 0


class PostBulkProfileSuppressionsRemoveJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        BulkProfileSuppressionsCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostBulkProfileSuppressionsRemoveJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    skipped_count: Annotated[
        int | None,
        Field(
            description="The total number of profiles that have been skipped as part of the job.",
            examples=[1],
        ),
    ] = 0


class PostProfileImportJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        BulkProfileSuppressionsCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostProfileImportJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    started_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job started processing in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class ImportErrorResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["import-error"], Field(title="ImportErrorEnum")]
    id: str


class PostProfileImportJobResponseRelationshipsImportErrors(KlaviyoModel):
    data: list[ImportErrorResponseResource | ImportErrorResourceIdentifier] | None = (
        None
    )
    links: OnlyRelatedLinks | None = None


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


class ProfileImportJobCreateQueryRelationshipsLists(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[ListResourceIdentifier]


class ProfileImportJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    lists: Annotated[
        ProfileImportJobCreateQueryRelationshipsLists | None,
        Field(title="ProfileImportJobCreateQueryRelationshipsLists"),
    ] = None


class ProfileImportJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        BulkProfileSuppressionsCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="ProfileImportJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    started_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job started processing in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: str


class ProfileImportJobResponseRelationshipsImportErrors(
    PostProfileImportJobResponseRelationshipsImportErrors
):
    pass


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


class ProfileMergeQueryRelationshipsProfiles(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[ProfileResourceIdentifier]


class ProfileMergeQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profiles: Annotated[
        ProfileMergeQueryRelationshipsProfiles,
        Field(title="ProfileMergeQueryRelationshipsProfiles"),
    ]


class ProfileMergeQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile-merge"], Field(title="ProfileMergeEnum")] = (
        "profile-merge"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the destination profile to merge into",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ]
    relationships: Annotated[
        ProfileMergeQueryRelationships, Field(title="ProfileMergeQueryRelationships")
    ]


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


class ProfilePartialUpdateQueryAttributes(KlaviyoModel):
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
            title="ProfilePartialUpdateQueryProperties",
        ),
    ] = None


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


class ProfileResponsePluralConversationsAttributes(KlaviyoModel):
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
            title="ProfileResponsePluralConversationsProperties",
        ),
    ] = None


class ProfileSuppressionCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        str,
        Field(
            description="The email of the profile to suppress.",
            examples=["matt-kemp@klaviyo-demo.com"],
        ),
    ]


class ProfileSuppressionCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        ProfileSuppressionCreateQueryAttributes,
        Field(title="ProfileSuppressionCreateQueryAttributes"),
    ]


class ProfileSuppressionDeleteQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        str,
        Field(
            description="The email of the profile to unsuppress.",
            examples=["matt-kemp@klaviyo-demo.com"],
        ),
    ]


class ProfileSuppressionDeleteQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        ProfileSuppressionDeleteQueryAttributes,
        Field(title="ProfileSuppressionDeleteQueryAttributes"),
    ]


class ProfileUpsertQueryAttributes(KlaviyoModel):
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
            title="ProfileUpsertQueryProperties",
        ),
    ] = None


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


class PushProfileUpsertQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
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
            title="PushProfileUpsertQueryProperties",
        ),
    ] = None
    email: Annotated[
        str | None,
        Field(
            description="Individual's email address",
            examples=["sarah.mason@klaviyo-demo.com"],
        ),
    ] = None


class PushTokenCreateQueryPlatform(StrEnum):
    """
    The platform on which the push token was created.
    """

    android = "android"
    ios = "ios"


class PushTokenCreateQueryEnablementStatus(StrEnum):
    """
    This is the enablement status for the individual push token.
    """

    authorized = "AUTHORIZED"
    denied = "DENIED"
    not_determined = "NOT_DETERMINED"
    provisional = "PROVISIONAL"
    unauthorized = "UNAUTHORIZED"


class PushTokenCreateQueryVendor(StrEnum):
    """
    The vendor of the push token.
    """

    apns = "apns"
    fcm = "fcm"


class PushTokenCreateQueryBackground(StrEnum):
    """
    The background state of the push token.
    """

    available = "AVAILABLE"
    denied = "DENIED"
    restricted = "RESTRICTED"


class PushTokenDeviceMetadata(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    device_id: Annotated[
        str | None,
        Field(
            description="Relatively stable ID for the device. Will update on app uninstall and reinstall",
            examples=["1234567890"],
        ),
    ] = None
    klaviyo_sdk: Annotated[
        DeviceMetadataKlaviyoSdk | None,
        Field(
            description="The name of the SDK used to create the push token.",
            examples=["swift"],
            title="PushTokenDeviceMetadataKlaviyoSdk",
        ),
    ] = None
    sdk_version: Annotated[
        str | None,
        Field(
            description="The version of the SDK used to create the push token",
            examples=["1.0.0"],
        ),
    ] = None
    device_model: Annotated[
        str | None,
        Field(description="The model of the device", examples=["iPhone12,1"]),
    ] = None
    os_name: Annotated[
        DeviceMetadataOsName | None,
        Field(
            description="The name of the operating system on the device.",
            examples=["ios"],
            title="PushTokenDeviceMetadataOsName",
        ),
    ] = None
    os_version: Annotated[
        str | None,
        Field(
            description="The version of the operating system on the device",
            examples=["14.0"],
        ),
    ] = None
    manufacturer: Annotated[
        str | None,
        Field(description="The manufacturer of the device", examples=["Apple"]),
    ] = None
    app_name: Annotated[
        str | None,
        Field(
            description="The name of the app that created the push token",
            examples=["Klaviyo"],
        ),
    ] = None
    app_version: Annotated[
        str | None,
        Field(
            description="The version of the app that created the push token",
            examples=["1.0.0"],
        ),
    ] = None
    app_build: Annotated[
        str | None,
        Field(
            description="The build of the app that created the push token",
            examples=["1"],
        ),
    ] = None
    app_id: Annotated[
        str | None,
        Field(
            description="The ID of the app that created the push token",
            examples=["com.klaviyo.app"],
        ),
    ] = None
    environment: Annotated[
        DeviceMetadataEnvironment | None,
        Field(
            description="The environment in which the push token was created",
            examples=["release"],
            title="PushTokenDeviceMetadataEnvironment",
        ),
    ] = None


class PushTokenEntryPlatform(StrEnum):
    """
    The platform on which the push token was created. Either "ios" or "android".
    """

    android = "android"
    ios = "ios"


class PushTokenEntryVendor(StrEnum):
    """
    The vendor of the push token. Either "apns" or "fcm".
    """

    apns = "apns"
    fcm = "fcm"


class PushTokenEntryEnablementStatus(StrEnum):
    """
    The enablement status for the push token.
    """

    authorized = "AUTHORIZED"
    denied = "DENIED"
    not_determined = "NOT_DETERMINED"
    provisional = "PROVISIONAL"
    unauthorized = "UNAUTHORIZED"


class PushTokenEntry(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    token: Annotated[
        str,
        Field(
            description="A push token from APNS or FCM.", examples=["1234567890abcdef"]
        ),
    ]
    platform: Annotated[
        PushTokenEntryPlatform,
        Field(
            description='The platform on which the push token was created. Either "ios" or "android".',
            title="PushTokenEntryPlatform",
        ),
    ]
    vendor: Annotated[
        PushTokenEntryVendor,
        Field(
            description='The vendor of the push token. Either "apns" or "fcm".',
            examples=["apns"],
            title="PushTokenEntryVendor",
        ),
    ]
    enablement_status: Annotated[
        PushTokenEntryEnablementStatus | None,
        Field(
            description="The enablement status for the push token.",
            examples=["AUTHORIZED"],
            title="PushTokenEntryEnablementStatus",
        ),
    ] = None
    background: Annotated[
        PushTokenCreateQueryBackground | None,
        Field(
            description="The background state of the push token.",
            examples=["AVAILABLE"],
            title="PushTokenEntryBackground",
        ),
    ] = None
    device_metadata: Annotated[
        PushTokenDeviceMetadata | None,
        Field(description="Metadata about the device that created the push token."),
    ] = None


class PushTokenEnum(RootModel[Literal["push-token"]]):
    root: Annotated[Literal["push-token"], Field(title="PushTokenEnum")]


class PushTokenResponseEnablementStatus(OpenStrEnum):
    """
    The enablement status of the push token
    """

    authorized = "AUTHORIZED"
    denied = "DENIED"
    not_determined = "NOT_DETERMINED"
    provisional = "PROVISIONAL"
    unauthorized = "UNAUTHORIZED"


class PushTokenResponsePlatform(OpenStrEnum):
    """
    The platform of the push token('ios', 'android')
    """

    android = "android"
    ios = "ios"


class PushTokenResponseAttributes(KlaviyoModel):
    created: Annotated[
        AwareDatetime,
        Field(
            description="The time at which the token was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    token: Annotated[str, Field(description="The push token")]
    enablement_status: Annotated[
        PushTokenResponseEnablementStatus,
        Field(
            description="The enablement status of the push token",
            title="PushTokenResponseEnablementStatus",
        ),
    ]
    platform: Annotated[
        PushTokenResponsePlatform,
        Field(
            description="The platform of the push token('ios', 'android')",
            title="PushTokenResponsePlatform",
        ),
    ]
    vendor: Annotated[
        str, Field(description="The vendor of the push token('APNs', 'FCM')")
    ]
    background: Annotated[
        str, Field(description="The background state of the push token")
    ]
    recorded_date: Annotated[
        str, Field(description="The date the push token was recorded")
    ]
    metadata: Annotated[
        DeviceMetadata | None, Field(description="Metadata of device")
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


class SegmentResponseRelationshipsProfiles(KlaviyoModel):
    data: list[ProfileResponseResource | ProfileResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResponseRelationshipsFlowTriggers(KlaviyoModel):
    data: list[FlowResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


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


class SubscriptionCreateJobCreateQueryRelationshipsList(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[ListResourceIdentifier, Field(title="ListResourceIdentifier")]


class SubscriptionCreateJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    list: Annotated[
        SubscriptionCreateJobCreateQueryRelationshipsList | None,
        Field(title="SubscriptionCreateJobCreateQueryRelationshipsList"),
    ] = None


class SubscriptionDeleteJobCreateQueryRelationshipsList(
    SubscriptionCreateJobCreateQueryRelationshipsList
):
    pass


class SubscriptionDeleteJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    list: Annotated[
        SubscriptionDeleteJobCreateQueryRelationshipsList | None,
        Field(title="SubscriptionDeleteJobCreateQueryRelationshipsList"),
    ] = None


class SubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["SUBSCRIBED"],
        Field(
            description='The Consent status to be set as part of the subscribe call. Currently supports "SUBSCRIBED".',
            examples=["SUBSCRIBED"],
            title="SubscriptionParametersConsent",
        ),
    ]
    consented_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The timestamp of when the profile's consent was gathered. This should only be used when syncing over historical consent info to Klaviyo; if the `historical_import` flag is not included, providing any value for this field will raise an error."
        ),
    ] = None


class SuppressionCreateJobCreateQueryProfiles(KlaviyoModel):
    """
    The profile(s) to create suppressions for.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[ProfileSuppressionCreateQueryResource]


class SuppressionCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profiles: Annotated[
        SuppressionCreateJobCreateQueryProfiles | None,
        Field(
            description="The profile(s) to create suppressions for.",
            title="SuppressionCreateJobCreateQueryProfiles",
        ),
    ] = None


class SuppressionCreateJobCreateQueryRelationshipsList(
    SubscriptionCreateJobCreateQueryRelationshipsList
):
    pass


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str


class SuppressionCreateJobCreateQueryRelationshipsSegment(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[SegmentResourceIdentifier, Field(title="SegmentResourceIdentifier")]


class SuppressionCreateJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    list: Annotated[
        SuppressionCreateJobCreateQueryRelationshipsList | None,
        Field(title="SuppressionCreateJobCreateQueryRelationshipsList"),
    ] = None
    segment: Annotated[
        SuppressionCreateJobCreateQueryRelationshipsSegment | None,
        Field(title="SuppressionCreateJobCreateQueryRelationshipsSegment"),
    ] = None


class SuppressionCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-suppression-bulk-create-job"],
        Field(title="ProfileSuppressionBulkCreateJobEnum"),
    ] = "profile-suppression-bulk-create-job"
    attributes: Annotated[
        SuppressionCreateJobCreateQueryAttributes,
        Field(title="SuppressionCreateJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        SuppressionCreateJobCreateQueryRelationships | None,
        Field(title="SuppressionCreateJobCreateQueryRelationships"),
    ] = None


class SuppressionDeleteJobCreateQueryProfiles(KlaviyoModel):
    """
    The profile(s) to remove suppressions for.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[ProfileSuppressionDeleteQueryResource]


class SuppressionDeleteJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profiles: Annotated[
        SuppressionDeleteJobCreateQueryProfiles | None,
        Field(
            description="The profile(s) to remove suppressions for.",
            title="SuppressionDeleteJobCreateQueryProfiles",
        ),
    ] = None


class SuppressionDeleteJobCreateQueryRelationshipsList(
    SubscriptionCreateJobCreateQueryRelationshipsList
):
    pass


class SuppressionDeleteJobCreateQueryRelationshipsSegment(
    SuppressionCreateJobCreateQueryRelationshipsSegment
):
    pass


class SuppressionDeleteJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    list: Annotated[
        SuppressionDeleteJobCreateQueryRelationshipsList | None,
        Field(title="SuppressionDeleteJobCreateQueryRelationshipsList"),
    ] = None
    segment: Annotated[
        SuppressionDeleteJobCreateQueryRelationshipsSegment | None,
        Field(title="SuppressionDeleteJobCreateQueryRelationshipsSegment"),
    ] = None


class SuppressionDeleteJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-suppression-bulk-delete-job"],
        Field(title="ProfileSuppressionBulkDeleteJobEnum"),
    ] = "profile-suppression-bulk-delete-job"
    attributes: Annotated[
        SuppressionDeleteJobCreateQueryAttributes,
        Field(title="SuppressionDeleteJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        SuppressionDeleteJobCreateQueryRelationships | None,
        Field(title="SuppressionDeleteJobCreateQueryRelationships"),
    ] = None


class TagEnum(RootModel[Literal["tag"]]):
    root: Annotated[Literal["tag"], Field(title="TagEnum")]


class UnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    consent: Annotated[
        Literal["UNSUBSCRIBED"],
        Field(
            description='The Consent status to be set as part of the unsubscribe call. Currently supports "UNSUBSCRIBED".',
            examples=["UNSUBSCRIBED"],
            title="UnsubscriptionParametersConsent",
        ),
    ]


class WhatsAppSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        SubscriptionParameters | None,
        Field(
            description='The parameters to subscribe to marketing on the "WhatsApp" Channel.'
        ),
    ] = None
    transactional: Annotated[
        SubscriptionParameters | None,
        Field(
            description='The parameters to subscribe to transactional messaging on the "WhatsApp" Channel.'
        ),
    ] = None


class WhatsAppUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        UnsubscriptionParameters | None,
        Field(
            description='The parameters to unsubscribe from marketing on the "WhatsApp" channel.'
        ),
    ] = None
    transactional: Annotated[
        UnsubscriptionParameters | None,
        Field(
            description='The parameters to unsubscribe from transactional messaging on the "WhatsApp" channel.'
        ),
    ] = None
    conversational: Annotated[
        UnsubscriptionParameters | None,
        Field(
            description='The parameters to unsubscribe from conversational messaging on the "WhatsApp" channel.'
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


class BulkProfileSuppressionsCreateJobResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResponseResource | ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class BulkProfileSuppressionsCreateJobResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResponseResource | SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class BulkProfileSuppressionsCreateJobResponseRelationships(KlaviyoModel):
    lists: Annotated[
        BulkProfileSuppressionsCreateJobResponseRelationshipsLists | None,
        Field(title="BulkProfileSuppressionsCreateJobResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        BulkProfileSuppressionsCreateJobResponseRelationshipsSegments | None,
        Field(title="BulkProfileSuppressionsCreateJobResponseRelationshipsSegments"),
    ] = None


class BulkProfileSuppressionsCreateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["profile-suppression-bulk-create-job"],
        Field(title="ProfileSuppressionBulkCreateJobEnum"),
    ] = "profile-suppression-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        BulkProfileSuppressionsCreateJobResponseAttributes,
        Field(title="BulkProfileSuppressionsCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        BulkProfileSuppressionsCreateJobResponseRelationships | None,
        Field(title="BulkProfileSuppressionsCreateJobResponseRelationships"),
    ] = None
    links: Links


class BulkProfileSuppressionsRemoveJobResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class BulkProfileSuppressionsRemoveJobResponseRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class BulkProfileSuppressionsRemoveJobResponseRelationships(KlaviyoModel):
    lists: Annotated[
        BulkProfileSuppressionsRemoveJobResponseRelationshipsLists | None,
        Field(title="BulkProfileSuppressionsRemoveJobResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        BulkProfileSuppressionsRemoveJobResponseRelationshipsSegments | None,
        Field(title="BulkProfileSuppressionsRemoveJobResponseRelationshipsSegments"),
    ] = None


class BulkProfileSuppressionsRemoveJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["profile-suppression-bulk-delete-job"],
        Field(title="ProfileSuppressionBulkDeleteJobEnum"),
    ] = "profile-suppression-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        BulkProfileSuppressionsRemoveJobResponseAttributes,
        Field(title="BulkProfileSuppressionsRemoveJobResponseAttributes"),
    ]
    relationships: Annotated[
        BulkProfileSuppressionsRemoveJobResponseRelationships | None,
        Field(title="BulkProfileSuppressionsRemoveJobResponseRelationships"),
    ] = None
    links: Links


class ConversationResponseRelationshipsProfile(KlaviyoModel):
    data: Annotated[
        ProfileResponseResource | ProfileResourceIdentifier | None,
        Field(title="ProfileResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ConversationResponseRelationships(KlaviyoModel):
    profile: Annotated[
        ConversationResponseRelationshipsProfile | None,
        Field(title="ConversationResponseRelationshipsProfile"),
    ] = None


class ConversationResponseResource(KlaviyoModel):
    type: Annotated[Literal["conversation"], Field(title="ConversationEnum")] = (
        "conversation"
    )
    id: str
    attributes: Annotated[
        ConversationResponseAttributes, Field(title="ConversationResponseAttributes")
    ]
    relationships: Annotated[
        ConversationResponseRelationships | None,
        Field(title="ConversationResponseRelationships"),
    ] = None
    links: Links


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


class EmailSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        SubscriptionParameters | None,
        Field(
            description='The parameters to subscribe to on the "EMAIL" Channel. Currently supports "MARKETING".'
        ),
    ] = None
    open_tracking: Annotated[
        OpenTrackingSubscriptionParameters | None,
        Field(
            description='The open-tracking consent to grant on the "EMAIL" channel. Open-tracking consent is recorded on the profile only; it does not by itself add the profile to a list specified in the request.'
        ),
    ] = None
    click_tracking: Annotated[
        ClickTrackingSubscriptionParameters | None,
        Field(
            description='The click-tracking consent to grant on the "EMAIL" channel. Click-tracking consent is recorded on the profile only; it does not by itself add the profile to a list specified in the request.'
        ),
    ] = None


class EmailUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        UnsubscriptionParameters | None,
        Field(
            description='The parameters to unsubscribe from marketing on the "EMAIL" channel.'
        ),
    ] = None
    open_tracking: Annotated[
        OpenTrackingUnsubscriptionParameters | None,
        Field(
            description='The open-tracking consent to revoke on the "EMAIL" channel.'
        ),
    ] = None
    click_tracking: Annotated[
        ClickTrackingUnsubscriptionParameters | None,
        Field(
            description='The click-tracking consent to revoke on the "EMAIL" channel.'
        ),
    ] = None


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


class GetBulkProfileSuppressionsCreateJobResponse(KlaviyoModel):
    data: BulkProfileSuppressionsCreateJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBulkProfileSuppressionsCreateJobResponseCollection(KlaviyoModel):
    data: list[BulkProfileSuppressionsCreateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetBulkProfileSuppressionsRemoveJobResponse(KlaviyoModel):
    data: BulkProfileSuppressionsRemoveJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBulkProfileSuppressionsRemoveJobResponseCollection(KlaviyoModel):
    data: list[BulkProfileSuppressionsRemoveJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetConversationResponse(KlaviyoModel):
    data: Annotated[
        ConversationResponseResource, Field(title="GetConversationResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetConversationResponseCollection(KlaviyoModel):
    data: list[ConversationResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetImportErrorResponseCollection(KlaviyoModel):
    data: list[ImportErrorResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileBulkImportJobListsRelationshipsResponseCollection(KlaviyoModel):
    data: list[ListResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileBulkImportJobProfilesRelationshipsResponseCollection(KlaviyoModel):
    data: list[ProfileResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileConversationRelationshipResponse(KlaviyoModel):
    data: Annotated[
        ConversationResourceIdentifier, Field(title="ConversationResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetProfileConversationsRelationshipsResponseCollection(KlaviyoModel):
    data: list[ConversationResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileListsRelationshipsResponseCollection(
    GetProfileBulkImportJobListsRelationshipsResponseCollection
):
    pass


class PushTokenResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["push-token"], Field(title="PushTokenEnum")]
    id: str


class GetProfilePushTokensRelationshipsResponseCollection(KlaviyoModel):
    data: list[PushTokenResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileSegmentsRelationshipsResponseCollection(KlaviyoModel):
    data: list[SegmentResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetPushTokenProfileRelationshipResponse(KlaviyoModel):
    data: Annotated[ProfileResourceIdentifier, Field(title="ProfileResourceIdentifier")]
    links: Links | None = None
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


class ListResponseRelationshipsProfiles(SegmentResponseRelationshipsProfiles):
    pass


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")]
    id: str


class ListResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class ListResponseRelationshipsFlowTriggers(SegmentResponseRelationshipsFlowTriggers):
    pass


class ListResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        ListResponseRelationshipsProfiles | None,
        Field(title="ListResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        ListResponseRelationshipsTags | None,
        Field(title="ListResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        ListResponseRelationshipsFlowTriggers | None,
        Field(alias="flow-triggers", title="ListResponseRelationshipsFlowTriggers"),
    ] = None


class ListResponseResource(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this list. Generated by Klaviyo.",
            examples=["Y6nRLr"],
        ),
    ]
    attributes: Annotated[ListResponseAttributes, Field(title="ListResponseAttributes")]
    relationships: Annotated[
        ListResponseRelationships | None, Field(title="ListResponseRelationships")
    ] = None
    links: Links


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


class PatchProfileResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class PatchProfileResponseRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class PatchProfileResponseRelationshipsPushTokens(KlaviyoModel):
    data: list[PushTokenResponseResource | PushTokenResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class PatchProfileResponseRelationships(KlaviyoModel):
    lists: Annotated[
        PatchProfileResponseRelationshipsLists | None,
        Field(title="PatchProfileResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        PatchProfileResponseRelationshipsSegments | None,
        Field(title="PatchProfileResponseRelationshipsSegments"),
    ] = None
    push_tokens: Annotated[
        PatchProfileResponseRelationshipsPushTokens | None,
        Field(alias="push-tokens", title="PatchProfileResponseRelationshipsPushTokens"),
    ] = None


class PostBulkProfileSuppressionsCreateJobResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class PostBulkProfileSuppressionsCreateJobResponseRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class PostBulkProfileSuppressionsCreateJobResponseRelationships(KlaviyoModel):
    lists: Annotated[
        PostBulkProfileSuppressionsCreateJobResponseRelationshipsLists | None,
        Field(title="PostBulkProfileSuppressionsCreateJobResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        PostBulkProfileSuppressionsCreateJobResponseRelationshipsSegments | None,
        Field(
            title="PostBulkProfileSuppressionsCreateJobResponseRelationshipsSegments"
        ),
    ] = None


class PostBulkProfileSuppressionsCreateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["profile-suppression-bulk-create-job"],
        Field(title="ProfileSuppressionBulkCreateJobEnum"),
    ] = "profile-suppression-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostBulkProfileSuppressionsCreateJobResponseAttributes,
        Field(title="PostBulkProfileSuppressionsCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostBulkProfileSuppressionsCreateJobResponseRelationships | None,
        Field(title="PostBulkProfileSuppressionsCreateJobResponseRelationships"),
    ] = None
    links: Links


class PostBulkProfileSuppressionsCreateJobResponse(KlaviyoModel):
    data: Annotated[
        PostBulkProfileSuppressionsCreateJobResponseData,
        Field(title="PostBulkProfileSuppressionsCreateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostBulkProfileSuppressionsRemoveJobResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class PostBulkProfileSuppressionsRemoveJobResponseRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class PostBulkProfileSuppressionsRemoveJobResponseRelationships(KlaviyoModel):
    lists: Annotated[
        PostBulkProfileSuppressionsRemoveJobResponseRelationshipsLists | None,
        Field(title="PostBulkProfileSuppressionsRemoveJobResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        PostBulkProfileSuppressionsRemoveJobResponseRelationshipsSegments | None,
        Field(
            title="PostBulkProfileSuppressionsRemoveJobResponseRelationshipsSegments"
        ),
    ] = None


class PostBulkProfileSuppressionsRemoveJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["profile-suppression-bulk-delete-job"],
        Field(title="ProfileSuppressionBulkDeleteJobEnum"),
    ] = "profile-suppression-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostBulkProfileSuppressionsRemoveJobResponseAttributes,
        Field(title="PostBulkProfileSuppressionsRemoveJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostBulkProfileSuppressionsRemoveJobResponseRelationships | None,
        Field(title="PostBulkProfileSuppressionsRemoveJobResponseRelationships"),
    ] = None
    links: Links


class PostBulkProfileSuppressionsRemoveJobResponse(KlaviyoModel):
    data: Annotated[
        PostBulkProfileSuppressionsRemoveJobResponseData,
        Field(title="PostBulkProfileSuppressionsRemoveJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostProfileImportJobResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class PostProfileImportJobResponseRelationshipsProfiles(
    SegmentResponseRelationshipsProfiles
):
    pass


class PostProfileImportJobResponseRelationships(KlaviyoModel):
    lists: Annotated[
        PostProfileImportJobResponseRelationshipsLists | None,
        Field(title="PostProfileImportJobResponseRelationshipsLists"),
    ] = None
    profiles: Annotated[
        PostProfileImportJobResponseRelationshipsProfiles | None,
        Field(title="PostProfileImportJobResponseRelationshipsProfiles"),
    ] = None
    import_errors: Annotated[
        PostProfileImportJobResponseRelationshipsImportErrors | None,
        Field(
            alias="import-errors",
            title="PostProfileImportJobResponseRelationshipsImportErrors",
        ),
    ] = None


class PostProfileImportJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["profile-bulk-import-job"], Field(title="ProfileBulkImportJobEnum")
    ] = "profile-bulk-import-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostProfileImportJobResponseAttributes,
        Field(title="PostProfileImportJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostProfileImportJobResponseRelationships | None,
        Field(title="PostProfileImportJobResponseRelationships"),
    ] = None
    links: Links


class PostProfileImportJobResponse(KlaviyoModel):
    data: Annotated[
        PostProfileImportJobResponseData,
        Field(title="PostProfileImportJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostProfileMergeResponseData(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")]
    id: Annotated[
        str,
        Field(
            description="The ID of the destination profile that was merged into",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ]
    links: Links


class PostProfileMergeResponse(KlaviyoModel):
    data: Annotated[
        PostProfileMergeResponseData, Field(title="PostProfileMergeResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostProfileResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class PostProfileResponseRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class PostProfileResponseRelationshipsPushTokens(
    PatchProfileResponseRelationshipsPushTokens
):
    pass


class PostProfileResponseRelationships(KlaviyoModel):
    lists: Annotated[
        PostProfileResponseRelationshipsLists | None,
        Field(title="PostProfileResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        PostProfileResponseRelationshipsSegments | None,
        Field(title="PostProfileResponseRelationshipsSegments"),
    ] = None
    push_tokens: Annotated[
        PostProfileResponseRelationshipsPushTokens | None,
        Field(alias="push-tokens", title="PostProfileResponseRelationshipsPushTokens"),
    ] = None


class ProfileCreateQueryAttributes(KlaviyoModel):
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
            title="ProfileCreateQueryProperties",
        ),
    ] = None


class ProfileCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        ProfileCreateQueryAttributes, Field(title="ProfileCreateQueryAttributes")
    ]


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


class ProfileImportJobResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class ProfileImportJobResponseRelationshipsProfiles(
    SegmentResponseRelationshipsProfiles
):
    pass


class ProfileImportJobResponseRelationships(KlaviyoModel):
    lists: Annotated[
        ProfileImportJobResponseRelationshipsLists | None,
        Field(title="ProfileImportJobResponseRelationshipsLists"),
    ] = None
    profiles: Annotated[
        ProfileImportJobResponseRelationshipsProfiles | None,
        Field(title="ProfileImportJobResponseRelationshipsProfiles"),
    ] = None
    import_errors: Annotated[
        ProfileImportJobResponseRelationshipsImportErrors | None,
        Field(
            alias="import-errors",
            title="ProfileImportJobResponseRelationshipsImportErrors",
        ),
    ] = None


class ProfileImportJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["profile-bulk-import-job"], Field(title="ProfileBulkImportJobEnum")
    ] = "profile-bulk-import-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        ProfileImportJobResponseAttributes,
        Field(title="ProfileImportJobResponseAttributes"),
    ]
    relationships: Annotated[
        ProfileImportJobResponseRelationships | None,
        Field(title="ProfileImportJobResponseRelationships"),
    ] = None
    links: Links


class ProfileMergeQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileMergeQueryResource


class ProfileMeta(KlaviyoModel):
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


class ProfilePartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ProfilePartialUpdateQueryAttributes,
        Field(title="ProfilePartialUpdateQueryAttributes"),
    ]
    meta: ProfileMeta | None = None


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


class ProfileResponseRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class ProfileResponseRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class ProfileResponseRelationshipsPushTokens(
    PatchProfileResponseRelationshipsPushTokens
):
    pass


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


class ProfileResponsePluralConversationsRelationshipsLists(
    BulkProfileSuppressionsCreateJobResponseRelationshipsLists
):
    pass


class ProfileResponsePluralConversationsRelationshipsSegments(
    BulkProfileSuppressionsCreateJobResponseRelationshipsSegments
):
    pass


class ProfileResponsePluralConversationsRelationshipsPushTokens(
    PatchProfileResponseRelationshipsPushTokens
):
    pass


class ProfileResponsePluralConversationsRelationshipsConversations(KlaviyoModel):
    data: list[ConversationResponseResource | ConversationResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class ProfileResponsePluralConversationsRelationships(KlaviyoModel):
    lists: Annotated[
        ProfileResponsePluralConversationsRelationshipsLists | None,
        Field(title="ProfileResponsePluralConversationsRelationshipsLists"),
    ] = None
    segments: Annotated[
        ProfileResponsePluralConversationsRelationshipsSegments | None,
        Field(title="ProfileResponsePluralConversationsRelationshipsSegments"),
    ] = None
    push_tokens: Annotated[
        ProfileResponsePluralConversationsRelationshipsPushTokens | None,
        Field(
            alias="push-tokens",
            title="ProfileResponsePluralConversationsRelationshipsPushTokens",
        ),
    ] = None
    conversations: Annotated[
        ProfileResponsePluralConversationsRelationshipsConversations | None,
        Field(title="ProfileResponsePluralConversationsRelationshipsConversations"),
    ] = None


class ProfileResponsePluralConversationsResource(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ProfileResponsePluralConversationsAttributes,
        Field(title="ProfileResponsePluralConversationsAttributes"),
    ]
    relationships: Annotated[
        ProfileResponsePluralConversationsRelationships | None,
        Field(title="ProfileResponsePluralConversationsRelationships"),
    ] = None
    links: Links


class ProfileUpsertQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo."
        ),
    ] = None
    attributes: Annotated[
        ProfileUpsertQueryAttributes, Field(title="ProfileUpsertQueryAttributes")
    ]
    meta: ProfileMeta | None = None


class PushChannel(KlaviyoModel):
    marketing: Annotated[
        PushMarketing | None,
        Field(description="The mobile push marketing subscription."),
    ] = None


class PushProfileUpsertQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo."
        ),
    ] = None
    attributes: Annotated[
        PushProfileUpsertQueryAttributes,
        Field(title="PushProfileUpsertQueryAttributes"),
    ]
    meta: ProfileMeta | None = None


class PushSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        SubscriptionParameters,
        Field(
            description='The parameters to subscribe to marketing on the "Push" channel.'
        ),
    ]
    tokens: Annotated[
        list[PushTokenEntry] | None,
        Field(description="A list of push tokens to register for this profile."),
    ] = None
    anonymous_id: Annotated[
        str | None,
        Field(
            description="An anonymous identifier for push-only profiles with no email/phone."
        ),
    ] = None


class PushTokenCreateQueryProfile(KlaviyoModel):
    """
    The profile associated with the push token to create/update
    """

    model_config = ConfigDict(extra="forbid")
    data: PushProfileUpsertQueryResource


class PushTokenCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    token: Annotated[
        str,
        Field(description="A push token from APNS or FCM.", examples=["1234567890"]),
    ]
    platform: Annotated[
        PushTokenCreateQueryPlatform,
        Field(
            description="The platform on which the push token was created.",
            title="PushTokenCreateQueryPlatform",
        ),
    ]
    enablement_status: Annotated[
        PushTokenCreateQueryEnablementStatus | None,
        Field(
            description="This is the enablement status for the individual push token.",
            examples=["AUTHORIZED"],
            title="PushTokenCreateQueryEnablementStatus",
        ),
    ] = "AUTHORIZED"
    vendor: Annotated[
        PushTokenCreateQueryVendor,
        Field(
            description="The vendor of the push token.",
            examples=["apns"],
            title="PushTokenCreateQueryVendor",
        ),
    ]
    background: Annotated[
        PushTokenCreateQueryBackground | None,
        Field(
            description="The background state of the push token.",
            examples=["AVAILABLE"],
            title="PushTokenCreateQueryBackground",
        ),
    ] = "AVAILABLE"
    device_metadata: Annotated[
        DeviceMetadata | None,
        Field(description="Metadata about the device that created the push token"),
    ] = None
    profile: Annotated[
        PushTokenCreateQueryProfile,
        Field(
            description="The profile associated with the push token to create/update",
            title="PushTokenCreateQueryProfile",
        ),
    ]


class PushTokenCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["push-token"], Field(title="PushTokenEnum")] = "push-token"
    attributes: Annotated[
        PushTokenCreateQueryAttributes, Field(title="PushTokenCreateQueryAttributes")
    ]


class PushTokenResponseRelationshipsProfile(ConversationResponseRelationshipsProfile):
    pass


class PushTokenResponseRelationships(KlaviyoModel):
    profile: Annotated[
        PushTokenResponseRelationshipsProfile | None,
        Field(title="PushTokenResponseRelationshipsProfile"),
    ] = None


class PushTokenResponseResource(KlaviyoModel):
    type: Annotated[Literal["push-token"], Field(title="PushTokenEnum")] = "push-token"
    id: Annotated[str, Field(description="ID of push token")]
    attributes: Annotated[
        PushTokenResponseAttributes, Field(title="PushTokenResponseAttributes")
    ]
    relationships: Annotated[
        PushTokenResponseRelationships | None,
        Field(title="PushTokenResponseRelationships"),
    ] = None
    links: Links


class PushUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        UnsubscriptionParameters,
        Field(
            description='The parameters to unsubscribe from marketing on the "Push" channel.'
        ),
    ]
    tokens: Annotated[
        list[PushTokenEntry],
        Field(description="A list of push tokens to unsubscribe/remove."),
    ]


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


class SMSSubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        SubscriptionParameters | None,
        Field(
            description='The parameters to subscribe to marketing on the "SMS" Channel.'
        ),
    ] = None
    transactional: Annotated[
        SubscriptionParameters | None,
        Field(
            description='The parameters to subscribe to transactional messaging on the "SMS" Channel.'
        ),
    ] = None


class SMSUnsubscriptionParameters(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    marketing: Annotated[
        UnsubscriptionParameters | None,
        Field(
            description='The parameters to unsubscribe from marketing on the "SMS" channel.'
        ),
    ] = None
    transactional: Annotated[
        UnsubscriptionParameters | None,
        Field(
            description='The parameters to unsubscribe from transactional messaging on the "SMS" channel.'
        ),
    ] = None


class SegmentResponseRelationshipsTags(ListResponseRelationshipsTags):
    pass


class SegmentResponseRelationships(KlaviyoModel):
    profiles: Annotated[
        SegmentResponseRelationshipsProfiles | None,
        Field(title="SegmentResponseRelationshipsProfiles"),
    ] = None
    tags: Annotated[
        SegmentResponseRelationshipsTags | None,
        Field(title="SegmentResponseRelationshipsTags"),
    ] = None
    flow_triggers: Annotated[
        SegmentResponseRelationshipsFlowTriggers | None,
        Field(alias="flow-triggers", title="SegmentResponseRelationshipsFlowTriggers"),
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


class SubscriptionChannels(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        EmailSubscriptionParameters | None,
        Field(
            description='The subscription parameters to subscribe to on the "EMAIL" Channel.'
        ),
    ] = None
    sms: Annotated[
        SMSSubscriptionParameters | None,
        Field(
            description='The subscription parameters to subscribe to on the "SMS" Channel.'
        ),
    ] = None
    whatsapp: Annotated[
        WhatsAppSubscriptionParameters | None,
        Field(
            description='The subscription parameters to subscribe to on the "WhatsApp" Channel.'
        ),
    ] = None
    push: Annotated[
        PushSubscriptionParameters | None,
        Field(
            description='The subscription parameters to subscribe to on the "Push" Channel.'
        ),
    ] = None
    data_sharing_and_selling: Annotated[
        DataSharingAndSellingSubscriptionParameters | None,
        Field(description="The profile's consent to sharing and selling its data."),
    ] = None


class SuppressionCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SuppressionCreateJobCreateQueryResource


class SuppressionDeleteJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SuppressionDeleteJobCreateQueryResource


class UnsubscriptionChannels(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        EmailUnsubscriptionParameters | None,
        Field(
            description='The subscription parameters to unsubscribe from the "EMAIL" Channel.'
        ),
    ] = None
    sms: Annotated[
        SMSUnsubscriptionParameters | None,
        Field(
            description='The subscription parameters to unsubscribe from the "SMS" Channel.'
        ),
    ] = None
    whatsapp: Annotated[
        WhatsAppUnsubscriptionParameters | None,
        Field(
            description='The subscription parameters to unsubscribe from the "WhatsApp" Channel.'
        ),
    ] = None
    push: Annotated[
        PushUnsubscriptionParameters | None,
        Field(
            description='The subscription parameters to unsubscribe from the "Push" Channel.'
        ),
    ] = None
    data_sharing_and_selling: Annotated[
        DataSharingAndSellingUnsubscriptionParameters | None,
        Field(
            description="The profile's consent to sharing and selling its data to revoke."
        ),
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


class GetListResponseCollection(KlaviyoModel):
    data: list[ListResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileImportJobResponseCollection(KlaviyoModel):
    data: list[ProfileImportJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileImportJobResponse(KlaviyoModel):
    data: ProfileImportJobResponseResource
    included: list[ListResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetPushTokenResponseCollection(KlaviyoModel):
    data: list[PushTokenResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[ProfileResponseResource] | None = None


class GetPushTokenResponse(KlaviyoModel):
    data: PushTokenResponseResource
    included: list[ProfileResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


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


class ProfileCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileCreateQueryResource


class ProfileHasCustomCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-has-custom-object"],
        Field(title="ProfileHasCustomConditionType"),
    ]
    object_type_id: str
    object_type_relationship_id: str
    filter: IntegerFilter
    filters: list[ProfileHasCustomFilter]


class ProfileImportJobCreateQueryProfiles(KlaviyoModel):
    """
    Array of profiles to create or update
    """

    model_config = ConfigDict(extra="forbid")
    data: list[ProfileUpsertQueryResource]


class ProfileImportJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profiles: Annotated[
        ProfileImportJobCreateQueryProfiles,
        Field(
            description="Array of profiles to create or update",
            title="ProfileImportJobCreateQueryProfiles",
        ),
    ]


class ProfileImportJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-bulk-import-job"], Field(title="ProfileBulkImportJobEnum")
    ] = "profile-bulk-import-job"
    attributes: Annotated[
        ProfileImportJobCreateQueryAttributes,
        Field(title="ProfileImportJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        ProfileImportJobCreateQueryRelationships | None,
        Field(title="ProfileImportJobCreateQueryRelationships"),
    ] = None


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


class ProfilePartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfilePartialUpdateQueryResource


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


class ProfileSubscriptionCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        str | None,
        Field(
            description="The email address relating to the email subscription included in `subscriptions`. If the email channel is omitted from `subscriptions`, this will be set on the profile.",
            examples=["matt-kemp@klaviyo-demo.com"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="The phone number relating to the SMS subscription included in `subscriptions`. If the SMS channel is omitted from `subscriptions`, this will be set on the profile. This must be in E.164 format.",
            examples=["+15005550006"],
        ),
    ] = None
    subscriptions: Annotated[
        SubscriptionChannels,
        Field(
            description="Specifies the channel and message types that the profile will be consented to."
        ),
    ]
    age_gated_date_of_birth: Annotated[
        date_aliased | None,
        Field(
            description="The profile's date of birth. This field is required to update SMS consent for accounts using age-gating: https://help.klaviyo.com/hc/en-us/articles/17252552814875"
        ),
    ] = None


class ProfileSubscriptionCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the profile to subscribe. If provided, this will be used to perform the lookup.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ProfileSubscriptionCreateQueryAttributes,
        Field(title="ProfileSubscriptionCreateQueryAttributes"),
    ]


class ProfileSubscriptionDeleteQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        str | None,
        Field(
            description="The email address to unsubscribe.",
            examples=["matt-kemp@klaviyo-demo.com"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="The phone number to unsubscribe. This must be in E.164 format.",
            examples=["+15005550006"],
        ),
    ] = None
    subscriptions: Annotated[
        UnsubscriptionChannels,
        Field(
            description="Specifies the channel and message types that the profile will have consent revoked from."
        ),
    ]


class ProfileSubscriptionDeleteQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the profile to unsubscribe.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ProfileSubscriptionDeleteQueryAttributes,
        Field(title="ProfileSubscriptionDeleteQueryAttributes"),
    ]


class ProfileUpsertQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileUpsertQueryResource


class PushTokenCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: PushTokenCreateQueryResource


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


class SubscriptionCreateJobCreateQueryProfiles(KlaviyoModel):
    """
    The profile(s) to subscribe
    """

    model_config = ConfigDict(extra="forbid")
    data: list[ProfileSubscriptionCreateQueryResource]


class SubscriptionCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    custom_source: Annotated[
        str | None,
        Field(
            description="A custom method detail or source to store on the consent records.",
            examples=["Marketing Event"],
        ),
    ] = None
    profiles: Annotated[
        SubscriptionCreateJobCreateQueryProfiles,
        Field(
            description="The profile(s) to subscribe",
            title="SubscriptionCreateJobCreateQueryProfiles",
        ),
    ]
    historical_import: Annotated[
        bool | None,
        Field(
            description="Whether this subscription is part of a historical import. If true, the consented_at field must be provided for each profile."
        ),
    ] = False


class SubscriptionCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-subscription-bulk-create-job"],
        Field(title="ProfileSubscriptionBulkCreateJobEnum"),
    ] = "profile-subscription-bulk-create-job"
    attributes: Annotated[
        SubscriptionCreateJobCreateQueryAttributes,
        Field(title="SubscriptionCreateJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        SubscriptionCreateJobCreateQueryRelationships | None,
        Field(title="SubscriptionCreateJobCreateQueryRelationships"),
    ] = None


class SubscriptionDeleteJobCreateQueryProfiles(KlaviyoModel):
    """
    The profile(s) to unsubscribe
    """

    model_config = ConfigDict(extra="forbid")
    data: list[ProfileSubscriptionDeleteQueryResource]


class SubscriptionDeleteJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profiles: Annotated[
        SubscriptionDeleteJobCreateQueryProfiles,
        Field(
            description="The profile(s) to unsubscribe",
            title="SubscriptionDeleteJobCreateQueryProfiles",
        ),
    ]


class SubscriptionDeleteJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-subscription-bulk-delete-job"],
        Field(title="ProfileSubscriptionBulkDeleteJobEnum"),
    ] = "profile-subscription-bulk-delete-job"
    attributes: Annotated[
        SubscriptionDeleteJobCreateQueryAttributes,
        Field(title="SubscriptionDeleteJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        SubscriptionDeleteJobCreateQueryRelationships | None,
        Field(title="SubscriptionDeleteJobCreateQueryRelationships"),
    ] = None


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


class GetProfileResponseCollectionAttributes(GetProfileResponseAttributes):
    pass


class GetProfileResponseCollectionItem(ProfileResponseResource):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        GetProfileResponseCollectionAttributes,
        Field(title="GetProfileResponseCollectionAttributes"),
    ]


class GetProfileResponseCollection(KlaviyoModel):
    data: list[GetProfileResponseCollectionItem]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetProfileResponsePluralConversationsCollectionAttributes(KlaviyoModel):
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
            title="ProfileResponsePluralConversationsProperties",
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


class GetProfileResponsePluralConversationsCollectionItem(
    ProfileResponsePluralConversationsResource
):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        GetProfileResponsePluralConversationsCollectionAttributes,
        Field(title="GetProfileResponsePluralConversationsCollectionAttributes"),
    ]


class GetProfileResponsePluralConversationsCollection(KlaviyoModel):
    data: list[GetProfileResponsePluralConversationsCollectionItem]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                ConversationResponseResource | PushTokenResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "conversation", "push-token")
            ]
        ]
        | None
    ) = None


class GetProfileResponsePluralConversationsAttributes(
    GetProfileResponsePluralConversationsCollectionAttributes
):
    pass


class GetProfileResponsePluralConversationsData(
    ProfileResponsePluralConversationsResource
):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    attributes: Annotated[
        GetProfileResponsePluralConversationsAttributes,
        Field(title="GetProfileResponsePluralConversationsAttributes"),
    ]


class PatchProfileResponseAttributes(KlaviyoModel):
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
            title="PatchProfileResponseProperties",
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


class PatchProfileResponseData(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        PatchProfileResponseAttributes, Field(title="PatchProfileResponseAttributes")
    ]
    relationships: Annotated[
        PatchProfileResponseRelationships | None,
        Field(title="PatchProfileResponseRelationships"),
    ] = None
    links: Links


class PatchProfileResponse(KlaviyoModel):
    data: Annotated[PatchProfileResponseData, Field(title="PatchProfileResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostProfileResponseAttributes(KlaviyoModel):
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
            title="PostProfileResponseProperties",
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


class PostProfileResponseData(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        PostProfileResponseAttributes, Field(title="PostProfileResponseAttributes")
    ]
    relationships: Annotated[
        PostProfileResponseRelationships | None,
        Field(title="PostProfileResponseRelationships"),
    ] = None
    links: Links


class PostProfileResponse(KlaviyoModel):
    data: Annotated[PostProfileResponseData, Field(title="PostProfileResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class ProfileImportJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileImportJobCreateQueryResource


class SegmentDefinition(KlaviyoModel):
    condition_groups: Annotated[
        list[ConditionGroup],
        Field(
            description="Condition groups are combined with AND: a profile must match every group to be in the segment. To require several conditions at once, put each condition in its own condition group."
        ),
    ]


class SegmentResponseAttributes(KlaviyoModel):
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


class SegmentResponseResource(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str
    attributes: Annotated[
        SegmentResponseAttributes, Field(title="SegmentResponseAttributes")
    ]
    relationships: Annotated[
        SegmentResponseRelationships | None, Field(title="SegmentResponseRelationships")
    ] = None
    links: Links


class SubscriptionCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SubscriptionCreateJobCreateQueryResource


class SubscriptionDeleteJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SubscriptionDeleteJobCreateQueryResource


class GetProfileResponsePluralConversations(KlaviyoModel):
    data: Annotated[
        GetProfileResponsePluralConversationsData,
        Field(title="GetProfileResponsePluralConversationsData"),
    ]
    included: (
        list[
            Annotated[
                ListResponseResource
                | SegmentResponseResource
                | ConversationResponseResource
                | PushTokenResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "conversation", "list", "push-token", "segment"),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetSegmentResponseCollection(KlaviyoModel):
    data: list[SegmentResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
