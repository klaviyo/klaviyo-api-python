# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class TimeframeParam(TypedDict, total=False):
    key: Required[
        Literal[
            "last_12_months",
            "last_30_days",
            "last_365_days",
            "last_3_months",
            "last_7_days",
            "last_90_days",
            "last_month",
            "last_week",
            "last_year",
            "this_month",
            "this_week",
            "this_year",
            "today",
            "yesterday",
        ]
    ]


class CustomTimeframeParam(TypedDict, total=False):
    start: Required[str | datetime]
    end: Required[str | datetime]


class QueryCampaignValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "average_order_value",
                "bounce_rate",
                "bounced",
                "bounced_or_failed",
                "bounced_or_failed_rate",
                "click_rate",
                "click_to_open_rate",
                "clicks",
                "clicks_unique",
                "conversion_rate",
                "conversion_uniques",
                "conversion_value",
                "conversions",
                "delivered",
                "delivery_rate",
                "failed",
                "failed_rate",
                "message_segment_count_sum",
                "open_rate",
                "opens",
                "opens_unique",
                "recipients",
                "revenue_per_recipient",
                "spam_complaint_rate",
                "spam_complaints",
                "text_message_credit_usage_amount",
                "text_message_roi",
                "text_message_spend",
                "unsubscribe_rate",
                "unsubscribe_uniques",
                "unsubscribes",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    conversion_metric_id: Required[str]
    group_by: (
        Sequence[
            Literal[
                "campaign_id",
                "campaign_message_id",
                "campaign_message_name",
                "group",
                "group_name",
                "send_channel",
                "tag_id",
                "tag_name",
                "text_message_format",
                "variation",
                "variation_name",
            ]
        ]
        | None
    )
    filter: str | None


class QueryFlowSeriesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "average_order_value",
                "bounce_rate",
                "bounced",
                "bounced_or_failed",
                "bounced_or_failed_rate",
                "click_rate",
                "click_to_open_rate",
                "clicks",
                "clicks_unique",
                "conversion_rate",
                "conversion_uniques",
                "conversion_value",
                "conversions",
                "delivered",
                "delivery_rate",
                "failed",
                "failed_rate",
                "message_segment_count_sum",
                "open_rate",
                "opens",
                "opens_unique",
                "recipients",
                "revenue_per_recipient",
                "spam_complaint_rate",
                "spam_complaints",
                "text_message_credit_usage_amount",
                "text_message_roi",
                "text_message_spend",
                "unsubscribe_rate",
                "unsubscribe_uniques",
                "unsubscribes",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    interval: Required[Literal["daily", "hourly", "monthly", "weekly"]]
    conversion_metric_id: Required[str]
    group_by: (
        Sequence[
            Literal[
                "flow_id",
                "flow_message_id",
                "flow_message_name",
                "flow_name",
                "send_channel",
                "tag_id",
                "tag_name",
                "text_message_format",
                "variation",
                "variation_name",
            ]
        ]
        | None
    )
    filter: str | None


class QueryFlowValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "average_order_value",
                "bounce_rate",
                "bounced",
                "bounced_or_failed",
                "bounced_or_failed_rate",
                "click_rate",
                "click_to_open_rate",
                "clicks",
                "clicks_unique",
                "conversion_rate",
                "conversion_uniques",
                "conversion_value",
                "conversions",
                "delivered",
                "delivery_rate",
                "failed",
                "failed_rate",
                "message_segment_count_sum",
                "open_rate",
                "opens",
                "opens_unique",
                "recipients",
                "revenue_per_recipient",
                "spam_complaint_rate",
                "spam_complaints",
                "text_message_credit_usage_amount",
                "text_message_roi",
                "text_message_spend",
                "unsubscribe_rate",
                "unsubscribe_uniques",
                "unsubscribes",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    conversion_metric_id: Required[str]
    group_by: (
        Sequence[
            Literal[
                "flow_id",
                "flow_message_id",
                "flow_message_name",
                "flow_name",
                "send_channel",
                "tag_id",
                "tag_name",
                "text_message_format",
                "variation",
                "variation_name",
            ]
        ]
        | None
    )
    filter: str | None


class QueryFormSeriesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "closed_form",
                "closed_form_uniques",
                "qualified_form",
                "qualified_form_uniques",
                "submit_rate",
                "submits",
                "submitted_form_step",
                "submitted_form_step_uniques",
                "viewed_form",
                "viewed_form_step",
                "viewed_form_step_uniques",
                "viewed_form_uniques",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    interval: Required[Literal["daily", "hourly", "monthly", "weekly"]]
    group_by: Sequence[Literal["form_id", "form_version_id"]] | None
    filter: str | None


class QueryFormValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "closed_form",
                "closed_form_uniques",
                "qualified_form",
                "qualified_form_uniques",
                "submit_rate",
                "submits",
                "submitted_form_step",
                "submitted_form_step_uniques",
                "viewed_form",
                "viewed_form_step",
                "viewed_form_step_uniques",
                "viewed_form_uniques",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    group_by: Sequence[Literal["form_id", "form_version_id"]] | None
    filter: str | None


class QuerySegmentSeriesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "members_added",
                "members_removed",
                "net_members_changed",
                "total_members",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    interval: Required[Literal["daily", "hourly", "monthly", "weekly"]]
    filter: str | None


class QuerySegmentValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "members_added",
                "members_removed",
                "net_members_changed",
                "total_members",
            ]
        ]
    ]
    timeframe: Required[TimeframeParam | CustomTimeframeParam]
    filter: str | None
