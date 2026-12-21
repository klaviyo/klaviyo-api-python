# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class DataPrivacyProfileQueryAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None


class DataPrivacyProfileQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[DataPrivacyProfileQueryAttributesParam]


class DataPrivacyCreateDeletionJobQueryProfileParam(TypedDict, total=False):
    data: Required[DataPrivacyProfileQueryResourceObjectParam]


class RequestProfileDeletionAttributes(TypedDict, total=False):
    profile: Required[DataPrivacyCreateDeletionJobQueryProfileParam]
