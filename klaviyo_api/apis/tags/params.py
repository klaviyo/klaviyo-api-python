# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateTagAttributes(TypedDict, total=False):
    name: Required[str]


CreateTagRelationships = TypedDict(
    "CreateTagRelationships", {"tag-group": "str"}, total=False
)


class CreateTagGroupAttributes(TypedDict, total=False):
    name: Required[str]
    exclusive: bool | None


class UpdateTagAttributes(TypedDict, total=False):
    name: Required[str]


class UpdateTagGroupAttributes(TypedDict, total=False):
    name: Required[str]
    return_fields: list[str] | tuple[str, ...] | None
