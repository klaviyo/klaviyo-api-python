# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateWebhookAttributes(TypedDict, total=False):
    name: Required[str]
    description: str | None
    endpoint_url: Required[str]
    secret_key: Required[str]


CreateWebhookRelationships = TypedDict(
    "CreateWebhookRelationships",
    {"webhook-topics": "Required[list[str] | tuple[str, ...]]"},
    total=False,
)


class UpdateWebhookAttributes(TypedDict, total=False):
    name: str | None
    description: str | None
    endpoint_url: str | None
    secret_key: str | None
    enabled: bool | None


UpdateWebhookRelationships = TypedDict(
    "UpdateWebhookRelationships",
    {"webhook-topics": "list[str] | tuple[str, ...]"},
    total=False,
)
