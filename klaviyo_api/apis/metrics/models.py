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


class BooleanFilter(KlaviyoModel):
    type: Annotated[Literal["boolean"], Field(title="BooleanFilterType")]
    operator: Annotated[
        Literal["equals"],
        Field(
            description="Operators for boolean filters.", title="BooleanFilterOperator"
        ),
    ]
    value: bool


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class CustomMetricDefinitionAggregationMethod(OpenStrEnum):
    """
    Method of aggregation for custom metric measurements. If a metric has a `value` aggregation method, it will be treated as a revenue metric, such as a Placed Order metric. If a metric has a `count` aggregation method, it will only be able to report on conversions like an Active on Site metric.

    """

    count = "count"
    value = "value"


class CustomMetricEnum(RootModel[Literal["custom-metric"]]):
    root: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")]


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


class CustomMetricResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")] = (
        "custom-metric"
    )
    id: str


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")]
    id: str


class GetMetricPropertyResponseCollectionAttributes(KlaviyoModel):
    label: Annotated[
        str,
        Field(
            description="The label for this metric property", examples=["Categories"]
        ),
    ]
    property: Annotated[
        str,
        Field(
            description="The property for this metric property", examples=["Categories"]
        ),
    ]
    inferred_type: Annotated[
        str,
        Field(description="Inferred type for this metric property", examples=["List"]),
    ]
    sample_values: list[int | float | str | bool] | None = None


class GetMetricPropertyResponseAttributes(
    GetMetricPropertyResponseCollectionAttributes
):
    pass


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


class ListRegexOperatorListContainsFilterOperator(OpenStrEnum):
    """
    Operators for list regex filters.
    """

    contains_ends_with = "contains-ends-with"
    contains_starts_with = "contains-starts-with"
    not_contains_ends_with = "not-contains-ends-with"
    not_contains_starts_with = "not-contains-starts-with"


class ListRegexOperatorListContainsFilter(KlaviyoModel):
    type: Annotated[
        Literal["list"], Field(title="ListRegexOperatorListContainsFilterType")
    ]
    operator: Annotated[
        ListRegexOperatorListContainsFilterOperator,
        Field(
            description="Operators for list regex filters.",
            title="ListRegexOperatorListContainsFilterOperator",
        ),
    ]
    value: Annotated[int | str | None, Field(...)]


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


class MappedMetricPartialUpdateQueryResourceId(OpenStrEnum):
    """
    The type of mapping.
    """

    added_to_cart = "added_to_cart"
    cancelled_sales = "cancelled_sales"
    ordered_product = "ordered_product"
    refunded_sales = "refunded_sales"
    revenue = "revenue"
    started_checkout = "started_checkout"
    viewed_product = "viewed_product"


class MappedMetricPartialUpdateQueryRelationshipsCustomMetric(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CustomMetricResourceIdentifier, Field(title="CustomMetricResourceIdentifier")
    ]


class MappedMetricResponseAttributes(KlaviyoModel):
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this mapping was last updated.",
            examples=["2025-04-15T00:00:00Z"],
        ),
    ]


class MetricAggregateQueryMeasurements(StrEnum):
    """
    Supported measurements for aggregation
    """

    count = "count"
    sum_value = "sum_value"
    unique = "unique"


class MetricAggregateQueryInterval(StrEnum):
    """
    Aggregation interval, e.g. "hour", "day", "week", "month"
    """

    day = "day"
    hour = "hour"
    month = "month"
    week = "week"


