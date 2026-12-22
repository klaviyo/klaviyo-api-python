# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CreateTranslationAttributes(TypedDict, total=False):
    source_locale: Required[str]
    target_locales: Required[list[str] | tuple[str, ...]]
    fallback_locale: Required[str]
    channel: Required[
        Literal["email", "mobile_push", "smartling", "sms", "web", "whatsapp"]
    ]


CreateTranslationRelationships = TypedDict(
    "CreateTranslationRelationships",
    {
        "campaign-variation": "str",
        "flow-message": "str",
        "template": "str",
        "template-universal-content": "str",
        "consent-page": "str",
    },
    total=False,
)


class UpdateTranslationAttributes(TypedDict, total=False):
    source_locale: str | None
    target_locales: list[str] | tuple[str, ...] | None
    fallback_locale: str | None
    values: Sequence[Mapping[str, Any]] | None
