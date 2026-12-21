# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class AskAnalyticsQuestionAttributes(TypedDict, total=False):
    question: Required[str]
    max_rows: int


class LocationReportTimeframeRequestParam(TypedDict, total=False):
    key: (
        Literal[
            "all_time",
            "today",
            "yesterday",
            "this_week",
            "last_7_days",
            "last_week",
            "this_month",
            "last_30_days",
            "last_month",
            "last_90_days",
            "last_3_months",
            "last_365_days",
            "last_12_months",
            "this_year",
            "last_year",
        ]
        | None
    )
    start: str | datetime | None
    end: str | datetime | None


class LocationSeriesFilterRequestParam(TypedDict, total=False):
    location_id: str | None


class QueryLocationSeriesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal["revenue", "gross_revenue", "refunds", "purchasers", "order_count"]
        ]
    ]
    timeframe: Required[LocationReportTimeframeRequestParam]
    interval: Required[Literal["day"]]
    filter: LocationSeriesFilterRequestParam | None


class LocationValuesFilterRequestParam(TypedDict, total=False):
    live_event_id: str | None
    location_id: str | None


class QueryLocationValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "email_reach",
                "sms_reach",
                "push_reach",
                "whatsapp_messages_delivered",
                "gross_revenue",
                "purchasers",
                "order_count",
            ]
        ]
    ]
    timeframe: Required[LocationReportTimeframeRequestParam]
    filter: LocationValuesFilterRequestParam | None


class SocialReportTimeframeRequestParam(TypedDict, total=False):
    key: Literal["last_7_days", "last_30_days", "last_90_days", "month_to_date"] | None
    start: str | datetime | None
    end: str | datetime | None


class SocialSeriesFilterRequestParam(TypedDict, total=False):
    channel: Literal["email", "sms", "whatsapp"] | None
    automation_id: str | None


class QuerySocialSeriesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "social_subscribers",
                "funnel_started",
                "funnel_submitted_identifier",
                "funnel_ended",
            ]
        ]
    ]
    timeframe: Required[SocialReportTimeframeRequestParam]
    interval: Required[Literal["day", "week"]]
    filter: SocialSeriesFilterRequestParam | None


class SocialValuesFilterRequestParam(TypedDict, total=False):
    content_type: Literal["owned", "user_generated"] | None


class QuerySocialValuesAttributes(TypedDict, total=False):
    statistics: Required[
        Sequence[
            Literal[
                "engagement_revenue",
                "auto_reply_revenue",
                "social_revenue",
                "views",
                "engagement_rate",
                "engagements_total",
                "followers",
                "follower_growth",
                "shares",
                "saves",
                "posts",
                "likes",
                "comments",
                "engagement_per_post",
                "tags_used",
                "funnel_started",
                "funnel_responded",
                "funnel_submitted_identifier",
                "funnel_ended",
                "completion_rate",
                "subscribers",
                "revenue",
            ]
        ]
    ]
    timeframe: Required[SocialReportTimeframeRequestParam]
    dimension: Literal["content", "creator", "auto_reply"] | None
    filter: SocialValuesFilterRequestParam | None
    sort: str | None
    page_cursor: str | None
    page_size: int