class MetricAggregateQueryBy(StrEnum):
    """
    Supported dimensions for grouping and filtering.

    If adding a new dimension, the following will also need to be updated:
        - adding the key in keys.py
        - adding an AppMetricDimension to library.py
        - adding a new entry to the dict in the __init__ method of StaticSchema using the key from keys.py and the
            AppMetricDimension from library.py
    """

    attributed_channel = "$attributed_channel"
    attributed_flow = "$attributed_flow"
    attributed_message = "$attributed_message"
    attributed_variation = "$attributed_variation"
    campaign_channel = "$campaign_channel"
    flow = "$flow"
    flow_channel = "$flow_channel"
    message = "$message"
    message_send_cohort = "$message_send_cohort"
    usage_amount = "$usage_amount"
    value_currency = "$value_currency"
    variation = "$variation"
    variation_send_cohort = "$variation_send_cohort"
    bot_click = "Bot Click"
    bounce_type = "Bounce Type"
    campaign_name = "Campaign Name"
    client_canonical = "Client Canonical"
    client_name = "Client Name"
    client_type = "Client Type"
    email_domain = "Email Domain"
    failure_source = "Failure Source"
    failure_type = "Failure Type"
    from_number = "From Number"
    from_phone_region = "From Phone Region"
    inbox_provider = "Inbox Provider"
    list = "List"
    message_format = "Message Format"
    message_name = "Message Name"
    message_type = "Message Type"
    method = "Method"
    segment_count = "Segment Count"
    subject = "Subject"
    to_number = "To Number"
    to_phone_region = "To Phone Region"
    url = "URL"
    form_id = "form_id"


class MetricAggregateQuerySort(StrEnum):
    """
    Provide a sort key (e.g. -$message)
    """

    attributed_channel = "$attributed_channel"
    attributed_channel_desc = "-$attributed_channel"
    attributed_flow = "$attributed_flow"
    attributed_flow_desc = "-$attributed_flow"
    attributed_message = "$attributed_message"
    attributed_message_desc = "-$attributed_message"
    attributed_variation = "$attributed_variation"
    attributed_variation_desc = "-$attributed_variation"
    campaign_channel = "$campaign_channel"
    campaign_channel_desc = "-$campaign_channel"
    flow = "$flow"
    flow_desc = "-$flow"
    flow_channel = "$flow_channel"
    flow_channel_desc = "-$flow_channel"
    message = "$message"
    message_desc = "-$message"
    message_send_cohort = "$message_send_cohort"
    message_send_cohort_desc = "-$message_send_cohort"
    usage_amount = "$usage_amount"
    usage_amount_desc = "-$usage_amount"
    value_currency = "$value_currency"
    value_currency_desc = "-$value_currency"
    variation = "$variation"
    variation_desc = "-$variation"
    variation_send_cohort = "$variation_send_cohort"
    variation_send_cohort_desc = "-$variation_send_cohort"
    bot_click = "Bot Click"
    bot_click_desc = "-Bot Click"
    bounce_type = "Bounce Type"
    bounce_type_desc = "-Bounce Type"
    campaign_name = "Campaign Name"
    campaign_name_desc = "-Campaign Name"
    client_canonical = "Client Canonical"
    client_canonical_desc = "-Client Canonical"
    client_name = "Client Name"
    client_name_desc = "-Client Name"
    client_type = "Client Type"
    client_type_desc = "-Client Type"
    email_domain = "Email Domain"
    email_domain_desc = "-Email Domain"
    failure_source = "Failure Source"
    failure_source_desc = "-Failure Source"
    failure_type = "Failure Type"
    failure_type_desc = "-Failure Type"
    from_number = "From Number"
    from_number_desc = "-From Number"
    from_phone_region = "From Phone Region"
    from_phone_region_desc = "-From Phone Region"
    inbox_provider = "Inbox Provider"
    inbox_provider_desc = "-Inbox Provider"
    list = "List"
    list_desc = "-List"
    message_format = "Message Format"
    message_format_desc = "-Message Format"
    message_name = "Message Name"
    message_name_desc = "-Message Name"
    message_type = "Message Type"
    message_type_desc = "-Message Type"
    method = "Method"
    method_desc = "-Method"
    segment_count = "Segment Count"
    segment_count_desc = "-Segment Count"
    subject = "Subject"
    subject_desc = "-Subject"
    to_number = "To Number"
    to_number_desc = "-To Number"
    to_phone_region = "To Phone Region"
    to_phone_region_desc = "-To Phone Region"
    url = "URL"
    url_desc = "-URL"
    count = "count"
    count_desc = "-count"
    form_id = "form_id"
    form_id_desc = "-form_id"
    sum_value = "sum_value"
    sum_value_desc = "-sum_value"
    unique = "unique"
    unique_desc = "-unique"


class MetricAggregateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    metric_id: Annotated[
        str,
        Field(
            description="The metric ID used in the aggregation.", examples=["0rG4eQ"]
        ),
    ]
    page_cursor: Annotated[
        str | None,
        Field(
            description="Optional pagination cursor to iterate over large result sets"
        ),
    ] = None
    measurements: Annotated[
        list[MetricAggregateQueryMeasurements],
        Field(
            description="Measurement key, e.g. `unique`, `sum_value`, `count`",
            examples=[["count"]],
        ),
    ]
    interval: Annotated[
        MetricAggregateQueryInterval | None,
        Field(
            description='Aggregation interval, e.g. "hour", "day", "week", "month"',
            examples=["day"],
            title="MetricAggregateQueryInterval",
        ),
    ] = "day"
    page_size: Annotated[
        int | None,
        Field(
            description="Alter the maximum number of returned rows in a single page of aggregation results",
            examples=[500],
        ),
    ] = 500
    by: Annotated[
        list[MetricAggregateQueryBy] | None,
        Field(
            description="Optional attribute(s) used for partitioning by the aggregation function",
            examples=[["$message"]],
        ),
    ] = None
    return_fields: Annotated[
        list[str] | None, Field(description="Provide fields to limit the returned data")
    ] = None
    filter: Annotated[
        list[str],
        Field(
            description="List of filters, must include time range using ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).\n            These filters follow a similar format to those in `GET` requests, the primary difference is that this endpoint asks for a list.\n            The time range can be filtered by providing a `greater-or-equal` and a `less-than` filter on the `datetime` field.",
            examples=[
                [
                    "greater-or-equal(datetime,2022-12-01T00:00:00)",
                    "less-than(datetime,2022-12-08T00:00:00)",
                ]
            ],
        ),
    ]
    timezone: Annotated[
        str | None,
        Field(
            description="The timezone used for processing the query, e.g. `'America/New_York'`.\n            This field is validated against a list of common timezones from the [IANA Time Zone Database](https://www.iana.org/time-zones).\n            While most are supported, a few notable exceptions are `Factory`, `Europe/Kyiv` and `Pacific/Kanton`. This field is case-sensitive.",
            examples=["America/New_York"],
        ),
    ] = "UTC"
    sort: Annotated[
        MetricAggregateQuerySort | None,
        Field(
            description="Provide a sort key (e.g. -$message)",
            title="MetricAggregateQuerySort",
        ),
    ] = None


class MetricAggregateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["metric-aggregate"], Field(title="MetricAggregateEnum")] = (
        "metric-aggregate"
    )
    attributes: Annotated[
        MetricAggregateQueryAttributes, Field(title="MetricAggregateQueryAttributes")
    ]


class MetricAggregateRowDTO(KlaviyoModel):
    dimensions: Annotated[
        list[str],
        Field(
            description="List of dimensions associated with this set of measurements"
        ),
    ]
    measurements: Annotated[
        dict[str, Any],
        Field(
            description="Dictionary of measurement_key, values",
            title="MetricAggregateRowDTOMeasurements",
        ),
    ]


class MetricEnum(RootModel[Literal["metric"]]):
    root: Annotated[Literal["metric"], Field(title="MetricEnum")]


class MetricPropertyResponseAttributes(KlaviyoModel):
    label: Annotated[
        str,
        Field(
            description="The label for this metric property", examples=["Categories"]
        ),
    ]
    property: Annotated[
        str,
        Field(
            description="The property for this metric property", examples=["Categories"]
        ),
    ]
    inferred_type: Annotated[
        str,
        Field(description="Inferred type for this metric property", examples=["List"]),
    ]


class MetricResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["metric"], Field(title="MetricEnum")] = "metric"
    id: str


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


class NumericOperatorNumericFilterOperator(OpenStrEnum):
    """
    Operators for numeric filters.
    """

    equals = "equals"
    greater_than = "greater-than"
    greater_than_or_equal = "greater-than-or-equal"
    less_than = "less-than"
    less_than_or_equal = "less-than-or-equal"
    not_equals = "not-equals"


class NumericOperatorNumericFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="NumericOperatorNumericFilterType")]
    operator: Annotated[
        NumericOperatorNumericFilterOperator,
        Field(
            description="Operators for numeric filters.",
            title="NumericOperatorNumericFilterOperator",
        ),
    ]
    value: int | float


