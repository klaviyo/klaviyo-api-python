# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class UpdateApiKeyAttributes(TypedDict, total=False):
    name: str | None
    status: Literal["active", "disabled", "permanently_disabled"] | None
