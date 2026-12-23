# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import date, datetime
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


class ProfileUpsertQueryAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None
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


class ProfileMetaParam(TypedDict, total=False):
    patch_properties: ProfileMetaPatchPropertiesParam | None
    patch_identifiers: PatchIdentifiersParam | None


class ProfileUpsertQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[ProfileUpsertQueryAttributesParam]
    meta: ProfileMetaParam | None


class ProfileImportJobCreateQueryProfilesParam(TypedDict, total=False):
    """Array of profiles to create or update"""

    data: Required[Sequence[ProfileUpsertQueryResourceObjectParam]]


class BulkImportProfilesAttributes(TypedDict, total=False):
    profiles: Required[ProfileImportJobCreateQueryProfilesParam]


class BulkImportProfilesRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    lists: list[str] | tuple[str, ...]


class SubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["SUBSCRIBED"]]
    consented_at: str | datetime | None


class OpenTrackingSubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["SUBSCRIBED"]]


class ClickTrackingSubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["SUBSCRIBED"]]


class EmailSubscriptionParametersParam(TypedDict, total=False):
    marketing: SubscriptionParametersParam | None
    open_tracking: OpenTrackingSubscriptionParametersParam | None
    click_tracking: ClickTrackingSubscriptionParametersParam | None


class SMSSubscriptionParametersParam(TypedDict, total=False):
    marketing: SubscriptionParametersParam | None
    transactional: SubscriptionParametersParam | None


class WhatsAppSubscriptionParametersParam(TypedDict, total=False):
    marketing: SubscriptionParametersParam | None
    transactional: SubscriptionParametersParam | None


class PushTokenDeviceMetadataParam(TypedDict, total=False):
    device_id: str | None
    klaviyo_sdk: (
        Literal["android", "flutter", "flutter_community", "react_native", "swift"]
        | None
    )
    sdk_version: str | None
    device_model: str | None
    os_name: Literal["android", "ios", "ipados", "macos", "tvos"] | None
    os_version: str | None
    manufacturer: str | None
    app_name: str | None
    app_version: str | None
    app_build: str | None
    app_id: str | None
    environment: Literal["debug", "release"] | None


class PushTokenEntryParam(TypedDict, total=False):
    token: Required[str]
    platform: Required[Literal["android", "ios"]]
    vendor: Required[Literal["apns", "fcm"]]
    enablement_status: (
        Literal["AUTHORIZED", "DENIED", "NOT_DETERMINED", "PROVISIONAL", "UNAUTHORIZED"]
        | None
    )
    background: Literal["AVAILABLE", "DENIED", "RESTRICTED"] | None
    device_metadata: PushTokenDeviceMetadataParam | None


class PushSubscriptionParametersParam(TypedDict, total=False):
    marketing: Required[SubscriptionParametersParam]
    tokens: Sequence[PushTokenEntryParam] | None
    anonymous_id: str | None


class DataSharingAndSellingSubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["SUBSCRIBED"]]
    consented_at: str | datetime | None


class SubscriptionChannelsParam(TypedDict, total=False):
    email: EmailSubscriptionParametersParam | None
    sms: SMSSubscriptionParametersParam | None
    whatsapp: WhatsAppSubscriptionParametersParam | None
    push: PushSubscriptionParametersParam | None
    data_sharing_and_selling: DataSharingAndSellingSubscriptionParametersParam | None


class ProfileSubscriptionCreateQueryAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    subscriptions: Required[SubscriptionChannelsParam]
    age_gated_date_of_birth: str | date | None


class ProfileSubscriptionCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[ProfileSubscriptionCreateQueryAttributesParam]


class SubscriptionCreateJobCreateQueryProfilesParam(TypedDict, total=False):
    """The profile(s) to subscribe"""

    data: Required[Sequence[ProfileSubscriptionCreateQueryResourceObjectParam]]


class BulkSubscribeProfilesAttributes(TypedDict, total=False):
    custom_source: str | None
    profiles: Required[SubscriptionCreateJobCreateQueryProfilesParam]
    historical_import: bool | None


class BulkSubscribeProfilesRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    list: str


class ProfileSuppressionCreateQueryAttributesParam(TypedDict, total=False):
    email: Required[str]


class ProfileSuppressionCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    attributes: Required[ProfileSuppressionCreateQueryAttributesParam]


class SuppressionCreateJobCreateQueryProfilesParam(TypedDict, total=False):
    """The profile(s) to create suppressions for."""

    data: Required[Sequence[ProfileSuppressionCreateQueryResourceObjectParam]]


class BulkSuppressProfilesAttributes(TypedDict, total=False):
    profiles: SuppressionCreateJobCreateQueryProfilesParam | None


class BulkSuppressProfilesRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    list: str
    segment: str


class UnsubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["UNSUBSCRIBED"]]


class OpenTrackingUnsubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["UNSUBSCRIBED"]]


class ClickTrackingUnsubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["UNSUBSCRIBED"]]


class EmailUnsubscriptionParametersParam(TypedDict, total=False):
    marketing: UnsubscriptionParametersParam | None
    open_tracking: OpenTrackingUnsubscriptionParametersParam | None
    click_tracking: ClickTrackingUnsubscriptionParametersParam | None


class SMSUnsubscriptionParametersParam(TypedDict, total=False):
    marketing: UnsubscriptionParametersParam | None
    transactional: UnsubscriptionParametersParam | None