class Links(KlaviyoModel):
    self: str


class PatchMappedMetricResponseAttributes(MappedMetricResponseAttributes):
    pass


class PostMetricAggregateResponseAttributes(KlaviyoModel):
    dates: Annotated[
        list[AwareDatetime], Field(description="The dates of the query range")
    ]
    data: Annotated[
        list[MetricAggregateRowDTO], Field(description="Aggregation result data")
    ]


class PostMetricAggregateResponseData(KlaviyoModel):
    type: Annotated[Literal["metric-aggregate"], Field(title="MetricAggregateEnum")] = (
        "metric-aggregate"
    )
    id: Annotated[
        str, Field(description="Ephemeral ID associated with the aggregation query")
    ]
    attributes: Annotated[
        PostMetricAggregateResponseAttributes,
        Field(title="PostMetricAggregateResponseAttributes"),
    ]
    links: Links


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class StringInArrayFilter(KlaviyoModel):
    operator: Annotated[Literal["in"], Field(title="StringInArrayFilterOperator")]
    value: list[str]
    type: Annotated[Literal["string"], Field(title="StringInArrayFilterType")]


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


class CustomMetricCondition(KlaviyoModel):
    property: str
    filter: (
        NumericOperatorNumericFilter
        | StringInArrayFilter
        | ExistenceOperatorExistenceFilter
        | BooleanFilter
        | StringOperatorStringFilter
        | ListContainsOperatorListContainsFilter
        | ListRegexOperatorListContainsFilter
        | ListSubstringFilter
        | UnknownVariant
    )


class CustomMetricGroup(KlaviyoModel):
    metric_id: Annotated[
        str, Field(description="The ID of the metric that composes the custom metric.")
    ]
    metric_filters: Annotated[
        list[CustomMetricCondition] | None,
        Field(
            description="An optional array of objects for filtering on properties of the metric."
        ),
    ] = None
    value_property: Annotated[
        str | None,
        Field(
            description="\nIf the custom metric has a `value` aggregation method, the `value_property` of each `metric_group` of the `definition` should specify the property to calculate the conversion value. If null, the default `$value` property will be used.\n"
        ),
    ] = None


