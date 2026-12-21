# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateEventBulkExportJobAttributes(TypedDict, total=False):
    start_date: Required[str | datetime]
    end_date: Required[str | datetime]
    properties: list[str] | tuple[str, ...] | None


class CreateEventBulkExportJobRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    metric: Required[str]
