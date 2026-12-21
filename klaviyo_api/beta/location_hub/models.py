from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class LiveEventCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(
            description="Name of the event as it should appear to your team and in profile properties. Leading and trailing whitespace is stripped; the result must be non-empty. Maximum 255 characters.",
            examples=["Summer Pop-Up"],
        ),
    ]
    starts_at: Annotated[
        AwareDatetime,
        Field(
            description="Date and time the event starts.",
            examples=["2026-07-01T18:00:00Z"],
        ),
    ]
    ends_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the event ends. Must not be earlier than `starts_at`.",
            examples=["2026-07-01T22:00:00Z"],
        ),
    ] = None
    event_type: Annotated[
        str | None,
        Field(
            description="Your own category for this event, used to group events in reporting. Maximum 50 characters.",
            examples=["pop-up"],
        ),
    ] = None
    address1: Annotated[
        str | None,
        Field(
            description="First line of the street address.", examples=["125 Summer St"]
        ),
    ] = None
    address2: Annotated[
        str | None,
        Field(
            description="Second line of the street address, such as a suite or floor."
        ),
    ] = None
    city: Annotated[
        str | None, Field(description="City or town.", examples=["Boston"])
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="State, province, or other top-level administrative area.",
            examples=["MA"],
        ),
    ] = None
    zip: Annotated[
        str | None, Field(description="Postal code.", examples=["02110"])
    ] = None
    country: Annotated[
        str | None,
        Field(description="Country name or ISO country code.", examples=["US"]),
    ] = None
    latitude: Annotated[
        float | None,
        Field(
            description="Latitude of the event. Supply with longitude to place an event that has no resolvable street address."
        ),
    ] = None
    longitude: Annotated[
        float | None,
        Field(
            description="Longitude of the event. Supply with latitude to place an event that has no resolvable street address."
        ),
    ] = None
    description: Annotated[
        str | None, Field(description="Free-text description of the event.")
    ] = None
    url: Annotated[
        str | None,
        Field(description="Web page for this event. Maximum 500 characters."),
    ] = None
    profile_property_value: Annotated[
        str | None,
        Field(
            description="Value written to the location profile property on profiles associated with this event. Defaults to the event name when omitted. Maximum 500 characters."
        ),
    ] = None


class LiveEventResponseGeocodeStatus(OpenStrEnum):
    """
    Whether the supplied address has been resolved to coordinates. Events still `pending` or `queued` have no latitude or longitude yet.
    """

    pending = "pending"
    queued = "queued"
    successful = "successful"
    failed = "failed"


class LiveEventResponse(KlaviyoModel):
    name: Annotated[
        str, Field(description="Name of the event.", examples=["Summer Pop-Up"])
    ]
    event_type: Annotated[
        str | None,
        Field(description="Your own category for this event.", examples=["pop-up"]),
    ] = None
    description: Annotated[
        str | None, Field(description="Free-text description of the event.")
    ] = None
    url: Annotated[str | None, Field(description="Web page for this event.")] = None
    starts_at: Annotated[
        AwareDatetime,
        Field(
            description="Date and time the event starts.",
            examples=["2026-07-01T18:00:00Z"],
        ),
    ]
    ends_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the event ends.",
            examples=["2026-07-01T22:00:00Z"],
        ),
    ] = None
    timezone: Annotated[
        str | None,
        Field(
            description="IANA time zone `starts_at` and `ends_at` are interpreted in for display, resolved from the event's address.",
            examples=["America/New_York"],
        ),
    ] = None
    address1: Annotated[
        str | None,
        Field(
            description="First line of the street address.", examples=["125 Summer St"]
        ),
    ] = None
    address2: Annotated[
        str | None,
        Field(
            description="Second line of the street address, such as a suite or floor."
        ),
    ] = None
    city: Annotated[
        str | None, Field(description="City or town.", examples=["Boston"])
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="State, province, or other top-level administrative area.",
            examples=["MA"],
        ),
    ] = None
    zip: Annotated[
        str | None, Field(description="Postal code.", examples=["02110"])
    ] = None
    country: Annotated[
        str | None,
        Field(description="Country name or ISO country code.", examples=["US"]),
    ] = None
    latitude: Annotated[
        float | None,
        Field(
            description="Latitude of the event, resolved by geocoding when not supplied directly."
        ),
    ] = None
    longitude: Annotated[
        float | None,
        Field(
            description="Longitude of the event, resolved by geocoding when not supplied directly."
        ),
    ] = None
    geocode_status: Annotated[
        LiveEventResponseGeocodeStatus | None,
        Field(
            description="Whether the supplied address has been resolved to coordinates. Events still `pending` or `queued` have no latitude or longitude yet.",
            examples=["queued"],
            title="LiveEventResponseGeocodeStatus",
        ),
    ] = None
    profile_property_value: Annotated[
        str | None,
        Field(
            description="Value written to the location profile property on profiles associated with this event."
        ),
    ] = None
    profile_count: Annotated[
        int | None,
        Field(
            description="Number of profiles currently associated with this event. Recomputed periodically, so it lags recent segment membership changes."
        ),
    ] = None
    segment_count: Annotated[
        int | None,
        Field(
            description="Number of segments linked to this event. Available via `?include=segments`."
        ),
    ] = None


class LiveEventUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(
            description="Name of the event. Leading and trailing whitespace is stripped; the result must be non-empty. Maximum 255 characters.",
            examples=["Summer Pop-Up"],
        ),
    ] = None
    starts_at: Annotated[
        AwareDatetime | None,
        Field(
            description="New start date and time.", examples=["2026-07-01T18:00:00Z"]
        ),
    ] = None
    ends_at: Annotated[
        AwareDatetime | None,
        Field(
            description="New end date and time. Must not be earlier than `starts_at` when both are sent in the same request.",
            examples=["2026-07-01T23:00:00Z"],
        ),
    ] = None
    event_type: Annotated[
        str | None,
        Field(
            description="Your own category for this event. Maximum 50 characters.",
            examples=["pop-up"],
        ),
    ] = None
    address1: Annotated[
        str | None,
        Field(
            description="First line of the street address.", examples=["125 Summer St"]
        ),
    ] = None
    address2: Annotated[
        str | None,
        Field(
            description="Second line of the street address, such as a suite or floor."
        ),
    ] = None
    city: Annotated[
        str | None, Field(description="City or town.", examples=["Boston"])
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="State, province, or other top-level administrative area.",
            examples=["MA"],
        ),
    ] = None
    zip: Annotated[
        str | None, Field(description="Postal code.", examples=["02110"])
    ] = None
    country: Annotated[
        str | None,
        Field(description="Country name or ISO country code.", examples=["US"]),
    ] = None
    latitude: Annotated[float | None, Field(description="Latitude of the event.")] = (
        None
    )
    longitude: Annotated[float | None, Field(description="Longitude of the event.")] = (
        None
    )
    description: Annotated[
        str | None, Field(description="Free-text description of the event.")
    ] = None
    url: Annotated[
        str | None,
        Field(description="Web page for this event. Maximum 500 characters."),
    ] = None
    profile_property_value: Annotated[
        str | None,
        Field(
            description="Value written to the location profile property on profiles associated with this event. Maximum 500 characters."
        ),
    ] = None


class LocationBulkCreateJobCreateRequestRequestProximityUnit(StrEnum):
    """
    Unit of `proximity_radius`.
    """

    miles = "miles"
    kilometers = "kilometers"


class LocationBulkCreateJobResponseStatus(OpenStrEnum):
    """
    Whether the job is queued, processing, complete, or failed.
    """

    queued = "queued"
    processing = "processing"
    complete = "complete"
    failed = "failed"


class LocationBulkCreateJobResponse(KlaviyoModel):
    status: Annotated[
        LocationBulkCreateJobResponseStatus,
        Field(
            description="Whether the job is queued, processing, complete, or failed.",
            examples=["processing"],
            title="LocationBulkCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="Date and time the job was created.",
            examples=["2026-10-15T12:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int | None,
        Field(
            description="Locations in the request. Null until processing starts.",
            examples=[100],
        ),
    ] = None
    completed_count: Annotated[
        int | None,
        Field(
            description="Locations whose processing has finished, successfully or not.",
            examples=[90],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(description="Locations that could not be created.", examples=[2]),
    ] = 0
    started_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time processing started.",
            examples=["2026-10-15T12:00:05+00:00"],
        ),
    ] = None
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time processing finished.",
            examples=["2026-10-15T12:03:00+00:00"],
        ),
    ] = None


class ImportErrorResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["import-error"], Field(title="ImportErrorResourceName")]
    id: str


class LocationCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(
            description="Name of the location as it should appear to your team and in profile properties. Leading and trailing whitespace is stripped; the result must be non-empty. Maximum 255 characters.",
            examples=["Klaviyo Boston"],
        ),
    ]
    address1: Annotated[
        str | None,
        Field(
            description="First line of the street address.", examples=["125 Summer St"]
        ),
    ] = None
    address2: Annotated[
        str | None,
        Field(
            description="Second line of the street address, such as a suite or floor.",
            examples=["Floor 6"],
        ),
    ] = None
    city: Annotated[
        str | None, Field(description="City or town.", examples=["Boston"])
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="State, province, or other top-level administrative area.",
            examples=["MA"],
        ),
    ] = None
    zip: Annotated[
        str | None, Field(description="Postal code.", examples=["02110"])
    ] = None
    country: Annotated[
        str | None,
        Field(description="Country name or ISO country code.", examples=["US"]),
    ] = None
    latitude: Annotated[
        float | None,
        Field(
            description="Latitude of the location. Supply with longitude to place a location that has no resolvable street address.",
            examples=[42.3505],
        ),
    ] = None
    longitude: Annotated[
        float | None,
        Field(
            description="Longitude of the location. Supply with latitude to place a location that has no resolvable street address.",
            examples=[-71.055],
        ),
    ] = None
    type_label: Annotated[
        str | None,
        Field(
            description="Your own category for this location, used to group locations in reporting. Maximum 50 characters.",
            examples=["Flagship store"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="Free-text description of the location.",
            examples=["Corner store with in-store pickup."],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="Web page for this location. Maximum 500 characters.",
            examples=["https://example.com/stores/boston"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Public phone number for this location. Maximum 20 characters.",
            examples=["+16175551234"],
        ),
    ] = None
    email: Annotated[
        str | None,
        Field(
            description="Public contact email address for this location. Maximum 255 characters.",
            examples=["boston@example.com"],
        ),
    ] = None
    manager_name: Annotated[
        str | None,
        Field(
            description="Name of the person responsible for this location. Maximum 255 characters.",
            examples=["Alex Chen"],
        ),
    ] = None
    manager_email: Annotated[
        str | None,
        Field(
            description="Email address of the person responsible for this location. Maximum 255 characters.",
            examples=["alex.chen@example.com"],
        ),
    ] = None
    features: Annotated[
        list[str] | None,
        Field(
            description="Amenities or capabilities offered at this location.",
            examples=[["curbside-pickup", "returns"]],
        ),
    ] = None
    profile_property_value: Annotated[
        str | None,
        Field(
            description="Value written to the location profile property on profiles associated with this location. Defaults to the location name when omitted. Maximum 500 characters.",
            examples=["Klaviyo Boston"],
        ),
    ] = None


class LocationHubSettingResponse(KlaviyoModel):
    profile_property_key_name: Annotated[
        str,
        Field(
            description="Profile property key Location Hub writes when linking a profile to a location.",
            examples=["nearest_location"],
        ),
    ]


class LocationHubSettingUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profile_property_key_name: Annotated[
        str | None,
        Field(
            description="Profile property key Location Hub writes when linking a profile to a location.",
            examples=["nearest_location"],
        ),
    ] = None


class LocationHubSettingUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["location-hub-setting"], Field(title="LocationHubSettingResourceName")
    ] = "location-hub-setting"
    id: Annotated[
        str | None,
        Field(
            description="The account identifier for these settings.",
            examples=["abCdEf"],
        ),
    ] = None
    attributes: LocationHubSettingUpdateRequestRequest


class LocationHubSettingUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: LocationHubSettingUpdateRequestRequestData


class LocationImportErrorResponse(KlaviyoModel):
    code: Annotated[
        str,
        Field(
            description="Stable category for the error.",
            examples=["location_import_error"],
        ),
    ]
    title: Annotated[
        str,
        Field(description="Short error summary.", examples=["Location import error"]),
    ]
    detail: Annotated[
        str,
        Field(
            description="Why this location could not be created.",
            examples=["country is required"],
        ),
    ]
    source: Annotated[
        dict[str, Any],
        Field(
            description="Pointer to the location in the original request.",
            examples=[{"pointer": "/data/attributes/locations/data/0"}],
            title="LocationImportErrorResponseSource",
        ),
    ]
    original_payload: Annotated[
        dict[str, Any],
        Field(
            description="The original embedded location resource.",
            examples=[
                {
                    "type": "location",
                    "attributes": {
                        "name": "Boston Flagship",
                        "address1": "",
                        "city": "Boston",
                        "zip": "02110",
                        "country": "US",
                    },
                }
            ],
            title="LocationImportErrorResponseOriginalPayload",
        ),
    ]


class LocationResourceName(RootModel[Literal["location"]]):
    root: Annotated[Literal["location"], Field(title="LocationResourceName")]


class LocationResponseGeocodeStatus(OpenStrEnum):
    """
    Whether the supplied address has been resolved to coordinates. Locations still `pending` or `queued` have no latitude or longitude yet, and locations that `failed` geocoding cannot be used for proximity segmentation.
    """

    pending = "pending"
    queued = "queued"
    successful = "successful"
    failed = "failed"


class LocationResponse(KlaviyoModel):
    name: Annotated[
        str, Field(description="Name of the location.", examples=["Klaviyo Boston"])
    ]
    address1: Annotated[
        str | None,
        Field(
            description="First line of the street address.", examples=["125 Summer St"]
        ),
    ] = None
    address2: Annotated[
        str | None,
        Field(
            description="Second line of the street address, such as a suite or floor.",
            examples=["Floor 6"],
        ),
    ] = None
    city: Annotated[
        str | None, Field(description="City or town.", examples=["Boston"])
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="State, province, or other top-level administrative area.",
            examples=["MA"],
        ),
    ] = None
    zip: Annotated[
        str | None, Field(description="Postal code.", examples=["02110"])
    ] = None
    country: Annotated[
        str | None,
        Field(description="Country name or ISO country code.", examples=["US"]),
    ] = None
    latitude: Annotated[
        float | None,
        Field(
            description="Latitude of the location, resolved by geocoding when not supplied directly.",
            examples=[42.3505],
        ),
    ] = None
    longitude: Annotated[
        float | None,
        Field(
            description="Longitude of the location, resolved by geocoding when not supplied directly.",
            examples=[-71.055],
        ),
    ] = None
    geocode_status: Annotated[
        LocationResponseGeocodeStatus | None,
        Field(
            description="Whether the supplied address has been resolved to coordinates. Locations still `pending` or `queued` have no latitude or longitude yet, and locations that `failed` geocoding cannot be used for proximity segmentation.",
            examples=["successful"],
            title="LocationResponseGeocodeStatus",
        ),
    ] = None
    type_label: Annotated[
        str | None,
        Field(
            description="Your own category for this location.",
            examples=["Flagship store"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="Free-text description of the location.",
            examples=["Corner store with in-store pickup."],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="Web page for this location.",
            examples=["https://example.com/stores/boston"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Public phone number for this location.",
            examples=["+16175551234"],
        ),
    ] = None
    email: Annotated[
        str | None,
        Field(
            description="Public contact email address for this location.",
            examples=["boston@example.com"],
        ),
    ] = None
    manager_name: Annotated[
        str | None,
        Field(
            description="Name of the person responsible for this location.",
            examples=["Alex Chen"],
        ),
    ] = None
    manager_email: Annotated[
        str | None,
        Field(
            description="Email address of the person responsible for this location.",
            examples=["alex.chen@example.com"],
        ),
    ] = None
    features: Annotated[
        list[str] | None,
        Field(
            description="Amenities or capabilities offered at this location.",
            examples=[["curbside-pickup", "returns"]],
        ),
    ] = None
    profile_property_value: Annotated[
        str | None,
        Field(
            description="Value written to the location profile property on profiles associated with this location.",
            examples=["Klaviyo Boston"],
        ),
    ] = None
    profile_count: Annotated[
        int | None,
        Field(
            description="Number of profiles currently associated with this location. Recomputed periodically, so it lags recent segment membership changes.",
            examples=[1284],
        ),
    ] = None
    segment_count: Annotated[
        int | None,
        Field(
            description="Number of segments linked to this location. Available via `?include=segments`.",
            examples=[3],
        ),
    ] = None


class LocationUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(
            description="Name of the location. Leading and trailing whitespace is stripped; the result must be non-empty. Maximum 255 characters.",
            examples=["Klaviyo Boston"],
        ),
    ] = None
    address1: Annotated[
        str | None,
        Field(
            description="First line of the street address.", examples=["125 Summer St"]
        ),
    ] = None
    address2: Annotated[
        str | None,
        Field(
            description="Second line of the street address, such as a suite or floor.",
            examples=["Floor 6"],
        ),
    ] = None
    city: Annotated[
        str | None, Field(description="City or town.", examples=["Boston"])
    ] = None
    region: Annotated[
        str | None,
        Field(
            description="State, province, or other top-level administrative area.",
            examples=["MA"],
        ),
    ] = None
    zip: Annotated[
        str | None, Field(description="Postal code.", examples=["02110"])
    ] = None
    country: Annotated[
        str | None,
        Field(description="Country name or ISO country code.", examples=["US"]),
    ] = None
    latitude: Annotated[
        float | None, Field(description="Latitude of the location.", examples=[42.3505])
    ] = None
    longitude: Annotated[
        float | None,
        Field(description="Longitude of the location.", examples=[-71.055]),
    ] = None
    type_label: Annotated[
        str | None,
        Field(
            description="Your own category for this location. Maximum 50 characters.",
            examples=["Flagship store"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="Free-text description of the location.",
            examples=["Corner store with in-store pickup."],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="Web page for this location. Maximum 500 characters.",
            examples=["https://example.com/stores/boston"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Public phone number for this location. Maximum 20 characters.",
            examples=["+16175551234"],
        ),
    ] = None
    email: Annotated[
        str | None,
        Field(
            description="Public contact email address for this location. Maximum 255 characters.",
            examples=["boston@example.com"],
        ),
    ] = None
    manager_name: Annotated[
        str | None,
        Field(
            description="Name of the person responsible for this location. Maximum 255 characters.",
            examples=["Alex Chen"],
        ),
    ] = None
    manager_email: Annotated[
        str | None,
        Field(
            description="Email address of the person responsible for this location. Maximum 255 characters.",
            examples=["alex.chen@example.com"],
        ),
    ] = None
    features: Annotated[
        list[str] | None,
        Field(
            description="Amenities or capabilities offered at this location.",
            examples=[["curbside-pickup", "returns"]],
        ),
    ] = None
    profile_property_value: Annotated[
        str | None,
        Field(
            description="Value written to the location profile property on profiles associated with this location. Maximum 500 characters.",
            examples=["Klaviyo Boston"],
        ),
    ] = None


class LocationUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["location"], Field(title="LocationResourceName")] = (
        "location"
    )
    id: Annotated[
        str | None,
        Field(
            description="Identifier of the location to update. Must match the id in the path.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ] = None
    attributes: LocationUpdateRequestRequest


class LocationUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: LocationUpdateRequestRequestData


class MarketingChannel(StrEnum):
    """
    A channel imported locations' proximity segments target.
    """

    email = "email"
    sms = "sms"
    push = "push"
    whatsapp = "whatsapp"


class Links(KlaviyoModel):
    self: str


class ProximitySegmentDefinitionQueryRequestUnit(StrEnum):
    """
    Unit `radius` is measured in.
    """

    miles = "miles"
    kilometers = "kilometers"


class ProximitySegmentDefinitionQueryRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    radius: Annotated[
        float,
        Field(
            description="Distance from the location that profiles must be within, in `unit`.",
            examples=[30],
        ),
    ] = 30
    unit: Annotated[
        ProximitySegmentDefinitionQueryRequestUnit,
        Field(
            description="Unit `radius` is measured in.",
            examples=["miles"],
            title="ProximitySegmentDefinitionQueryRequestUnit",
        ),
    ] = "miles"


class LocationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["location"], Field(title="LocationResourceName")] = (
        "location"
    )
    id: str


class ProximitySegmentDefinitionQueryRequestRelationshipsLocation(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        LocationResourceIdentifier, Field(title="LocationResourceIdentifier")
    ]


class ProximitySegmentDefinitionQueryRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    location: Annotated[
        ProximitySegmentDefinitionQueryRequestRelationshipsLocation,
        Field(title="ProximitySegmentDefinitionQueryRequestRelationshipsLocation"),
    ]


class ProximitySegmentDefinitionResponse(KlaviyoModel):
    name: Annotated[
        str,
        Field(
            description="Suggested segment name, taken from the location's name.",
            examples=["Klaviyo Boston"],
        ),
    ]
    definition: Annotated[
        dict[str, Any],
        Field(
            description="The segment's conditions, in the same format the segments API uses. Pass this back unchanged when creating a segment through `POST /api/segments`.",
            title="ProximitySegmentDefinitionResponseDefinition",
        ),
    ]


class ProximitySegmentDefinitionResponseData(KlaviyoModel):
    type: Annotated[
        Literal["proximity-segment-definition"],
        Field(title="ProximitySegmentDefinitionResourceName"),
    ] = "proximity-segment-definition"
    id: Annotated[
        str,
        Field(
            description="Identifier of the location this definition was seeded from.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]
    attributes: ProximitySegmentDefinitionResponse
    links: Links


class ProximitySegmentDefinitionResponseDataWrapper(KlaviyoModel):
    data: ProximitySegmentDefinitionResponseData
    links: Links | None = None


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class SegmentResourceName(RootModel[Literal["segment"]]):
    root: Annotated[Literal["segment"], Field(title="SegmentResourceName")]


class SegmentResponse(KlaviyoModel):
    name: Annotated[
        str,
        Field(
            description="Name of the segment.",
            examples=["Klaviyo Boston - within 10 miles"],
        ),
    ]
    definition: Annotated[
        dict[str, Any] | None,
        Field(
            description="The segment's conditions, in the same format the segments API uses. Pass this back unchanged when creating a segment through `POST /api/segments`.",
            title="SegmentResponseDefinition",
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the segment was created, in ISO 8601 format.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the segment was last updated, in ISO 8601 format.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    linked_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when this segment was linked to the location, in ISO 8601 format.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class SegmentResponseData(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentResourceName")] = "segment"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this segment.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]
    attributes: SegmentResponse
    links: Links


class SegmentResponseDataListWrapper(KlaviyoModel):
    data: list[SegmentResponseData]
    links: CollectionLinks | None = None


class SegmentResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentResourceName")]
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this segment.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]
    links: Links


class SegmentResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[SegmentResponseIdOnlyData]
    links: CollectionLinks | None = None


class IncludedSegmentResponseData(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentResourceName")]
    id: Annotated[
        str,
        Field(
            description="Identifier of the segment.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]
    links: Links


class LiveEventCreateRequestRequestRelationshipsHostLocations(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[LocationResourceIdentifier]


class LiveEventCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    host_locations: Annotated[
        LiveEventCreateRequestRequestRelationshipsHostLocations | None,
        Field(
            alias="host-locations",
            title="LiveEventCreateRequestRequestRelationshipsHostLocations",
        ),
    ] = None


class LiveEventCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["location-live-event"], Field(title="LocationLiveEventResourceName")
    ] = "location-live-event"
    attributes: LiveEventCreateRequestRequest
    relationships: Annotated[
        LiveEventCreateRequestRequestRelationships | None,
        Field(title="LiveEventCreateRequestRequestRelationships"),
    ] = None


class LiveEventCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: LiveEventCreateRequestRequestData


class LiveEventResponseRelationshipsHostLocations(KlaviyoModel):
    data: list[LocationResourceIdentifier] | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentResourceName")]
    id: str


class LiveEventResponseRelationshipsSegments(KlaviyoModel):
    data: list[IncludedSegmentResponseData | SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class LiveEventResponseRelationships(KlaviyoModel):
    host_locations: Annotated[
        LiveEventResponseRelationshipsHostLocations | None,
        Field(
            alias="host-locations", title="LiveEventResponseRelationshipsHostLocations"
        ),
    ] = None
    segments: Annotated[
        LiveEventResponseRelationshipsSegments | None,
        Field(title="LiveEventResponseRelationshipsSegments"),
    ] = None


class LiveEventResponseData(KlaviyoModel):
    type: Annotated[
        Literal["location-live-event"], Field(title="LocationLiveEventResourceName")
    ] = "location-live-event"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this live event.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6B"],
        ),
    ]
    attributes: LiveEventResponse
    relationships: Annotated[
        LiveEventResponseRelationships | None,
        Field(title="LiveEventResponseRelationships"),
    ] = None
    links: Links


class LiveEventResponseDataListWrapper(KlaviyoModel):
    data: list[LiveEventResponseData]
    links: CollectionLinks | None = None


class LiveEventUpdateRequestRequestRelationshipsHostLocations(
    LiveEventCreateRequestRequestRelationshipsHostLocations
):
    pass


class LiveEventUpdateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    host_locations: Annotated[
        LiveEventUpdateRequestRequestRelationshipsHostLocations | None,
        Field(
            alias="host-locations",
            title="LiveEventUpdateRequestRequestRelationshipsHostLocations",
        ),
    ] = None


class LiveEventUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["location-live-event"], Field(title="LocationLiveEventResourceName")
    ] = "location-live-event"
    id: Annotated[
        str | None,
        Field(
            description="Identifier of the live event to update. Must match the id in the path.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6B"],
        ),
    ] = None
    attributes: LiveEventUpdateRequestRequest
    relationships: Annotated[
        LiveEventUpdateRequestRequestRelationships | None,
        Field(title="LiveEventUpdateRequestRequestRelationships"),
    ] = None


class LiveEventUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: LiveEventUpdateRequestRequestData


class LocationBulkCreateJobResponseRelationshipsLocations(KlaviyoModel):
    data: list[LocationResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class LocationBulkCreateJobResponseRelationshipsImportErrors(KlaviyoModel):
    data: list[ImportErrorResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class LocationBulkCreateJobResponseRelationships(KlaviyoModel):
    locations: Annotated[
        LocationBulkCreateJobResponseRelationshipsLocations,
        Field(title="LocationBulkCreateJobResponseRelationshipsLocations"),
    ]
    import_errors: Annotated[
        LocationBulkCreateJobResponseRelationshipsImportErrors,
        Field(
            alias="import-errors",
            title="LocationBulkCreateJobResponseRelationshipsImportErrors",
        ),
    ]


class LocationBulkCreateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["location-bulk-create-job"],
        Field(title="LocationBulkCreateJobResourceName"),
    ] = "location-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this job.",
            examples=["9d3c2b1a-7e6f-4d5c-8b9a-0e1f2a3b4c5d"],
        ),
    ]
    attributes: LocationBulkCreateJobResponse
    relationships: Annotated[
        LocationBulkCreateJobResponseRelationships,
        Field(title="LocationBulkCreateJobResponseRelationships"),
    ]
    links: Links


class LocationBulkCreateJobResponseDataListWrapper(KlaviyoModel):
    data: list[LocationBulkCreateJobResponseData]
    links: CollectionLinks | None = None


class LocationBulkCreateJobResponseDataWrapper(KlaviyoModel):
    data: LocationBulkCreateJobResponseData
    links: Links | None = None


class LocationCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["location"], Field(title="LocationResourceName")] = (
        "location"
    )
    attributes: LocationCreateRequestRequest


class LocationCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: LocationCreateRequestRequestData


class LocationHubSettingResponseData(KlaviyoModel):
    type: Annotated[
        Literal["location-hub-setting"], Field(title="LocationHubSettingResourceName")
    ] = "location-hub-setting"
    id: Annotated[
        str,
        Field(
            description="The account identifier for these settings.",
            examples=["abCdEf"],
        ),
    ]
    attributes: LocationHubSettingResponse
    links: Links


class LocationHubSettingResponseDataWrapper(KlaviyoModel):
    data: LocationHubSettingResponseData
    links: Links | None = None


class LocationImportErrorResponseData(KlaviyoModel):
    type: Annotated[Literal["import-error"], Field(title="ImportErrorResourceName")] = (
        "import-error"
    )
    id: Annotated[
        str,
        Field(
            description="Identifier unique within the bulk create job.",
            examples=["9d3c2b1a-7e6f-4d5c-8b9a-0e1f2a3b4c5d:0"],
        ),
    ]
    attributes: LocationImportErrorResponse
    links: Links


class LocationImportErrorResponseDataListWrapper(KlaviyoModel):
    data: list[LocationImportErrorResponseData]
    links: CollectionLinks | None = None


class LocationImportErrorResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["import-error"], Field(title="ImportErrorResourceName")]
    id: Annotated[
        str,
        Field(
            description="Identifier unique within the bulk create job.",
            examples=["9d3c2b1a-7e6f-4d5c-8b9a-0e1f2a3b4c5d:0"],
        ),
    ]
    links: Links


class LocationImportErrorResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[LocationImportErrorResponseIdOnlyData]
    links: CollectionLinks | None = None


class LocationResponseRelationshipsSegments(LiveEventResponseRelationshipsSegments):
    pass


class LocationResponseRelationships(KlaviyoModel):
    segments: Annotated[
        LocationResponseRelationshipsSegments | None,
        Field(title="LocationResponseRelationshipsSegments"),
    ] = None


class LocationResponseData(KlaviyoModel):
    type: Annotated[Literal["location"], Field(title="LocationResourceName")] = (
        "location"
    )
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this location.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]
    attributes: LocationResponse
    relationships: Annotated[
        LocationResponseRelationships | None,
        Field(title="LocationResponseRelationships"),
    ] = None
    links: Links


class LocationResponseDataListWrapper(KlaviyoModel):
    data: list[LocationResponseData]
    links: CollectionLinks | None = None


class LocationResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["location"], Field(title="LocationResourceName")]
    id: Annotated[
        str,
        Field(
            description="Primary key that uniquely identifies this location.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]
    links: Links


class LocationResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[LocationResponseIdOnlyData]
    links: CollectionLinks | None = None


class ProximitySegmentDefinitionQueryRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["proximity-segment-definition"],
        Field(title="ProximitySegmentDefinitionResourceName"),
    ] = "proximity-segment-definition"
    attributes: ProximitySegmentDefinitionQueryRequest
    relationships: Annotated[
        ProximitySegmentDefinitionQueryRequestRelationships,
        Field(title="ProximitySegmentDefinitionQueryRequestRelationships"),
    ]


class ProximitySegmentDefinitionQueryRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProximitySegmentDefinitionQueryRequestData


class SegmentIdentifierRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["segment"], Field(title="SegmentResourceName")] = "segment"
    id: Annotated[
        str,
        Field(
            description="Identifier of the segment.",
            examples=["01HQ8V5X9K2M4N6P8R0T2W4Y6A"],
        ),
    ]


class SegmentIdentifierRequestDataListWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[SegmentIdentifierRequestData]


class LiveEventResponseDocument(KlaviyoModel):
    data: LiveEventResponseData
    links: Links | None = None
    included: list[IncludedSegmentResponseData] | None = None


class LocationResponseDocument(KlaviyoModel):
    data: LocationResponseData
    links: Links | None = None
    included: list[IncludedSegmentResponseData] | None = None


class LocationBulkCreateJobCreateRequestRequestLocations(KlaviyoModel):
    """
    Locations to create, using the same `location` resource as Create Location. Send 1 to 500. Each must include `type_label`, `address1`, `city`, `zip`, and `country`; `latitude`, `longitude`, `features`, and `profile_property_value` are not supported yet.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[LocationCreateRequestRequestData]


class LocationBulkCreateJobCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    locations: Annotated[
        LocationBulkCreateJobCreateRequestRequestLocations,
        Field(
            description="Locations to create, using the same `location` resource as Create Location. Send 1 to 500. Each must include `type_label`, `address1`, `city`, `zip`, and `country`; `latitude`, `longitude`, `features`, and `profile_property_value` are not supported yet.",
            title="LocationBulkCreateJobCreateRequestRequestLocations",
        ),
    ]
    marketing_channels: Annotated[
        list[MarketingChannel],
        Field(
            description="Channels each created location's proximity segment targets.",
            examples=[["email", "sms"]],
        ),
    ]
    proximity_radius: Annotated[
        float,
        Field(
            description="Proximity radius applied to every created location. Must be positive.",
            examples=[10],
        ),
    ]
    proximity_unit: Annotated[
        LocationBulkCreateJobCreateRequestRequestProximityUnit,
        Field(
            description="Unit of `proximity_radius`.",
            examples=["miles"],
            title="LocationBulkCreateJobCreateRequestRequestProximityUnit",
        ),
    ]


class LocationBulkCreateJobCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["location-bulk-create-job"],
        Field(title="LocationBulkCreateJobResourceName"),
    ] = "location-bulk-create-job"
    attributes: LocationBulkCreateJobCreateRequestRequest


class LocationBulkCreateJobCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: LocationBulkCreateJobCreateRequestRequestData