class CustomMetricResponseRelationshipsMetrics(KlaviyoModel):
    data: list[MetricResponseResource | MetricResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class CustomMetricResponseRelationships(KlaviyoModel):
    metrics: Annotated[
        CustomMetricResponseRelationshipsMetrics | None,
        Field(title="CustomMetricResponseRelationshipsMetrics"),
    ] = None


class FlowResponseRelationshipsFlowActions(KlaviyoModel):
    data: list[FlowActionResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")]
    id: str


class FlowResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResourceIdentifier] | None = None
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


class GetCustomMetricMetricsRelationshipsResponseCollection(KlaviyoModel):
    data: list[MetricResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetFlowResponseCollection(KlaviyoModel):
    data: list[FlowResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetMappedMetricCustomMetricRelationshipResponse(KlaviyoModel):
    data: Annotated[
        CustomMetricResourceIdentifier, Field(title="CustomMetricResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMappedMetricMetricRelationshipResponse(KlaviyoModel):
    data: Annotated[MetricResourceIdentifier, Field(title="MetricResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMetricFlowTriggersRelationshipsResponseCollection(KlaviyoModel):
    data: list[FlowResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class MetricPropertyResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["metric-property"], Field(title="MetricPropertyEnum")]
    id: str


class GetMetricPropertiesRelationshipsResponseCollection(KlaviyoModel):
    data: list[MetricPropertyResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetMetricPropertyMetricRelationshipResponse(
    GetMappedMetricMetricRelationshipResponse
):
    pass


class MappedMetricPartialUpdateQueryRelationshipsMetric(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[MetricResourceIdentifier, Field(title="MetricResourceIdentifier")]


class MappedMetricPartialUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    metric: Annotated[
        MappedMetricPartialUpdateQueryRelationshipsMetric | None,
        Field(title="MappedMetricPartialUpdateQueryRelationshipsMetric"),
    ] = None
    custom_metric: Annotated[
        MappedMetricPartialUpdateQueryRelationshipsCustomMetric | None,
        Field(
            alias="custom-metric",
            title="MappedMetricPartialUpdateQueryRelationshipsCustomMetric",
        ),
    ] = None


class MappedMetricPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["mapped-metric"], Field(title="MappedMetricEnum")] = (
        "mapped-metric"
    )
    id: Annotated[
        MappedMetricPartialUpdateQueryResourceId | None,
        Field(
            description="The type of mapping.",
            examples=["revenue"],
            title="MappedMetricPartialUpdateQueryResourceId",
        ),
    ] = None
    relationships: Annotated[
        MappedMetricPartialUpdateQueryRelationships | None,
        Field(title="MappedMetricPartialUpdateQueryRelationships"),
    ] = None


class MappedMetricResponseRelationshipsMetric(KlaviyoModel):
    data: Annotated[
        MetricResponseResource | MetricResourceIdentifier | None,
        Field(title="MetricResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class MappedMetricResponseRelationshipsCustomMetric(KlaviyoModel):
    data: Annotated[
        CustomMetricResponseResource | CustomMetricResourceIdentifier | None,
        Field(title="CustomMetricResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class MappedMetricResponseRelationships(KlaviyoModel):
    metric: Annotated[
        MappedMetricResponseRelationshipsMetric | None,
        Field(title="MappedMetricResponseRelationshipsMetric"),
    ] = None
    custom_metric: Annotated[
        MappedMetricResponseRelationshipsCustomMetric | None,
        Field(
            alias="custom-metric", title="MappedMetricResponseRelationshipsCustomMetric"
        ),
    ] = None


class MappedMetricResponseResource(KlaviyoModel):
    type: Annotated[Literal["mapped-metric"], Field(title="MappedMetricEnum")] = (
        "mapped-metric"
    )
    id: Annotated[
        MappedMetricPartialUpdateQueryResourceId,
        Field(
            description="The type of mapping.",
            examples=["revenue"],
            title="MappedMetricResponseResourceId",
        ),
    ]
    attributes: Annotated[
        MappedMetricResponseAttributes, Field(title="MappedMetricResponseAttributes")
    ]
    relationships: Annotated[
        MappedMetricResponseRelationships | None,
        Field(title="MappedMetricResponseRelationships"),
    ] = None
    links: Links


class MetricAggregateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: MetricAggregateQueryResource


class MetricPropertyResponseRelationshipsMetric(
    MappedMetricResponseRelationshipsMetric
):
    pass


class MetricPropertyResponseRelationships(KlaviyoModel):
    metric: Annotated[
        MetricPropertyResponseRelationshipsMetric | None,
        Field(title="MetricPropertyResponseRelationshipsMetric"),
    ] = None


class MetricPropertyResponseResource(KlaviyoModel):
    type: Annotated[Literal["metric-property"], Field(title="MetricPropertyEnum")] = (
        "metric-property"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the metric property",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        MetricPropertyResponseAttributes,
        Field(title="MetricPropertyResponseAttributes"),
    ]
    relationships: Annotated[
        MetricPropertyResponseRelationships | None,
        Field(title="MetricPropertyResponseRelationships"),
    ] = None
    links: Links


class MetricResponseRelationshipsFlowTriggers(KlaviyoModel):
    data: list[FlowResponseResource | FlowResourceIdentifier] | None = None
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


class PatchCustomMetricResponseRelationshipsMetrics(
    CustomMetricResponseRelationshipsMetrics
):
    pass


class PatchCustomMetricResponseRelationships(KlaviyoModel):
    metrics: Annotated[
        PatchCustomMetricResponseRelationshipsMetrics | None,
        Field(title="PatchCustomMetricResponseRelationshipsMetrics"),
    ] = None


class PatchMappedMetricResponseRelationshipsMetric(
    MappedMetricResponseRelationshipsMetric
):
    pass


class PatchMappedMetricResponseRelationshipsCustomMetric(
    MappedMetricResponseRelationshipsCustomMetric
):
    pass


class PatchMappedMetricResponseRelationships(KlaviyoModel):
    metric: Annotated[
        PatchMappedMetricResponseRelationshipsMetric | None,
        Field(title="PatchMappedMetricResponseRelationshipsMetric"),
    ] = None
    custom_metric: Annotated[
        PatchMappedMetricResponseRelationshipsCustomMetric | None,
        Field(
            alias="custom-metric",
            title="PatchMappedMetricResponseRelationshipsCustomMetric",
        ),
    ] = None


class PatchMappedMetricResponseData(KlaviyoModel):
    type: Annotated[Literal["mapped-metric"], Field(title="MappedMetricEnum")] = (
        "mapped-metric"
    )
    id: Annotated[
        MappedMetricPartialUpdateQueryResourceId,
        Field(
            description="The type of mapping.",
            examples=["revenue"],
            title="PatchMappedMetricResponseDataId",
        ),
    ]
    attributes: Annotated[
        PatchMappedMetricResponseAttributes,
        Field(title="PatchMappedMetricResponseAttributes"),
    ]
    relationships: Annotated[
        PatchMappedMetricResponseRelationships | None,
        Field(title="PatchMappedMetricResponseRelationships"),
    ] = None
    links: Links


class PatchMappedMetricResponse(KlaviyoModel):
    data: Annotated[
        PatchMappedMetricResponseData, Field(title="PatchMappedMetricResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCustomMetricResponseRelationshipsMetrics(
    CustomMetricResponseRelationshipsMetrics
):
    pass


class PostCustomMetricResponseRelationships(KlaviyoModel):
    metrics: Annotated[
        PostCustomMetricResponseRelationshipsMetrics | None,
        Field(title="PostCustomMetricResponseRelationshipsMetrics"),
    ] = None


class PostMetricAggregateResponse(KlaviyoModel):
    data: Annotated[
        PostMetricAggregateResponseData, Field(title="PostMetricAggregateResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class CustomMetricDefinition(KlaviyoModel):
    aggregation_method: Annotated[
        CustomMetricDefinitionAggregationMethod,
        Field(
            description="Method of aggregation for custom metric measurements. If a metric has a `value` aggregation method, it will be treated as a revenue metric, such as a Placed Order metric. If a metric has a `count` aggregation method, it will only be able to report on conversions like an Active on Site metric.\n",
            title="CustomMetricDefinitionAggregationMethod",
        ),
    ]
    metric_groups: list[CustomMetricGroup]


class CustomMetricPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(
            description="The name for this custom metric. Names must be unique across the account.         Attempting to create a metric with a duplicate name will return a 400 status code.",
            examples=["My custom metric"],
        ),
    ] = None
    definition: Annotated[
        CustomMetricDefinition | None,
        Field(
            description="The definition of a custom metric. It is composed of a list of         `metric_groups`. Each group specifies how to query a particular metric with         customized filters and the value property to calculate conversion value measurements         (if applicable). The groups are combined with `AND` relationships, i.e., conversion         and conversion value measurements for each group will be added together to get the final         result. Filtering on `$extra` properties is not supported and         will return a 400 status code.",
            examples=[
                {
                    "aggregation_method": "value",
                    "metric_groups": [
                        {
                            "metric_id": "AAAAAA",
                            "metric_filters": [
                                {
                                    "property": "my_string_property",
                                    "filter": {
                                        "type": "string",
                                        "operator": "starts-with",
                                        "value": "some_substring",
                                    },
                                },
                                {
                                    "property": "my_numeric_property",
                                    "filter": {
                                        "type": "numeric",
                                        "operator": "greater-than-or-equal",
                                        "value": 999,
                                    },
                                },
                            ],
                            "value_property": "$value",
                        },
                        {
                            "metric_id": "BBBBBB",
                            "metric_filters": [
                                {
                                    "property": "my_boolean_property",
                                    "filter": {
                                        "type": "boolean",
                                        "operator": "equals",
                                        "value": False,
                                    },
                                },
                                {
                                    "property": "my_list_property",
                                    "filter": {
                                        "type": "list",
                                        "operator": "contains",
                                        "value": "some_value_in_a_list",
                                    },
                                },
                            ],
                            "value_property": "my_numeric_property",
                        },
                    ],
                }
            ],
        ),
    ] = None


class CustomMetricPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")] = (
        "custom-metric"
    )
    id: Annotated[
        str | None,
        Field(
            description="The ID of the custom metric",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ] = None
    attributes: Annotated[
        CustomMetricPartialUpdateQueryAttributes,
        Field(title="CustomMetricPartialUpdateQueryAttributes"),
    ]


class CustomMetricResponseAttributes(KlaviyoModel):
    name: Annotated[
        str,
        Field(
            description="The name for this custom metric. Names must be unique across the account.         Attempting to create a metric with a duplicate name will return a 400 status code.",
            examples=["My custom metric"],
        ),
    ]
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this custom metric was created.",
            examples=["2025-04-15T00:00:00Z"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this custom metric was updated.",
            examples=["2025-04-15T00:00:00Z"],
        ),
    ]
    definition: Annotated[
        CustomMetricDefinition,
        Field(
            description="The definition of a custom metric. It is composed of a list of         `metric_groups`. Each group specifies how to query a particular metric with         customized filters and the value property to calculate conversion value measurements         (if applicable). The groups are combined with `AND` relationships, i.e., conversion         and conversion value measurements for each group will be added together to get the final         result. Filtering on `$extra` properties is not supported and         will return a 400 status code.",
            examples=[
                {
                    "aggregation_method": "value",
                    "metric_groups": [
                        {
                            "metric_id": "AAAAAA",
                            "metric_filters": [
                                {
                                    "property": "my_string_property",
                                    "filter": {
                                        "type": "string",
                                        "operator": "starts-with",
                                        "value": "some_substring",
                                    },
                                },
                                {
                                    "property": "my_numeric_property",
                                    "filter": {
                                        "type": "numeric",
                                        "operator": "greater-than-or-equal",
                                        "value": 999,
                                    },
                                },
                            ],
                            "value_property": "$value",
                        },
                        {
                            "metric_id": "BBBBBB",
                            "metric_filters": [
                                {
                                    "property": "my_boolean_property",
                                    "filter": {
                                        "type": "boolean",
                                        "operator": "equals",
                                        "value": False,
                                    },
                                },
                                {
                                    "property": "my_list_property",
                                    "filter": {
                                        "type": "list",
                                        "operator": "contains",
                                        "value": "some_value_in_a_list",
                                    },
                                },
                            ],
                            "value_property": "my_numeric_property",
                        },
                    ],
                }
            ],
        ),
    ]


class CustomMetricResponseResource(KlaviyoModel):
    type: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")] = (
        "custom-metric"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the custom metric",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        CustomMetricResponseAttributes, Field(title="CustomMetricResponseAttributes")
    ]
    relationships: Annotated[
        CustomMetricResponseRelationships | None,
        Field(title="CustomMetricResponseRelationships"),
    ] = None
    links: Links


class GetCustomMetricResponseCollection(KlaviyoModel):
    data: list[CustomMetricResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[MetricResponseResource] | None = None


class GetCustomMetricResponse(KlaviyoModel):
    data: CustomMetricResponseResource
    included: list[MetricResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMappedMetricResponseCollection(KlaviyoModel):
    data: list[MappedMetricResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                MetricResponseResource | CustomMetricResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "custom-metric", "metric")]
        ]
        | None
    ) = None


class GetMappedMetricResponse(KlaviyoModel):
    data: MappedMetricResponseResource
    included: (
        list[
            Annotated[
                MetricResponseResource | CustomMetricResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "custom-metric", "metric")]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMetricPropertyResponseCollectionItem(MetricPropertyResponseResource):
    type: Annotated[Literal["metric-property"], Field(title="MetricPropertyEnum")] = (
        "metric-property"
    )
    attributes: Annotated[
        GetMetricPropertyResponseCollectionAttributes,
        Field(title="GetMetricPropertyResponseCollectionAttributes"),
    ]


class GetMetricPropertyResponseCollection(KlaviyoModel):
    data: list[GetMetricPropertyResponseCollectionItem]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetMetricPropertyResponseData(MetricPropertyResponseResource):
    type: Annotated[Literal["metric-property"], Field(title="MetricPropertyEnum")] = (
        "metric-property"
    )
    attributes: Annotated[
        GetMetricPropertyResponseAttributes,
        Field(title="GetMetricPropertyResponseAttributes"),
    ]


class GetMetricPropertyResponse(KlaviyoModel):
    data: Annotated[
        GetMetricPropertyResponseData, Field(title="GetMetricPropertyResponseData")
    ]
    included: list[MetricResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetMetricResponseCollection(KlaviyoModel):
    data: list[MetricResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[FlowResponseResource] | None = None


class GetMetricResponse(KlaviyoModel):
    data: MetricResponseResource
    included: list[FlowResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class MappedMetricPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: MappedMetricPartialUpdateQueryResource


class PatchCustomMetricResponseAttributes(CustomMetricResponseAttributes):
    pass


class PatchCustomMetricResponseData(KlaviyoModel):
    type: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")] = (
        "custom-metric"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the custom metric",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PatchCustomMetricResponseAttributes,
        Field(title="PatchCustomMetricResponseAttributes"),
    ]
    relationships: Annotated[
        PatchCustomMetricResponseRelationships | None,
        Field(title="PatchCustomMetricResponseRelationships"),
    ] = None
    links: Links


class PatchCustomMetricResponse(KlaviyoModel):
    data: Annotated[
        PatchCustomMetricResponseData, Field(title="PatchCustomMetricResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCustomMetricResponseAttributes(CustomMetricResponseAttributes):
    pass


class PostCustomMetricResponseData(KlaviyoModel):
    type: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")] = (
        "custom-metric"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the custom metric",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PostCustomMetricResponseAttributes,
        Field(title="PostCustomMetricResponseAttributes"),
    ]
    relationships: Annotated[
        PostCustomMetricResponseRelationships | None,
        Field(title="PostCustomMetricResponseRelationships"),
    ] = None
    links: Links


class PostCustomMetricResponse(KlaviyoModel):
    data: Annotated[
        PostCustomMetricResponseData, Field(title="PostCustomMetricResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class CustomMetricCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(
            description="The name for this custom metric. Names must be unique across the account.         Attempting to create a metric with a duplicate name will return a 400 status code.",
            examples=["My custom metric"],
        ),
    ]
    definition: Annotated[
        CustomMetricDefinition,
        Field(
            description="The definition of a custom metric. It is composed of a list of         `metric_groups`. Each group specifies how to query a particular metric with         customized filters and the value property to calculate conversion value measurements         (if applicable). The groups are combined with `AND` relationships, i.e., conversion         and conversion value measurements for each group will be added together to get the final         result. Filtering on `$extra` properties is not supported and         will return a 400 status code.",
            examples=[
                {
                    "aggregation_method": "value",
                    "metric_groups": [
                        {
                            "metric_id": "AAAAAA",
                            "metric_filters": [
                                {
                                    "property": "my_string_property",
                                    "filter": {
                                        "type": "string",
                                        "operator": "starts-with",
                                        "value": "some_substring",
                                    },
                                },
                                {
                                    "property": "my_numeric_property",
                                    "filter": {
                                        "type": "numeric",
                                        "operator": "greater-than-or-equal",
                                        "value": 999,
                                    },
                                },
                            ],
                            "value_property": "$value",
                        },
                        {
                            "metric_id": "BBBBBB",
                            "metric_filters": [
                                {
                                    "property": "my_boolean_property",
                                    "filter": {
                                        "type": "boolean",
                                        "operator": "equals",
                                        "value": False,
                                    },
                                },
                                {
                                    "property": "my_list_property",
                                    "filter": {
                                        "type": "list",
                                        "operator": "contains",
                                        "value": "some_value_in_a_list",
                                    },
                                },
                            ],
                            "value_property": "my_numeric_property",
                        },
                    ],
                }
            ],
        ),
    ]


class CustomMetricCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["custom-metric"], Field(title="CustomMetricEnum")] = (
        "custom-metric"
    )
    attributes: Annotated[
        CustomMetricCreateQueryAttributes,
        Field(title="CustomMetricCreateQueryAttributes"),
    ]


class CustomMetricPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CustomMetricPartialUpdateQueryResource


class CustomMetricCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CustomMetricCreateQueryResource
