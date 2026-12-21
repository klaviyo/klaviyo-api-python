# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CreateLocationAttributes(TypedDict, total=False):
    name: Required[str]
    address1: str | None
    address2: str | None
    city: str | None
    region: str | None
    zip: str | None
    country: str | None
    latitude: float | None
    longitude: float | None
    type_label: str | None
    description: str | None
    url: str | None
    phone_number: str | None
    email: str | None
    manager_name: str | None
    manager_email: str | None
    features: list[str] | tuple[str, ...] | None
    profile_property_value: str | None


class LocationCreateRequestRequestParam(TypedDict, total=False):
    name: Required[str]
    address1: str | None
    address2: str | None
    city: str | None
    region: str | None
    zip: str | None
    country: str | None
    latitude: float | None
    longitude: float | None
    type_label: str | None
    description: str | None
    url: str | None
    phone_number: str | None
    email: str | None
    manager_name: str | None
    manager_email: str | None
    features: list[str] | tuple[str, ...] | None
    profile_property_value: str | None


class LocationCreateRequestRequestDataParam(TypedDict, total=False):
    type: Literal["location"]
    attributes: Required[LocationCreateRequestRequestParam]


class LocationBulkCreateJobCreateRequestRequestLocationsParam(TypedDict, total=False):
    """Locations to create, using the same `location` resource as Create Location. Send 1 to 500. Each must include `type_label`, `address1`, `city`, `zip`, and `country`; `latitude`, `longitude`, `features`, and `profile_property_value` are not supported yet."""

    data: Required[Sequence[LocationCreateRequestRequestDataParam]]


class CreateLocationBulkCreateJobAttributes(TypedDict, total=False):
    locations: Required[LocationBulkCreateJobCreateRequestRequestLocationsParam]
    marketing_channels: Required[Sequence[Literal["email", "sms", "push", "whatsapp"]]]
    proximity_radius: Required[float]
    proximity_unit: Required[Literal["miles", "kilometers"]]


class CreateLocationLiveEventAttributes(TypedDict, total=False):
    name: Required[str]
    starts_at: Required[str | datetime]
    ends_at: str | datetime | None
    event_type: str | None
    address1: str | None
    address2: str | None
    city: str | None
    region: str | None
    zip: str | None
    country: str | None
    latitude: float | None
    longitude: float | None
    description: str | None
    url: str | None
    profile_property_value: str | None


CreateLocationLiveEventRelationships = TypedDict(
    "CreateLocationLiveEventRelationships",
    {"host-locations": "list[str] | tuple[str, ...]"},
    total=False,
)


class QueryProximitySegmentDefinitionAttributes(TypedDict, total=False):
    radius: float
    unit: Literal["miles", "kilometers"]


class QueryProximitySegmentDefinitionRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    location: Required[str]


class UpdateLocationAttributes(TypedDict, total=False):
    name: str | None
    address1: str | None
    address2: str | None
    city: str | None
    region: str | None
    zip: str | None
    country: str | None
    latitude: float | None
    longitude: float | None
    type_label: str | None
    description: str | None
    url: str | None
    phone_number: str | None
    email: str | None
    manager_name: str | None
    manager_email: str | None
    features: list[str] | tuple[str, ...] | None
    profile_property_value: str | None


class UpdateLocationHubSettingAttributes(TypedDict, total=False):
    profile_property_key_name: str | None


class UpdateLocationLiveEventAttributes(TypedDict, total=False):
    name: str | None
    starts_at: str | datetime | None
    ends_at: str | datetime | None
    event_type: str | None
    address1: str | None
    address2: str | None
    city: str | None
    region: str | None
    zip: str | None
    country: str | None
    latitude: float | None
    longitude: float | None
    description: str | None
    url: str | None
    profile_property_value: str | None


UpdateLocationLiveEventRelationships = TypedDict(
    "UpdateLocationLiveEventRelationships",
    {"host-locations": "list[str] | tuple[str, ...]"},
    total=False,
)
