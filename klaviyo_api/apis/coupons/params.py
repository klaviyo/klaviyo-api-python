# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CouponCodeCreateQueryAttributesParam(TypedDict, total=False):
    unique_code: Required[str]
    expires_at: str | datetime | None


class CouponResourceIdentifierParam(TypedDict, total=False):
    type: Literal["coupon"]
    id: Required[str]


class CouponCodeCreateQueryRelationshipsCouponParam(TypedDict, total=False):
    data: Required[CouponResourceIdentifierParam]


class CouponCodeCreateQueryRelationshipsParam(TypedDict, total=False):
    coupon: Required[CouponCodeCreateQueryRelationshipsCouponParam]


class CouponCodeCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["coupon-code"]
    attributes: Required[CouponCodeCreateQueryAttributesParam]
    relationships: Required[CouponCodeCreateQueryRelationshipsParam]


class CouponCodeCreateJobCreateQueryCouponCodesParam(TypedDict, total=False):
    """Array of coupon codes to create."""

    data: Required[Sequence[CouponCodeCreateQueryResourceObjectParam]]


BulkCreateCouponCodesAttributes = TypedDict(
    "BulkCreateCouponCodesAttributes",
    {"coupon-codes": "Required[CouponCodeCreateJobCreateQueryCouponCodesParam]"},
    total=False,
)


class CouponAssignerConfigurationParam(TypedDict, total=False):
    used: Required[Literal["ALWAYS_ASSIGN", "ASSIGN_IF_EXPIRED", "NEVER_ASSIGN"]]
    unused_expired: Required[Literal["ALWAYS_ASSIGN", "NEVER_ASSIGN"]]


class CreateCouponAttributes(TypedDict, total=False):
    external_id: Required[str]
    description: str | None
    monitor_configuration: Mapping[str, Any] | None
    assigner_configuration: CouponAssignerConfigurationParam | None


class CreateCouponCodeAttributes(TypedDict, total=False):
    unique_code: Required[str]
    expires_at: str | datetime | None


class CreateCouponCodeRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    coupon: Required[str]


class UpdateCouponAttributes(TypedDict, total=False):
    description: str | None
    monitor_configuration: Mapping[str, Any] | None
    assigner_configuration: CouponAssignerConfigurationParam | None


class UpdateCouponCodeAttributes(TypedDict, total=False):
    status: (
        Literal[
            "ASSIGNED_TO_PROFILE",
            "DELETING",
            "PROCESSING",
            "UNASSIGNED",
            "USED",
            "VERSION_NOT_ACTIVE",
        ]
        | None
    )
    expires_at: str | datetime | None
