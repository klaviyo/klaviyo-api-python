# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateProfileBulkExportJobAttributes(TypedDict, total=False):
    properties: list[str] | tuple[str, ...] | None


class CreateProfileBulkExportJobRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    list: str
    segment: str