class WhatsAppUnsubscriptionParametersParam(TypedDict, total=False):
    marketing: UnsubscriptionParametersParam | None
    transactional: UnsubscriptionParametersParam | None
    conversational: UnsubscriptionParametersParam | None


class PushUnsubscriptionParametersParam(TypedDict, total=False):
    marketing: Required[UnsubscriptionParametersParam]
    tokens: Required[Sequence[PushTokenEntryParam]]


class DataSharingAndSellingUnsubscriptionParametersParam(TypedDict, total=False):
    consent: Required[Literal["UNSUBSCRIBED"]]


class UnsubscriptionChannelsParam(TypedDict, total=False):
    email: EmailUnsubscriptionParametersParam | None
    sms: SMSUnsubscriptionParametersParam | None
    whatsapp: WhatsAppUnsubscriptionParametersParam | None
    push: PushUnsubscriptionParametersParam | None
    data_sharing_and_selling: DataSharingAndSellingUnsubscriptionParametersParam | None


class ProfileSubscriptionDeleteQueryAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    subscriptions: Required[UnsubscriptionChannelsParam]


class ProfileSubscriptionDeleteQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[ProfileSubscriptionDeleteQueryAttributesParam]


class SubscriptionDeleteJobCreateQueryProfilesParam(TypedDict, total=False):
    """The profile(s) to unsubscribe"""

    data: Required[Sequence[ProfileSubscriptionDeleteQueryResourceObjectParam]]


class BulkUnsubscribeProfilesAttributes(TypedDict, total=False):
    profiles: Required[SubscriptionDeleteJobCreateQueryProfilesParam]


class BulkUnsubscribeProfilesRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    list: str


class ProfileSuppressionDeleteQueryAttributesParam(TypedDict, total=False):
    email: Required[str]


class ProfileSuppressionDeleteQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    attributes: Required[ProfileSuppressionDeleteQueryAttributesParam]


class SuppressionDeleteJobCreateQueryProfilesParam(TypedDict, total=False):
    """The profile(s) to remove suppressions for."""

    data: Required[Sequence[ProfileSuppressionDeleteQueryResourceObjectParam]]


class BulkUnsuppressProfilesAttributes(TypedDict, total=False):
    profiles: SuppressionDeleteJobCreateQueryProfilesParam | None


class BulkUnsuppressProfilesRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    list: str
    segment: str


class CreateOrUpdateProfileAttributes(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None
    _kx: str | None
    first_name: str | None
    last_name: str | None
    organization: str | None
    locale: str | None
    title: str | None
    image: str | None
    location: ProfileLocationParam | None
    properties: Mapping[str, Any] | None


class CreateOrUpdateProfileMeta(TypedDict, total=False):
    patch_properties: ProfileMetaPatchPropertiesParam | None
    patch_identifiers: PatchIdentifiersParam | None


class CreateProfileAttributes(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None
    first_name: str | None
    last_name: str | None
    organization: str | None
    locale: str | None
    title: str | None
    image: str | None
    location: ProfileLocationParam | None
    properties: Mapping[str, Any] | None


class DeviceMetadataParam(TypedDict, total=False):
    device_id: str | None
    klaviyo_sdk: (
        Literal["android", "flutter", "flutter_community", "react_native", "swift"]
        | None
    )
    sdk_version: str | None
    device_model: str | None
    os_name: Literal["android", "ios", "ipados", "macos", "tvos"] | None
    os_version: str | None
    manufacturer: str | None
    app_name: str | None
    app_version: str | None
    app_build: str | None
    app_id: str | None
    environment: Literal["debug", "release"] | None


class PushProfileUpsertQueryAttributesParam(TypedDict, total=False):
    phone_number: str | None
    external_id: str | None
    _kx: str | None
    first_name: str | None
    last_name: str | None
    organization: str | None
    locale: str | None
    title: str | None
    image: str | None
    location: ProfileLocationParam | None
    properties: Mapping[str, Any] | None
    email: str | None


class PushProfileUpsertQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[PushProfileUpsertQueryAttributesParam]
    meta: ProfileMetaParam | None


class PushTokenCreateQueryProfileParam(TypedDict, total=False):
    """The profile associated with the push token to create/update"""

    data: Required[PushProfileUpsertQueryResourceObjectParam]


class CreatePushTokenAttributes(TypedDict, total=False):
    token: Required[str]
    platform: Required[Literal["android", "ios"]]
    enablement_status: (
        Literal["AUTHORIZED", "DENIED", "NOT_DETERMINED", "PROVISIONAL", "UNAUTHORIZED"]
        | None
    )
    vendor: Required[Literal["apns", "fcm"]]
    background: Literal["AVAILABLE", "DENIED", "RESTRICTED"] | None
    device_metadata: DeviceMetadataParam | None
    profile: Required[PushTokenCreateQueryProfileParam]


class MergeProfilesRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    profiles: Required[list[str] | tuple[str, ...]]


class UpdateProfileAttributes(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None
    first_name: str | None
    last_name: str | None
    organization: str | None
    locale: str | None
    title: str | None
    image: str | None
    location: ProfileLocationParam | None
    properties: Mapping[str, Any] | None


class UpdateProfileMeta(TypedDict, total=False):
    patch_properties: ProfileMetaPatchPropertiesParam | None
    patch_identifiers: PatchIdentifiersParam | None
