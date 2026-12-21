# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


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


class StringInArrayFilterParam(TypedDict, total=False):
    operator: Required[Literal["in"]]
    value: Required[list[str] | tuple[str, ...]]
    type: Required[Literal["string"]]


class ExistenceOperatorExistenceFilterParam(TypedDict, total=False):
    type: Required[Literal["existence"]]
    operator: Required[Literal["is-set", "not-set"]]


class BooleanFilterParam(TypedDict, total=False):
    type: Required[Literal["boolean"]]
    operator: Required[Literal["equals"]]
    value: Required[bool]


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


class ListContainsOperatorListContainsFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[Literal["contains", "not-contains"]]
    value: Required[int | str | None]


class ListRegexOperatorListContainsFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[
        Literal[
            "contains-ends-with",
            "contains-starts-with",
            "not-contains-ends-with",
            "not-contains-starts-with",
        ]
    ]
    value: Required[int | str | None]


class ListSubstringFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[Literal["contains-substring", "not-contains-substring"]]
    value: Required[str | None]


class CustomMetricConditionParam(TypedDict, total=False):
    property: Required[str]
    filter: Required[
        NumericOperatorNumericFilterParam
        | StringInArrayFilterParam
        | ExistenceOperatorExistenceFilterParam
        | BooleanFilterParam
        | StringOperatorStringFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListRegexOperatorListContainsFilterParam
        | ListSubstringFilterParam
    ]


class CustomMetricGroupParam(TypedDict, total=False):
    metric_id: Required[str]
    metric_filters: Sequence[CustomMetricConditionParam] | None
    value_property: str | None


class CustomMetricDefinitionParam(TypedDict, total=False):
    aggregation_method: Required[Literal["count", "value"]]
    metric_groups: Required[Sequence[CustomMetricGroupParam]]


class CreateCustomMetricAttributes(TypedDict, total=False):
    name: Required[str]
    definition: Required[CustomMetricDefinitionParam]


class QueryMetricAggregatesAttributes(TypedDict, total=False):
    metric_id: Required[str]
    page_cursor: str
    measurements: Required[Sequence[Literal["count", "sum_value", "unique"]]]
    interval: Literal["day", "hour", "month", "week"] | None
    page_size: int | None
    by: (
        Sequence[
            Literal[
                "$attributed_channel",
                "$attributed_flow",
                "$attributed_message",
                "$attributed_variation",
                "$campaign_channel",
                "$flow",
                "$flow_channel",
                "$message",
                "$message_send_cohort",
                "$usage_amount",
                "$value_currency",
                "$variation",
                "$variation_send_cohort",
                "Bot Click",
                "Bounce Type",
                "Campaign Name",
                "Client Canonical",
                "Client Name",
                "Client Type",
                "Email Domain",
                "Failure Source",
                "Failure Type",
                "From Number",
                "From Phone Region",
                "Inbox Provider",
                "List",
                "Message Format",
                "Message Name",
                "Message Type",
                "Method",
                "Segment Count",
                "Subject",
                "To Number",
                "To Phone Region",
                "URL",
                "form_id",
            ]
        ]
        | None
    )
    return_fields: list[str] | tuple[str, ...] | None
    filter: Required[list[str] | tuple[str, ...]]
    timezone: str | None
    sort: Literal[
        "$attributed_channel",
        "-$attributed_channel",
        "$attributed_flow",
        "-$attributed_flow",
        "$attributed_message",
        "-$attributed_message",
        "$attributed_variation",
        "-$attributed_variation",
        "$campaign_channel",
        "-$campaign_channel",
        "$flow",
        "-$flow",
        "$flow_channel",
        "-$flow_channel",
        "$message",
        "-$message",
        "$message_send_cohort",
        "-$message_send_cohort",
        "$usage_amount",
        "-$usage_amount",
        "$value_currency",
        "-$value_currency",
        "$variation",
        "-$variation",
        "$variation_send_cohort",
        "-$variation_send_cohort",
        "Bot Click",
        "-Bot Click",
        "Bounce Type",
        "-Bounce Type",
        "Campaign Name",
        "-Campaign Name",
        "Client Canonical",
        "-Client Canonical",
        "Client Name",
        "-Client Name",
        "Client Type",
        "-Client Type",
        "Email Domain",
        "-Email Domain",
        "Failure Source",
        "-Failure Source",
        "Failure Type",
        "-Failure Type",
        "From Number",
        "-From Number",
        "From Phone Region",
        "-From Phone Region",
        "Inbox Provider",
        "-Inbox Provider",
        "List",
        "-List",
        "Message Format",
        "-Message Format",
        "Message Name",
        "-Message Name",
        "Message Type",
        "-Message Type",
        "Method",
        "-Method",
        "Segment Count",
        "-Segment Count",
        "Subject",
        "-Subject",
        "To Number",
        "-To Number",
        "To Phone Region",
        "-To Phone Region",
        "URL",
        "-URL",
        "count",
        "-count",
        "form_id",
        "-form_id",
        "sum_value",
        "-sum_value",
        "unique",
        "-unique",
    ]


class UpdateCustomMetricAttributes(TypedDict, total=False):
    name: str | None
    definition: CustomMetricDefinitionParam | None


UpdateMappedMetricRelationships = TypedDict(
    "UpdateMappedMetricRelationships",
    {"metric": "str", "custom-metric": "str"},
    total=False,
)
