# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class UploadImageFromUrlAttributes(TypedDict, total=False):
    name: str | None
    import_from_url: str | None
    hidden: bool | None


class UploadImageFromUrlRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    upload: str
