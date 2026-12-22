# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateManagedDnsRecordChangeJobAttributes(TypedDict, total=False):
    action: Required[Literal["delete", "upsert"]]
    host: Required[str]
    record_type: Required[Literal["a", "aaaa", "cname", "mx", "txt"]]
    ttl: int | None
    values: list[str] | tuple[str, ...] | None


CreateManagedDnsRecordChangeJobRelationships = TypedDict(
    "CreateManagedDnsRecordChangeJobRelationships",
    {"sending-domain": "Required[str]"},
    total=False,
)


CreateManagedDnsRecordListJobRelationships = TypedDict(
    "CreateManagedDnsRecordListJobRelationships",
    {"sending-domain": "Required[str]"},
    total=False,
)


class CreateSendingDomainAttributes(TypedDict, total=False):
    domain: Required[str]
    configuration: Literal["dynamic", "static"] | None
    purpose: Literal["marketing", "service", "transactional"] | None


class CreateSendingDomainActivationJobAttributes(TypedDict, total=False):
    warming_enabled: bool | None


CreateSendingDomainActivationJobRelationships = TypedDict(
    "CreateSendingDomainActivationJobRelationships",
    {"sending-domain": "Required[str]"},
    total=False,
)


CreateSendingDomainVerificationJobRelationships = TypedDict(
    "CreateSendingDomainVerificationJobRelationships",
    {"sending-domain": "Required[str]"},
    total=False,
)
