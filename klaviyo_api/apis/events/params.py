# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class ProfileLocationParam(TypedDict, total=False):
    address1: str | None
    address2: str | None
    city: str | None
    country: str | None
    latitude: str | float | None
    longitude: str | float | None
    region: str | None
    zip: str | None
    timezone: str | None
    ip: str | None


class OnsiteProfileCreateQueryAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None
    anonymous_id: str | None
    _kx: str | None
    first_name: str | None
    last_name: str | None
    organization: str | None
    locale: str | None
    title: str | None
    image: str | None
    location: ProfileLocationParam | None
    properties: Mapping[str, Any] | None


class ProfileMetaPatchPropertiesParam(TypedDict, total=False):
    append: Mapping[str, Any] | None
    unappend: Mapping[str, Any] | None
    unset: str | list[str] | tuple[str, ...] | None


class PatchIdentifiersParam(TypedDict, total=False):
    append: Mapping[str, Any]
    unappend: Mapping[str, Any]


class OnsiteProfileMetaParam(TypedDict, total=False):
    patch_properties: ProfileMetaPatchPropertiesParam | None
    patch_identifiers: PatchIdentifiersParam | None


class OnsiteProfileCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[OnsiteProfileCreateQueryAttributesParam]
    meta: OnsiteProfileMetaParam | None


class EventsBulkCreateQueryProfileParam(TypedDict, total=False):
    data: Required[OnsiteProfileCreateQueryResourceObjectParam]


class MetricCreateQueryAttributesParam(TypedDict, total=False):
    name: Required[str]
    service: str | None


class MetricCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["metric"]
    attributes: Required[MetricCreateQueryAttributesParam]


class BaseEventCreateQueryBulkEntryMetricParam(TypedDict, total=False):
    data: Required[MetricCreateQueryResourceObjectParam]


class BaseEventCreateQueryBulkEntryAttributesParam(TypedDict, total=False):
    properties: Required[Mapping[str, Any]]
    time: str | datetime | None
    value: float | None
    value_currency: str | None
    backfill: bool | None
    metric: Required[BaseEventCreateQueryBulkEntryMetricParam]
    unique_id: str | None


class BaseEventCreateQueryBulkEntryResourceObjectParam(TypedDict, total=False):
    type: Literal["event"]
    attributes: Required[BaseEventCreateQueryBulkEntryAttributesParam]


class EventsBulkCreateQueryEventsParam(TypedDict, total=False):
    data: Required[Sequence[BaseEventCreateQueryBulkEntryResourceObjectParam]]


class EventsBulkCreateQueryAttributesParam(TypedDict, total=False):
    backfill: bool | None
    profile: Required[EventsBulkCreateQueryProfileParam]
    events: Required[EventsBulkCreateQueryEventsParam]


class EventsBulkCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["event-bulk-create"]
    attributes: Required[EventsBulkCreateQueryAttributesParam]


class EventsBulkCreateJobEventsBulkCreateParam(TypedDict, total=False):
    data: Required[Sequence[EventsBulkCreateQueryResourceObjectParam]]


BulkCreateEventsAttributes = TypedDict(
    "BulkCreateEventsAttributes",
    {"events-bulk-create": "Required[EventsBulkCreateJobEventsBulkCreateParam]"},
    total=False,
)


class EventCreateQueryV2ResourceMetricParam(TypedDict, total=False):
    data: Required[MetricCreateQueryResourceObjectParam]


class EventProfileCreateQueryAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None
    anonymous_id: str | None
    _kx: str | None
    first_name: str | None
    last_name: str | None
    organization: str | None
    locale: str | None
    title: str | None
    image: str | None
    location: ProfileLocationParam | None
    properties: Mapping[str, Any] | None


class EventProfileCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[EventProfileCreateQueryAttributesParam]
    meta: OnsiteProfileMetaParam | None


class EventCreateQueryV2ResourceProfileParam(TypedDict, total=False):
    data: Required[EventProfileCreateQueryResourceObjectParam]


class CreateEventAttributes(TypedDict, total=False):
    properties: Required[Mapping[str, Any]]
    time: str | datetime | None
    value: float | None
    value_currency: str | None
    unique_id: str | None
    backfill: bool | None
    metric: Required[EventCreateQueryV2ResourceMetricParam]
    profile: Required[EventCreateQueryV2ResourceProfileParam]
