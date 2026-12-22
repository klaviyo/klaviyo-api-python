# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class ApiLogReportTimeframeRequestParam(TypedDict, total=False):
    key: (
        Literal[
            "last_24_hours",
            "last_7_days",
            "last_14_days",
            "last_30_days",
            "last_90_days",
            "last_365_days",
        ]
        | None
    )
    start: str | datetime | None
    end: str | datetime | None


class QueryApiLogSeriesAttributes(TypedDict, total=False):
    statistics: Required[Sequence[Literal["count"]]]
    timeframe: Required[ApiLogReportTimeframeRequestParam]
    interval: Required[Literal["hourly", "daily"]]
    groupings: Sequence[
        Literal[
            "status_code",
            "status_code_family",
            "method",
            "route",
            "revisions.request",
            "revisions.release",
            "application_id",
            "api_key_id",
            "auth_type",
        ]
    ]


class QueryApiLogValuesAttributes(TypedDict, total=False):
    statistics: Required[Sequence[Literal["count", "last_usage"]]]
    timeframe: Required[ApiLogReportTimeframeRequestParam]
    groupings: Sequence[
        Literal[
            "status_code",
            "status_code_family",
            "method",
            "route",
            "revisions.request",
            "revisions.release",
            "application_id",
            "api_key_id",
            "auth_type",
        ]
    ]
