# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _deprecated_alias,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    BulkProfileSuppressionsCreateJobResponseResource,
    BulkProfileSuppressionsRemoveJobResponseResource,
    GetBulkProfileSuppressionsCreateJobResponse,
    GetBulkProfileSuppressionsCreateJobResponseCollection,
    GetBulkProfileSuppressionsRemoveJobResponse,
    GetBulkProfileSuppressionsRemoveJobResponseCollection,
    GetConversationResponse,
    GetConversationResponseCollection,
    GetImportErrorResponseCollection,
    GetListResponseCollection,
    GetProfileBulkImportJobListsRelationshipsResponseCollection,
    GetProfileBulkImportJobProfilesRelationshipsResponseCollection,
    GetProfileConversationRelationshipResponse,
    GetProfileConversationsRelationshipsResponseCollection,
    GetProfileImportJobResponse,
    GetProfileImportJobResponseCollection,
    GetProfileListsRelationshipsResponseCollection,
    GetProfilePushTokensRelationshipsResponseCollection,
    GetProfileResponse,
    GetProfileResponseCollection,
    GetProfileResponseCollectionItem,
    GetProfileResponsePluralConversations,
    GetProfileResponsePluralConversationsCollection,
    GetProfileResponsePluralConversationsCollectionItem,
    GetProfileSegmentsRelationshipsResponseCollection,
    GetPushTokenProfileRelationshipResponse,
    GetPushTokenResponse,
    GetPushTokenResponseCollection,
    GetSegmentResponseCollection,
    ImportErrorResponseResource,
    PatchProfileResponse,
    PostBulkProfileSuppressionsCreateJobResponse,
    PostBulkProfileSuppressionsRemoveJobResponse,
    PostProfileImportJobResponse,
    PostProfileMergeResponse,
    PostProfileResponse,
    ProfileCreateQuery,
    ProfileCreateQueryAttributes,
    ProfileImportJobCreateQuery,
    ProfileImportJobCreateQueryAttributes,
    ProfileImportJobResponseResource,
    ProfileMergeQuery,
    ProfileMeta,
    ProfilePartialUpdateQuery,
    ProfilePartialUpdateQueryAttributes,
    ProfileResourceIdentifier,
    ProfileUpsertQuery,
    ProfileUpsertQueryAttributes,
    PushTokenCreateQuery,
    PushTokenCreateQueryAttributes,
    PushTokenResponseResource,
    SubscriptionCreateJobCreateQuery,
    SubscriptionCreateJobCreateQueryAttributes,
    SubscriptionDeleteJobCreateQuery,
    SubscriptionDeleteJobCreateQueryAttributes,
    SuppressionCreateJobCreateQuery,
    SuppressionCreateJobCreateQueryAttributes,
    SuppressionDeleteJobCreateQuery,
    SuppressionDeleteJobCreateQueryAttributes,
)

from .params import (
    BulkImportProfilesAttributes,
    BulkImportProfilesRelationships,
    BulkSubscribeProfilesAttributes,
    BulkSubscribeProfilesRelationships,
    BulkSuppressProfilesAttributes,
    BulkSuppressProfilesRelationships,
    BulkUnsubscribeProfilesAttributes,
    BulkUnsubscribeProfilesRelationships,
    BulkUnsuppressProfilesAttributes,
    BulkUnsuppressProfilesRelationships,
    CreateOrUpdateProfileAttributes,
    CreateOrUpdateProfileMeta,
    CreateProfileAttributes,
    CreatePushTokenAttributes,
    MergeProfilesRelationships,
    UpdateProfileAttributes,
    UpdateProfileMeta,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ConversationFields = Literal["channel", "id"]
_ListFields = Literal["created", "id", "name", "opt_in_process", "updated"]
_ProfileBulkImportJobFields = Literal[
    "completed_at",
    "completed_count",
    "created_at",
    "expires_at",
    "failed_count",
    "id",
    "started_at",
    "status",
    "total_count",
]
_ProfileFields = Literal[
    "created",
    "email",
    "external_id",
    "first_name",
    "hashed_email",
    "hashed_phone_number",
    "id",
    "image",
    "last_event_date",
    "last_name",
    "locale",
    "location",
    "location.address1",
    "location.address2",
    "location.city",
    "location.country",
    "location.ip",
    "location.latitude",
    "location.longitude",
    "location.region",
    "location.timezone",
    "location.zip",
    "organization",
    "phone_number",
    "predictive_analytics",
    "predictive_analytics.average_days_between_orders",
    "predictive_analytics.average_order_value",
    "predictive_analytics.churn_probability",
    "predictive_analytics.discount_affinity",
    "predictive_analytics.discount_affinity.is_control",
    "predictive_analytics.discount_affinity.predicted_rank",
    "predictive_analytics.expected_date_of_next_order",
    "predictive_analytics.historic_clv",
    "predictive_analytics.historic_number_of_orders",
    "predictive_analytics.predicted_clv",
    "predictive_analytics.predicted_number_of_orders",
    "predictive_analytics.ranked_channel_affinity",
    "predictive_analytics.total_clv",
    "properties",
    "subscriptions",
    "subscriptions.data_sharing_and_selling",
    "subscriptions.data_sharing_and_selling.can_receive",
    "subscriptions.data_sharing_and_selling.consent",
    "subscriptions.data_sharing_and_selling.consent_timestamp",
    "subscriptions.data_sharing_and_selling.created_timestamp",
    "subscriptions.data_sharing_and_selling.last_updated",
    "subscriptions.data_sharing_and_selling.metadata",
    "subscriptions.data_sharing_and_selling.valid_until",
    "subscriptions.email",
    "subscriptions.email.click_tracking",
    "subscriptions.email.click_tracking.can_receive",
    "subscriptions.email.click_tracking.consent",
    "subscriptions.email.click_tracking.consent_timestamp",
    "subscriptions.email.click_tracking.created_timestamp",
    "subscriptions.email.click_tracking.last_updated",
    "subscriptions.email.click_tracking.metadata",
    "subscriptions.email.click_tracking.valid_until",
    "subscriptions.email.marketing",
    "subscriptions.email.marketing.can_receive_email_marketing",
    "subscriptions.email.marketing.consent",
    "subscriptions.email.marketing.consent_timestamp",
    "subscriptions.email.marketing.custom_method_detail",
    "subscriptions.email.marketing.double_optin",
    "subscriptions.email.marketing.last_updated",
    "subscriptions.email.marketing.list_suppressions",
    "subscriptions.email.marketing.method",
    "subscriptions.email.marketing.method_detail",
    "subscriptions.email.marketing.suppression",
    "subscriptions.email.open_tracking",
    "subscriptions.email.open_tracking.can_receive",
    "subscriptions.email.open_tracking.consent",
    "subscriptions.email.open_tracking.consent_timestamp",
    "subscriptions.email.open_tracking.created_timestamp",
    "subscriptions.email.open_tracking.last_updated",
    "subscriptions.email.open_tracking.metadata",
    "subscriptions.email.open_tracking.valid_until",
    "subscriptions.mobile_push",
    "subscriptions.mobile_push.marketing",
    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
    "subscriptions.mobile_push.marketing.consent",
    "subscriptions.mobile_push.marketing.consent_timestamp",
    "subscriptions.sms",
    "subscriptions.sms.marketing",
    "subscriptions.sms.marketing.can_receive_sms_marketing",
    "subscriptions.sms.marketing.consent",
    "subscriptions.sms.marketing.consent_timestamp",
    "subscriptions.sms.marketing.last_updated",
    "subscriptions.sms.marketing.method",
    "subscriptions.sms.marketing.method_detail",
    "subscriptions.sms.transactional",
    "subscriptions.sms.transactional.can_receive_sms_transactional",
    "subscriptions.sms.transactional.consent",
    "subscriptions.sms.transactional.consent_timestamp",
    "subscriptions.sms.transactional.last_updated",
    "subscriptions.sms.transactional.method",
    "subscriptions.sms.transactional.method_detail",
    "subscriptions.whatsapp",
    "subscriptions.whatsapp.conversational",
    "subscriptions.whatsapp.conversational.can_receive",
    "subscriptions.whatsapp.conversational.consent",
    "subscriptions.whatsapp.conversational.consent_timestamp",
    "subscriptions.whatsapp.conversational.created_timestamp",
    "subscriptions.whatsapp.conversational.last_updated",
    "subscriptions.whatsapp.conversational.metadata",
    "subscriptions.whatsapp.conversational.phone_number",
    "subscriptions.whatsapp.conversational.valid_until",
    "subscriptions.whatsapp.marketing",
    "subscriptions.whatsapp.marketing.can_receive",
    "subscriptions.whatsapp.marketing.consent",
    "subscriptions.whatsapp.marketing.consent_timestamp",
    "subscriptions.whatsapp.marketing.created_timestamp",
    "subscriptions.whatsapp.marketing.last_updated",
    "subscriptions.whatsapp.marketing.metadata",
    "subscriptions.whatsapp.marketing.phone_number",
    "subscriptions.whatsapp.marketing.valid_until",
    "subscriptions.whatsapp.transactional",
    "subscriptions.whatsapp.transactional.can_receive",
    "subscriptions.whatsapp.transactional.consent",
    "subscriptions.whatsapp.transactional.consent_timestamp",
    "subscriptions.whatsapp.transactional.created_timestamp",
    "subscriptions.whatsapp.transactional.last_updated",
    "subscriptions.whatsapp.transactional.metadata",
    "subscriptions.whatsapp.transactional.phone_number",
    "subscriptions.whatsapp.transactional.valid_until",
    "title",
    "updated",
]
_ProfileSuppressionBulkCreateJobFields = Literal[
    "completed_at",
    "completed_count",
    "created_at",
    "id",
    "skipped_count",
    "status",
    "total_count",
]
_ProfileSuppressionBulkDeleteJobFields = Literal[
    "completed_at",
    "completed_count",
    "created_at",
    "id",
    "skipped_count",
    "status",
    "total_count",
]
_PushTokenFields = Literal[
    "background",
    "created",
    "enablement_status",
    "id",
    "metadata",
    "metadata.app_build",
    "metadata.app_id",
    "metadata.app_name",
    "metadata.app_version",
    "metadata.device_id",
    "metadata.device_model",
    "metadata.environment",
    "metadata.klaviyo_sdk",
    "metadata.manufacturer",
    "metadata.os_name",
    "metadata.os_version",
    "metadata.sdk_version",
    "platform",
    "recorded_date",
    "token",
    "vendor",
]
_SegmentFields = Literal[
    "created",
    "definition",
    "definition.condition_groups",
    "id",
    "is_active",
    "is_processing",
    "is_starred",
    "name",
    "updated",
]


class AsyncProfiles(Generic[_D]):
    """Klaviyo Profiles endpoints. Accessed as `client.Profiles` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def bulk_import_profiles(
        self,
        body: ProfileImportJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkImportProfilesAttributes
        | ProfileImportJobCreateQueryAttributes
        | None = None,
        relationships: BulkImportProfilesRelationships | None = None,
        fields_profile_bulk_import_job: Annotated[
            list[_ProfileBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostProfileImportJobResponse | _D | None:
        """Bulk Import Profiles.

        Create a bulk profile import job to create or update a batch of profiles.

        Scopes: `lists:write`, `profiles:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-bulk-import-jobs"
        params: dict[str, Any] = {}
        if fields_profile_bulk_import_job is not None:
            params["fields[profile-bulk-import-job]"] = ",".join(
                str(_x) for _x in fields_profile_bulk_import_job
            )
        payload = _build_body(
            ProfileImportJobCreateQuery,
            body,
            resource_type="profile-bulk-import-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"lists": ("lists", "list", True)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostProfileImportJobResponse | _D | None",
            _to_response(
                PostProfileImportJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_import_profiles,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-bulk-import-jobs",
            summary="Bulk Import Profiles",
            description="Create a bulk profile import job to create or update a batch of profiles.\n\nAccepts up to 10,000 profiles per request. The maximum allowed payload size is 5MB. The maximum allowed payload size per-profile is 100KB.\n\nTo learn more, see our Bulk Profile Import API guide.",
            scopes=("lists:write", "profiles:write"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    spawn_bulk_profile_import_job = _deprecated_alias(
        "spawn_bulk_profile_import_job", "bulk_import_profiles"
    )
    create_profile_bulk_import_job = _deprecated_alias(
        "create_profile_bulk_import_job", "bulk_import_profiles"
    )

    async def bulk_subscribe_profiles(
        self,
        body: SubscriptionCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkSubscribeProfilesAttributes
        | SubscriptionCreateJobCreateQueryAttributes
        | None = None,
        relationships: BulkSubscribeProfilesRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Bulk Subscribe Profiles.

        Subscribe one or more profiles to email marketing, SMS marketing, WhatsApp, or push. If the provided list has double opt-in enabled, profiles will receive a message requiring their confirmation before subscribing. Otherwise, profiles will be immediately subscribed without receiving a confirmation message. Learn more about consent in this guide.

        Scopes: `lists:write`, `profiles:write`, `subscriptions:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-subscription-bulk-create-jobs"
        payload = _build_body(
            SubscriptionCreateJobCreateQuery,
            body,
            resource_type="profile-subscription-bulk-create-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"list": ("list", "list", False)},
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        bulk_subscribe_profiles,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-subscription-bulk-create-jobs",
            summary="Bulk Subscribe Profiles",
            description='Subscribe one or more profiles to email marketing, SMS marketing, WhatsApp, or push. If the provided list has double opt-in enabled, profiles will receive a message requiring their confirmation before subscribing. Otherwise, profiles will be immediately subscribed without receiving a confirmation message. Learn more about consent in this guide.\n\nIf a list is not provided, the opt-in process used will be determined by the [account-level default opt-in setting](https://www.klaviyo.com/settings/account/api-keys).\n\nTo add someone to a list without changing their subscription status, use Add Profile to List.\n\nThis API will remove any `UNSUBSCRIBE`, `SPAM_REPORT` or `USER_SUPPRESSED` suppressions from the provided profiles. Learn more about [suppressed profiles](https://help.klaviyo.com/hc/en-us/articles/115005246108-Understanding-suppressed-email-profiles#what-is-a-suppressed-profile-1).\n\nMaximum number of profiles can be submitted for subscription: 1000\n\nThis endpoint now supports a `historical_import` flag. If this flag is set `true`, profiles being subscribed will bypass double opt-in emails and be subscribed immediately. They will also bypass any associated "Added to list" flows. This is useful for importing historical data where you have already collected consent. If `historical_import` is set to true, the `consented_at` field is required and must be in the past.\n\nPush tokens provided in `push_tokens` will be registered for each profile as long as push subscriptions are consented to.',
            scopes=("lists:write", "profiles:write", "subscriptions:write"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    subscribe_profiles = _deprecated_alias(
        "subscribe_profiles", "bulk_subscribe_profiles"
    )
    create_profile_subscription_bulk_create_job = _deprecated_alias(
        "create_profile_subscription_bulk_create_job", "bulk_subscribe_profiles"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_suppress_profiles(
        self,
        body: SuppressionCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkSuppressProfilesAttributes
        | SuppressionCreateJobCreateQueryAttributes
        | None = None,
        relationships: BulkSuppressProfilesRelationships | None = None,
        fields_profile_suppression_bulk_create_job: Annotated[
            list[_ProfileSuppressionBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBulkProfileSuppressionsCreateJobResponse | _D | None:
        """Bulk Suppress Profiles.

        Manually suppress profiles by email address or specify a segment/list ID to suppress all current members of a segment/list.

        Scopes: `profiles:write`, `subscriptions:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-suppression-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_profile_suppression_bulk_create_job is not None:
            params["fields[profile-suppression-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_profile_suppression_bulk_create_job
            )
        payload = _build_body(
            SuppressionCreateJobCreateQuery,
            body,
            resource_type="profile-suppression-bulk-create-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "list": ("list", "list", False),
                "segment": ("segment", "segment", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostBulkProfileSuppressionsCreateJobResponse | _D | None",
            _to_response(
                PostBulkProfileSuppressionsCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_suppress_profiles,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-suppression-bulk-create-jobs",
            summary="Bulk Suppress Profiles",
            description="Manually suppress profiles by email address or specify a segment/list ID to suppress all current members of a segment/list.\n\nSuppressed profiles cannot receive email marketing, independent of their consent status. To learn more, see our guides on [email suppressions](https://help.klaviyo.com/hc/en-us/articles/115005246108#what-is-a-suppressed-profile-1) and collecting consent.\n\nEmail address per request limit: 100",
            scopes=("profiles:write", "subscriptions:write"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    suppress_profiles = _deprecated_alias("suppress_profiles", "bulk_suppress_profiles")
    create_profile_suppression_bulk_create_job = _deprecated_alias(
        "create_profile_suppression_bulk_create_job", "bulk_suppress_profiles"
    )

    async def bulk_unsubscribe_profiles(
        self,
        body: SubscriptionDeleteJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkUnsubscribeProfilesAttributes
        | SubscriptionDeleteJobCreateQueryAttributes
        | None = None,
        relationships: BulkUnsubscribeProfilesRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Bulk Unsubscribe Profiles.

        Unsubscribe one or more profiles from email marketing, SMS marketing, push marketing, or a combination. Learn more about consent in this guide.

        Scopes: `lists:write`, `profiles:write`, `subscriptions:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-subscription-bulk-delete-jobs"
        payload = _build_body(
            SubscriptionDeleteJobCreateQuery,
            body,
            resource_type="profile-subscription-bulk-delete-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"list": ("list", "list", False)},
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        bulk_unsubscribe_profiles,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-subscription-bulk-delete-jobs",
            summary="Bulk Unsubscribe Profiles",
            description="Unsubscribe one or more profiles from email marketing, SMS marketing, push marketing, or a combination. Learn more about consent in this guide.\n\nPush tokens provided in `subscriptions.push.tokens` will be removed for the specified profiles.\n\nTo remove someone from a list without changing their subscription status, use Remove Profiles from List.\n\nMaximum number of profiles per call: 100",
            scopes=("lists:write", "profiles:write", "subscriptions:write"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    unsubscribe_profiles = _deprecated_alias(
        "unsubscribe_profiles", "bulk_unsubscribe_profiles"
    )
    create_profile_subscription_bulk_delete_job = _deprecated_alias(
        "create_profile_subscription_bulk_delete_job", "bulk_unsubscribe_profiles"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_unsuppress_profiles(
        self,
        body: SuppressionDeleteJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkUnsuppressProfilesAttributes
        | SuppressionDeleteJobCreateQueryAttributes
        | None = None,
        relationships: BulkUnsuppressProfilesRelationships | None = None,
        fields_profile_suppression_bulk_delete_job: Annotated[
            list[_ProfileSuppressionBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostBulkProfileSuppressionsRemoveJobResponse | _D | None:
        """Bulk Unsuppress Profiles.

        Manually unsuppress profiles by email address or specify a segment/list ID to unsuppress all current members of a segment/list.

        Scopes: `subscriptions:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-suppression-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_profile_suppression_bulk_delete_job is not None:
            params["fields[profile-suppression-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_profile_suppression_bulk_delete_job
            )
        payload = _build_body(
            SuppressionDeleteJobCreateQuery,
            body,
            resource_type="profile-suppression-bulk-delete-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "list": ("list", "list", False),
                "segment": ("segment", "segment", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostBulkProfileSuppressionsRemoveJobResponse | _D | None",
            _to_response(
                PostBulkProfileSuppressionsRemoveJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_unsuppress_profiles,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-suppression-bulk-delete-jobs",
            summary="Bulk Unsuppress Profiles",
            description="Manually unsuppress profiles by email address or specify a segment/list ID to unsuppress all current members of a segment/list.\n\nThis only removes suppressions with reason USER_SUPPRESSED ; unsubscribed profiles and suppressed profiles with reason INVALID_EMAIL or HARD_BOUNCE remain unchanged. To learn more, see our guides on [email suppressions](https://help.klaviyo.com/hc/en-us/articles/115005246108#what-is-a-suppressed-profile-1) and collecting consent.\n\nEmail address per request limit: 100",
            scopes=("subscriptions:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    unsuppress_profiles = _deprecated_alias(
        "unsuppress_profiles", "bulk_unsuppress_profiles"
    )
    create_profile_suppression_bulk_delete_job = _deprecated_alias(
        "create_profile_suppression_bulk_delete_job", "bulk_unsuppress_profiles"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_or_update_profile(
        self,
        body: ProfileUpsertQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateOrUpdateProfileAttributes
        | ProfileUpsertQueryAttributes
        | None = None,
        meta: CreateOrUpdateProfileMeta | ProfileMeta | None = None,
        id: str | None = None,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostProfileResponse | _D | None:
        """Create or Update Profile.

        Given a set of profile attributes and optionally an ID, create or update a profile.

        Scopes: `profiles:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, `meta=` and `id=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-import"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        payload = _build_body(
            ProfileUpsertQuery,
            body,
            resource_type="profile",
            attributes=attributes,
            meta=meta,
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostProfileResponse | _D | None",
            _to_response(
                PostProfileResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_or_update_profile,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-import",
            summary="Create or Update Profile",
            description="Given a set of profile attributes and optionally an ID, create or update a profile.\n\nReturns 201 if a new profile was created, 200 if an existing profile was updated.\n\nUse the `additional-fields` parameter to include subscriptions and predictive analytics data in your response.\n\nNote that setting a field to `null` will clear out the field, whereas not including a field in your request will leave it unchanged.\n\nThe maximum allowed payload size is 100KB.",
            scopes=("profiles:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    create_profile_import = _deprecated_alias(
        "create_profile_import", "create_or_update_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_profile(
        self,
        body: ProfileCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateProfileAttributes
        | ProfileCreateQueryAttributes
        | None = None,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostProfileResponse | _D | None:
        """Create Profile.

        Create a new profile.

        Scopes: `profiles:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/profiles"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        payload = _build_body(
            ProfileCreateQuery,
            body,
            resource_type="profile",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostProfileResponse | _D | None",
            _to_response(
                PostProfileResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_profile,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profiles",
            summary="Create Profile",
            description="Create a new profile.\n\nUse the `additional-fields` parameter to include subscriptions and predictive analytics data in your response.\n\nThe maximum allowed payload size is 100KB.",
            scopes=("profiles:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def create_push_token(
        self,
        body: PushTokenCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreatePushTokenAttributes
        | PushTokenCreateQueryAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create or Update Push Token.

        Create or update a push token.

        Scopes: `profiles:write`, `push-tokens:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/push-tokens"
        payload = _build_body(
            PushTokenCreateQuery,
            body,
            resource_type="push-token",
            attributes=attributes,
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_push_token,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/push-tokens",
            summary="Create or Update Push Token",
            description="Create or update a push token.\n\nThis endpoint can be used to migrate push tokens from another platform to Klaviyo. Please use our mobile SDKs ([iOS](https://github.com/klaviyo/klaviyo-swift-sdk) and [Android](https://github.com/klaviyo/klaviyo-android-sdk)) to create push tokens from users' devices.\n\nThe maximum allowed payload size is 100KB.",
            scopes=("profiles:write", "push-tokens:write"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def delete_push_token(
        self,
        id: Annotated[str, Field(description="The value of the push token to delete")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Push Token.

        Delete a specific push token based on its ID.

        Scopes: `push-tokens:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/push-tokens/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_push_token,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/push-tokens/{id}",
            summary="Delete Push Token",
            description="Delete a specific push token based on its ID.",
            scopes=("push-tokens:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_import_profiles_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile_bulk_import_job: Annotated[
            list[_ProfileBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["lists"]] | None, Field(description="Include related lists.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileImportJobResponse | _D:
        """Get Bulk Import Profiles Job.

        Get a bulk profile import job with the given job ID.

        Scopes: `lists:read`, `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profile-bulk-import-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        if fields_profile_bulk_import_job is not None:
            params["fields[profile-bulk-import-job]"] = ",".join(
                str(_x) for _x in fields_profile_bulk_import_job
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileImportJobResponse | _D",
            _to_response(
                GetProfileImportJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_import_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs/{job_id}",
            summary="Get Bulk Import Profiles Job",
            description="Get a bulk profile import job with the given job ID.",
            scopes=("lists:read", "profiles:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_bulk_profile_import_job = _deprecated_alias(
        "get_bulk_profile_import_job", "get_bulk_import_profiles_job"
    )
    get_profile_bulk_import_job = _deprecated_alias(
        "get_profile_bulk_import_job", "get_bulk_import_profiles_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_import_profiles_jobs(
        self,
        *,
        fields_profile_bulk_import_job: Annotated[
            list[_ProfileBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `any`, `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileImportJobResponseCollection | _D:
        """Get Bulk Import Profiles Jobs.

        Get all bulk profile import jobs.

        Scopes: `lists:read`, `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/profile-bulk-import-jobs"
        params: dict[str, Any] = {}
        if fields_profile_bulk_import_job is not None:
            params["fields[profile-bulk-import-job]"] = ",".join(
                str(_x) for _x in fields_profile_bulk_import_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileImportJobResponseCollection | _D",
            _to_response(
                GetProfileImportJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_import_profiles_jobs(
        self,
        *,
        fields_profile_bulk_import_job: Annotated[
            list[_ProfileBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `any`, `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetProfileImportJobResponseCollection | _D]:
        """Iterate every page of `/api/profile-bulk-import-jobs`, calling `get_bulk_import_profiles_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_import_profiles_jobs(
                fields_profile_bulk_import_job=fields_profile_bulk_import_job,
                filter=filter,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_import_profiles_jobs_items(
        self,
        *,
        fields_profile_bulk_import_job: Annotated[
            list[_ProfileBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `any`, `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileImportJobResponseResource | _D]:
        """Iterate every resource of `/api/profile-bulk-import-jobs`, across pages: the
        items of each page `iter_bulk_import_profiles_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_import_profiles_jobs`).
        """
        async for page in self.iter_bulk_import_profiles_jobs(
            fields_profile_bulk_import_job=fields_profile_bulk_import_job,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_import_profiles_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs",
            summary="Get Bulk Import Profiles Jobs",
            description="Get all bulk profile import jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("lists:read", "profiles:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "status": {
                    "operators": ["any", "equals"],
                    "enum": ["queued", "processing", "complete"],
                }
            },
        ),
    )

    get_bulk_profile_import_jobs = _deprecated_alias(
        "get_bulk_profile_import_jobs", "get_bulk_import_profiles_jobs"
    )
    get_profile_bulk_import_jobs = _deprecated_alias(
        "get_profile_bulk_import_jobs", "get_bulk_import_profiles_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_suppress_profiles_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_profile_suppression_bulk_create_job: Annotated[
            list[_ProfileSuppressionBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBulkProfileSuppressionsCreateJobResponse | _D:
        """Get Bulk Suppress Profiles Job.

        Get the bulk suppress profiles job with the given job ID.

        Scopes: `subscriptions:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/profile-suppression-bulk-create-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_profile_suppression_bulk_create_job is not None:
            params["fields[profile-suppression-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_profile_suppression_bulk_create_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBulkProfileSuppressionsCreateJobResponse | _D",
            _to_response(
                GetBulkProfileSuppressionsCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_suppress_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-suppression-bulk-create-jobs/{job_id}",
            summary="Get Bulk Suppress Profiles Job",
            description="Get the bulk suppress profiles job with the given job ID.",
            scopes=("subscriptions:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_profile_suppression_bulk_create_job = _deprecated_alias(
        "get_profile_suppression_bulk_create_job", "get_bulk_suppress_profiles_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_suppress_profiles_jobs(
        self,
        *,
        fields_profile_suppression_bulk_create_job: Annotated[
            list[_ProfileSuppressionBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`) `list_id`: `equals` (string) `segment_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBulkProfileSuppressionsCreateJobResponseCollection | _D:
        """Get Bulk Suppress Profiles Jobs.

        Get the status of all bulk profile suppression jobs.

        Scopes: `subscriptions:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/profile-suppression-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_profile_suppression_bulk_create_job is not None:
            params["fields[profile-suppression-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_profile_suppression_bulk_create_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBulkProfileSuppressionsCreateJobResponseCollection | _D",
            _to_response(
                GetBulkProfileSuppressionsCreateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_suppress_profiles_jobs(
        self,
        *,
        fields_profile_suppression_bulk_create_job: Annotated[
            list[_ProfileSuppressionBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`) `list_id`: `equals` (string) `segment_id`: `equals` (string)"
            ),
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetBulkProfileSuppressionsCreateJobResponseCollection | _D]:
        """Iterate every page of `/api/profile-suppression-bulk-create-jobs`, calling `get_bulk_suppress_profiles_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_suppress_profiles_jobs(
                fields_profile_suppression_bulk_create_job=fields_profile_suppression_bulk_create_job,
                filter=filter,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_suppress_profiles_jobs_items(
        self,
        *,
        fields_profile_suppression_bulk_create_job: Annotated[
            list[_ProfileSuppressionBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`) `list_id`: `equals` (string) `segment_id`: `equals` (string)"
            ),
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[BulkProfileSuppressionsCreateJobResponseResource | _D]:
        """Iterate every resource of `/api/profile-suppression-bulk-create-jobs`, across pages: the
        items of each page `iter_bulk_suppress_profiles_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_suppress_profiles_jobs`).
        """
        async for page in self.iter_bulk_suppress_profiles_jobs(
            fields_profile_suppression_bulk_create_job=fields_profile_suppression_bulk_create_job,
            filter=filter,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_suppress_profiles_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-suppression-bulk-create-jobs",
            summary="Get Bulk Suppress Profiles Jobs",
            description="Get the status of all bulk profile suppression jobs.",
            scopes=("subscriptions:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                },
                "list_id": {"operators": ["equals"]},
                "segment_id": {"operators": ["equals"]},
            },
        ),
    )

    get_profile_suppression_bulk_create_jobs = _deprecated_alias(
        "get_profile_suppression_bulk_create_jobs", "get_bulk_suppress_profiles_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_unsuppress_profiles_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_profile_suppression_bulk_delete_job: Annotated[
            list[_ProfileSuppressionBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBulkProfileSuppressionsRemoveJobResponse | _D:
        """Get Bulk Unsuppress Profiles Job.

        Get the bulk unsuppress profiles job with the given job ID.

        Scopes: `subscriptions:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/profile-suppression-bulk-delete-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_profile_suppression_bulk_delete_job is not None:
            params["fields[profile-suppression-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_profile_suppression_bulk_delete_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBulkProfileSuppressionsRemoveJobResponse | _D",
            _to_response(
                GetBulkProfileSuppressionsRemoveJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_unsuppress_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-suppression-bulk-delete-jobs/{job_id}",
            summary="Get Bulk Unsuppress Profiles Job",
            description="Get the bulk unsuppress profiles job with the given job ID.",
            scopes=("subscriptions:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_profile_suppression_bulk_delete_job = _deprecated_alias(
        "get_profile_suppression_bulk_delete_job", "get_bulk_unsuppress_profiles_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_unsuppress_profiles_jobs(
        self,
        *,
        fields_profile_suppression_bulk_delete_job: Annotated[
            list[_ProfileSuppressionBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`) `list_id`: `equals` (string) `segment_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBulkProfileSuppressionsRemoveJobResponseCollection | _D:
        """Get Bulk Unsuppress Profiles Jobs.

        Get all bulk unsuppress profiles jobs.

        Scopes: `subscriptions:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/profile-suppression-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_profile_suppression_bulk_delete_job is not None:
            params["fields[profile-suppression-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_profile_suppression_bulk_delete_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBulkProfileSuppressionsRemoveJobResponseCollection | _D",
            _to_response(
                GetBulkProfileSuppressionsRemoveJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_unsuppress_profiles_jobs(
        self,
        *,
        fields_profile_suppression_bulk_delete_job: Annotated[
            list[_ProfileSuppressionBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`) `list_id`: `equals` (string) `segment_id`: `equals` (string)"
            ),
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetBulkProfileSuppressionsRemoveJobResponseCollection | _D]:
        """Iterate every page of `/api/profile-suppression-bulk-delete-jobs`, calling `get_bulk_unsuppress_profiles_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_unsuppress_profiles_jobs(
                fields_profile_suppression_bulk_delete_job=fields_profile_suppression_bulk_delete_job,
                filter=filter,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_unsuppress_profiles_jobs_items(
        self,
        *,
        fields_profile_suppression_bulk_delete_job: Annotated[
            list[_ProfileSuppressionBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`) `list_id`: `equals` (string) `segment_id`: `equals` (string)"
            ),
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[BulkProfileSuppressionsRemoveJobResponseResource | _D]:
        """Iterate every resource of `/api/profile-suppression-bulk-delete-jobs`, across pages: the
        items of each page `iter_bulk_unsuppress_profiles_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_unsuppress_profiles_jobs`).
        """
        async for page in self.iter_bulk_unsuppress_profiles_jobs(
            fields_profile_suppression_bulk_delete_job=fields_profile_suppression_bulk_delete_job,
            filter=filter,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_unsuppress_profiles_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-suppression-bulk-delete-jobs",
            summary="Get Bulk Unsuppress Profiles Jobs",
            description="Get all bulk unsuppress profiles jobs.",
            scopes=("subscriptions:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                },
                "list_id": {"operators": ["equals"]},
                "segment_id": {"operators": ["equals"]},
            },
        ),
    )

    get_profile_suppression_bulk_delete_jobs = _deprecated_alias(
        "get_profile_suppression_bulk_delete_jobs", "get_bulk_unsuppress_profiles_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_conversation_for_profile(
        self,
        id: str,
        *,
        fields_conversation: Annotated[
            list[_ConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetConversationResponse | _D | None:
        """Get Conversation for Profile.

        Get the conversation for a profile with the given profile ID.

        Scopes: `conversations:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/conversation"
        params: dict[str, Any] = {}
        if fields_conversation is not None:
            params["fields[conversation]"] = ",".join(
                str(_x) for _x in fields_conversation
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetConversationResponse | _D | None",
            _to_response(
                GetConversationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_conversation_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/conversation",
            summary="Get Conversation for Profile",
            description="Get the conversation for a profile with the given profile ID.",
            scopes=("conversations:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_conversation = _deprecated_alias(
        "get_profile_conversation", "get_conversation_for_profile"
    )

    async def get_conversation_id_for_profile(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfileConversationRelationshipResponse | _D | None:
        """Get Conversation ID for Profile.

        Get the conversation relationship for a profile with the given profile ID.

        Scopes: `conversations:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/relationships/conversation"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetProfileConversationRelationshipResponse | _D | None",
            _to_response(
                GetProfileConversationRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_conversation_id_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/relationships/conversation",
            summary="Get Conversation ID for Profile",
            description="Get the conversation relationship for a profile with the given profile ID.",
            scopes=("conversations:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_relationships_conversation = _deprecated_alias(
        "get_profile_relationships_conversation", "get_conversation_id_for_profile"
    )

    async def get_conversation_ids_for_profile(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfileConversationsRelationshipsResponseCollection | _D:
        """Get Conversation IDs for Profile.

        Get the IDs of all conversations for a profile across all channels.

        Scopes: `conversations:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/relationships/conversations"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetProfileConversationsRelationshipsResponseCollection | _D",
            _to_response(
                GetProfileConversationsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_conversation_ids_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/relationships/conversations",
            summary="Get Conversation IDs for Profile",
            description="Get the IDs of all conversations for a profile across all channels.",
            scopes=("conversations:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_relationships_conversations = _deprecated_alias(
        "get_profile_relationships_conversations", "get_conversation_ids_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_conversations_for_profile(
        self,
        id: str,
        *,
        fields_conversation: Annotated[
            list[_ConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetConversationResponseCollection | _D:
        """Get Conversations for Profile.

        Get all conversations for a profile with the given profile ID.

        Scopes: `conversations:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/conversations"
        params: dict[str, Any] = {}
        if fields_conversation is not None:
            params["fields[conversation]"] = ",".join(
                str(_x) for _x in fields_conversation
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetConversationResponseCollection | _D",
            _to_response(
                GetConversationResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_conversations_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/conversations",
            summary="Get Conversations for Profile",
            description="Get all conversations for a profile with the given profile ID.",
            scopes=("conversations:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_conversations = _deprecated_alias(
        "get_profile_conversations", "get_conversations_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_errors_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        fields_import_error: Annotated[
            list[
                Literal[
                    "code",
                    "detail",
                    "id",
                    "original_payload",
                    "source",
                    "source.pointer",
                    "title",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetImportErrorResponseCollection | _D:
        """Get Errors for Bulk Import Profiles Job.

        Get import errors for the bulk profile import job with the given ID.

        Scopes: `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profile-bulk-import-jobs/{_path_segment(id)}/import-errors"
        params: dict[str, Any] = {}
        if fields_import_error is not None:
            params["fields[import-error]"] = ",".join(
                str(_x) for _x in fields_import_error
            )
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetImportErrorResponseCollection | _D",
            _to_response(
                GetImportErrorResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_errors_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        fields_import_error: Annotated[
            list[
                Literal[
                    "code",
                    "detail",
                    "id",
                    "original_payload",
                    "source",
                    "source.pointer",
                    "title",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetImportErrorResponseCollection | _D]:
        """Iterate every page of `/api/profile-bulk-import-jobs/{id}/import-errors`, calling `get_errors_for_bulk_import_profiles_job`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_errors_for_bulk_import_profiles_job(
                id=id,
                fields_import_error=fields_import_error,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_errors_for_bulk_import_profiles_job_items(
        self,
        id: str,
        *,
        fields_import_error: Annotated[
            list[
                Literal[
                    "code",
                    "detail",
                    "id",
                    "original_payload",
                    "source",
                    "source.pointer",
                    "title",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ImportErrorResponseResource | _D]:
        """Iterate every resource of `/api/profile-bulk-import-jobs/{id}/import-errors`, across pages: the
        items of each page `iter_errors_for_bulk_import_profiles_job` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_errors_for_bulk_import_profiles_job`).
        """
        async for page in self.iter_errors_for_bulk_import_profiles_job(
            id=id,
            fields_import_error=fields_import_error,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_errors_for_bulk_import_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs/{id}/import-errors",
            summary="Get Errors for Bulk Import Profiles Job",
            description="Get import errors for the bulk profile import job with the given ID.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_bulk_profile_import_job_import_errors = _deprecated_alias(
        "get_bulk_profile_import_job_import_errors",
        "get_errors_for_bulk_import_profiles_job",
    )
    get_import_errors_for_profile_bulk_import_job = _deprecated_alias(
        "get_import_errors_for_profile_bulk_import_job",
        "get_errors_for_bulk_import_profiles_job",
    )
    get_profile_bulk_import_job_import_errors = _deprecated_alias(
        "get_profile_bulk_import_job_import_errors",
        "get_errors_for_bulk_import_profiles_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_list_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetListResponseCollection | _D:
        """Get List for Bulk Import Profiles Job.

        Get list for the bulk profile import job with the given ID.

        Scopes: `lists:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profile-bulk-import-jobs/{_path_segment(id)}/lists"
        params: dict[str, Any] = {}
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetListResponseCollection | _D",
            _to_response(
                GetListResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_list_for_bulk_import_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs/{id}/lists",
            summary="Get List for Bulk Import Profiles Job",
            description="Get list for the bulk profile import job with the given ID.",
            scopes=("lists:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_bulk_profile_import_job_lists = _deprecated_alias(
        "get_bulk_profile_import_job_lists", "get_list_for_bulk_import_profiles_job"
    )
    get_lists_for_profile_bulk_import_job = _deprecated_alias(
        "get_lists_for_profile_bulk_import_job", "get_list_for_bulk_import_profiles_job"
    )
    get_profile_bulk_import_job_lists = _deprecated_alias(
        "get_profile_bulk_import_job_lists", "get_list_for_bulk_import_profiles_job"
    )

    async def get_list_ids_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfileBulkImportJobListsRelationshipsResponseCollection | _D:
        """Get List IDs for Bulk Import Profiles Job.

        Get list relationship for the bulk profile import job with the given ID.

        Scopes: `lists:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profile-bulk-import-jobs/{_path_segment(id)}/relationships/lists"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetProfileBulkImportJobListsRelationshipsResponseCollection | _D",
            _to_response(
                GetProfileBulkImportJobListsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_list_ids_for_bulk_import_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs/{id}/relationships/lists",
            summary="Get List IDs for Bulk Import Profiles Job",
            description="Get list relationship for the bulk profile import job with the given ID.",
            scopes=("lists:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_bulk_profile_import_job_relationships_lists = _deprecated_alias(
        "get_bulk_profile_import_job_relationships_lists",
        "get_list_ids_for_bulk_import_profiles_job",
    )
    get_list_ids_for_profile_bulk_import_job = _deprecated_alias(
        "get_list_ids_for_profile_bulk_import_job",
        "get_list_ids_for_bulk_import_profiles_job",
    )
    get_profile_bulk_import_job_relationships_lists = _deprecated_alias(
        "get_profile_bulk_import_job_relationships_lists",
        "get_list_ids_for_bulk_import_profiles_job",
    )

    async def get_list_ids_for_profile(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfileListsRelationshipsResponseCollection | _D | None:
        """Get List IDs for Profile.

        Get list memberships for a profile with the given profile ID.

        Scopes: `lists:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/relationships/lists"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetProfileListsRelationshipsResponseCollection | _D | None",
            _to_response(
                GetProfileListsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_list_ids_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/relationships/lists",
            summary="Get List IDs for Profile",
            description="Get list memberships for a profile with the given profile ID.",
            scopes=("lists:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_relationships_lists = _deprecated_alias(
        "get_profile_relationships_lists", "get_list_ids_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_lists_for_profile(
        self,
        id: str,
        *,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetListResponseCollection | _D:
        """Get Lists for Profile.

        Get list memberships for a profile with the given profile ID.

        Scopes: `lists:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/lists"
        params: dict[str, Any] = {}
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetListResponseCollection | _D",
            _to_response(
                GetListResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_lists_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/lists",
            summary="Get Lists for Profile",
            description="Get list memberships for a profile with the given profile ID.",
            scopes=("lists:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_lists = _deprecated_alias("get_profile_lists", "get_lists_for_profile")

    @requires_dict_responses_for_sparse_fields
    async def get_profile(
        self,
        id: str,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_conversation: Annotated[
            list[_ConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["conversations", "lists", "push-tokens", "segments"]] | None,
            Field(
                description="Include related conversations, lists, push-tokens, or segments."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileResponsePluralConversations | _D:
        """Get Profile.

        Get the profile with the given profile ID.

        Scopes: `profiles:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/profiles/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_conversation is not None:
            params["fields[conversation]"] = ",".join(
                str(_x) for _x in fields_conversation
            )
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if fields_push_token is not None:
            params["fields[push-token]"] = ",".join(str(_x) for _x in fields_push_token)
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileResponsePluralConversations | _D",
            _to_response(
                GetProfileResponsePluralConversations,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}",
            summary="Get Profile",
            description="Get the profile with the given profile ID.\n\nUse the `additional-fields` parameter to include subscriptions and predictive analytics data in your response.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profile_for_push_token(
        self,
        id: Annotated[str, Field(description="The value of the push token")],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileResponse | _D | None:
        """Get Profile for Push Token.

        Return the profile associated with the given push token.

        Scopes: `profiles:read`, `push-tokens:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/push-tokens/{_path_segment(id)}/profile"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileResponse | _D | None",
            _to_response(
                GetProfileResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_profile_for_push_token,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/push-tokens/{id}/profile",
            summary="Get Profile for Push Token",
            description="Return the profile associated with the given push token.",
            scopes=("profiles:read", "push-tokens:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_push_token_profile = _deprecated_alias(
        "get_push_token_profile", "get_profile_for_push_token"
    )

    async def get_profile_id_for_push_token(
        self,
        id: Annotated[str, Field(description="The value of the push token")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetPushTokenProfileRelationshipResponse | _D | None:
        """Get Profile ID for Push Token.

        Return the ID of the profile associated with the given push token.

        Scopes: `profiles:read`, `push-tokens:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/push-tokens/{_path_segment(id)}/relationships/profile"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetPushTokenProfileRelationshipResponse | _D | None",
            _to_response(
                GetPushTokenProfileRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_profile_id_for_push_token,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/push-tokens/{id}/relationships/profile",
            summary="Get Profile ID for Push Token",
            description="Return the ID of the profile associated with the given push token.",
            scopes=("profiles:read", "push-tokens:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_push_token_relationships_profile = _deprecated_alias(
        "get_push_token_relationships_profile", "get_profile_id_for_push_token"
    )

    async def get_profile_ids_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileBulkImportJobProfilesRelationshipsResponseCollection | _D:
        """Get Profile IDs for Bulk Import Profiles Job.

        Get profile relationships for the bulk profile import job with the given ID.

        Scopes: `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = (
            f"/api/profile-bulk-import-jobs/{_path_segment(id)}/relationships/profiles"
        )
        params: dict[str, Any] = {}
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileBulkImportJobProfilesRelationshipsResponseCollection | _D",
            _to_response(
                GetProfileBulkImportJobProfilesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profile_ids_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[
        GetProfileBulkImportJobProfilesRelationshipsResponseCollection | _D
    ]:
        """Iterate every page of `/api/profile-bulk-import-jobs/{id}/relationships/profiles`, calling `get_profile_ids_for_bulk_import_profiles_job`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profile_ids_for_bulk_import_profiles_job(
                id=id,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_profile_ids_for_bulk_import_profiles_job_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileResourceIdentifier | _D]:
        """Iterate every resource of `/api/profile-bulk-import-jobs/{id}/relationships/profiles`, across pages: the
        items of each page `iter_profile_ids_for_bulk_import_profiles_job` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profile_ids_for_bulk_import_profiles_job`).
        """
        async for page in self.iter_profile_ids_for_bulk_import_profiles_job(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profile_ids_for_bulk_import_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs/{id}/relationships/profiles",
            summary="Get Profile IDs for Bulk Import Profiles Job",
            description="Get profile relationships for the bulk profile import job with the given ID.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_bulk_profile_import_job_relationships_profiles = _deprecated_alias(
        "get_bulk_profile_import_job_relationships_profiles",
        "get_profile_ids_for_bulk_import_profiles_job",
    )
    get_profile_bulk_import_job_relationships_profiles = _deprecated_alias(
        "get_profile_bulk_import_job_relationships_profiles",
        "get_profile_ids_for_bulk_import_profiles_job",
    )
    get_profile_ids_for_profile_bulk_import_job = _deprecated_alias(
        "get_profile_ids_for_profile_bulk_import_job",
        "get_profile_ids_for_bulk_import_profiles_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profiles(
        self,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_conversation: Annotated[
            list[_ConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `external_id`: `any`, `equals` (string) `_kx`: `equals` (string) `created`: `greater-than`, `less-than` (date-time) `updated`: `greater-than`, `less-than` (date-time) `subscriptions.email.marketing.list_suppressions.reason`: `equals` (string) `subscriptions.email.marketing.list_suppressions.timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `subscriptions.email.marketing.list_suppressions.list_id`: `equals` (string) `subscriptions.email.marketing.suppression.reason`: `equals` (string) `subscriptions.email.marketing.suppression.timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["conversations", "push-tokens"]] | None,
            Field(description="Include related conversations or push-tokens."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "email",
                "-email",
                "id",
                "-id",
                "subscriptions.email.marketing.list_suppressions.timestamp",
                "-subscriptions.email.marketing.list_suppressions.timestamp",
                "subscriptions.email.marketing.suppression.timestamp",
                "-subscriptions.email.marketing.suppression.timestamp",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileResponsePluralConversationsCollection | _D:
        """Get Profiles.

        Get all profiles in an account.

        Scopes: `profiles:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/profiles"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_conversation is not None:
            params["fields[conversation]"] = ",".join(
                str(_x) for _x in fields_conversation
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if fields_push_token is not None:
            params["fields[push-token]"] = ",".join(str(_x) for _x in fields_push_token)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileResponsePluralConversationsCollection | _D",
            _to_response(
                GetProfileResponsePluralConversationsCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profiles(
        self,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_conversation: Annotated[
            list[_ConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `external_id`: `any`, `equals` (string) `_kx`: `equals` (string) `created`: `greater-than`, `less-than` (date-time) `updated`: `greater-than`, `less-than` (date-time) `subscriptions.email.marketing.list_suppressions.reason`: `equals` (string) `subscriptions.email.marketing.list_suppressions.timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `subscriptions.email.marketing.list_suppressions.list_id`: `equals` (string) `subscriptions.email.marketing.suppression.reason`: `equals` (string) `subscriptions.email.marketing.suppression.timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["conversations", "push-tokens"]] | None,
            Field(description="Include related conversations or push-tokens."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "email",
                "-email",
                "id",
                "-id",
                "subscriptions.email.marketing.list_suppressions.timestamp",
                "-subscriptions.email.marketing.list_suppressions.timestamp",
                "subscriptions.email.marketing.suppression.timestamp",
                "-subscriptions.email.marketing.suppression.timestamp",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetProfileResponsePluralConversationsCollection | _D]:
        """Iterate every page of `/api/profiles`, calling `get_profiles`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profiles(
                additional_fields_profile=additional_fields_profile,
                fields_conversation=fields_conversation,
                fields_profile=fields_profile,
                fields_push_token=fields_push_token,
                filter=filter,
                include=include,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_profiles_items(
        self,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_conversation: Annotated[
            list[_ConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `external_id`: `any`, `equals` (string) `_kx`: `equals` (string) `created`: `greater-than`, `less-than` (date-time) `updated`: `greater-than`, `less-than` (date-time) `subscriptions.email.marketing.list_suppressions.reason`: `equals` (string) `subscriptions.email.marketing.list_suppressions.timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `subscriptions.email.marketing.list_suppressions.list_id`: `equals` (string) `subscriptions.email.marketing.suppression.reason`: `equals` (string) `subscriptions.email.marketing.suppression.timestamp`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["conversations", "push-tokens"]] | None,
            Field(description="Include related conversations or push-tokens."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "email",
                "-email",
                "id",
                "-id",
                "subscriptions.email.marketing.list_suppressions.timestamp",
                "-subscriptions.email.marketing.list_suppressions.timestamp",
                "subscriptions.email.marketing.suppression.timestamp",
                "-subscriptions.email.marketing.suppression.timestamp",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetProfileResponsePluralConversationsCollectionItem | _D]:
        """Iterate every resource of `/api/profiles`, across pages: the
        items of each page `iter_profiles` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profiles`).
        """
        async for page in self.iter_profiles(
            additional_fields_profile=additional_fields_profile,
            fields_conversation=fields_conversation,
            fields_profile=fields_profile,
            fields_push_token=fields_push_token,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profiles,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles",
            summary="Get Profiles",
            description="Get all profiles in an account.\n\nProfiles can be sorted by the following fields in ascending and descending order: `id`, `created`, `updated`, `email`, `subscriptions.email.marketing.suppression.timestamp`, `subscriptions.email.marketing.list_suppressions.timestamp`\n\nUse the `additional-fields` parameter to include subscriptions and predictive analytics data in your response.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "email": {"operators": ["any", "equals"]},
                "phone_number": {"operators": ["any", "equals"]},
                "external_id": {"operators": ["any", "equals"]},
                "_kx": {"operators": ["equals"]},
                "created": {
                    "operators": ["greater-than", "less-than"],
                    "type": "datetime",
                },
                "updated": {
                    "operators": ["greater-than", "less-than"],
                    "type": "datetime",
                },
                "subscriptions.email.marketing.list_suppressions.reason": {
                    "operators": ["equals"]
                },
                "subscriptions.email.marketing.list_suppressions.timestamp": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "subscriptions.email.marketing.list_suppressions.list_id": {
                    "operators": ["equals"]
                },
                "subscriptions.email.marketing.suppression.reason": {
                    "operators": ["equals"]
                },
                "subscriptions.email.marketing.suppression.timestamp": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profiles_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetProfileResponseCollection | _D:
        """Get Profiles for Bulk Import Profiles Job.

        Get profiles for the bulk profile import job with the given ID.

        Scopes: `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profile-bulk-import-jobs/{_path_segment(id)}/profiles"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetProfileResponseCollection | _D",
            _to_response(
                GetProfileResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profiles_for_bulk_import_profiles_job(
        self,
        id: str,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetProfileResponseCollection | _D]:
        """Iterate every page of `/api/profile-bulk-import-jobs/{id}/profiles`, calling `get_profiles_for_bulk_import_profiles_job`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profiles_for_bulk_import_profiles_job(
                id=id,
                additional_fields_profile=additional_fields_profile,
                fields_profile=fields_profile,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_profiles_for_bulk_import_profiles_job_items(
        self,
        id: str,
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetProfileResponseCollectionItem | _D]:
        """Iterate every resource of `/api/profile-bulk-import-jobs/{id}/profiles`, across pages: the
        items of each page `iter_profiles_for_bulk_import_profiles_job` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profiles_for_bulk_import_profiles_job`).
        """
        async for page in self.iter_profiles_for_bulk_import_profiles_job(
            id=id,
            additional_fields_profile=additional_fields_profile,
            fields_profile=fields_profile,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profiles_for_bulk_import_profiles_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-bulk-import-jobs/{id}/profiles",
            summary="Get Profiles for Bulk Import Profiles Job",
            description="Get profiles for the bulk profile import job with the given ID.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_bulk_profile_import_job_profiles = _deprecated_alias(
        "get_bulk_profile_import_job_profiles",
        "get_profiles_for_bulk_import_profiles_job",
    )
    get_profile_bulk_import_job_profiles = _deprecated_alias(
        "get_profile_bulk_import_job_profiles",
        "get_profiles_for_bulk_import_profiles_job",
    )
    get_profiles_for_profile_bulk_import_job = _deprecated_alias(
        "get_profiles_for_profile_bulk_import_job",
        "get_profiles_for_bulk_import_profiles_job",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_push_token(
        self,
        id: Annotated[str, Field(description="The value of the push token")],
        *,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "id",
                    "image",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "properties",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["profile"]] | None,
            Field(description="Include related profile."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetPushTokenResponse | _D:
        """Get Push Token.

        Return a specific push token based on its ID.

        Scopes: `profiles:read`, `push-tokens:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/push-tokens/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if fields_push_token is not None:
            params["fields[push-token]"] = ",".join(str(_x) for _x in fields_push_token)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetPushTokenResponse | _D",
            _to_response(
                GetPushTokenResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_push_token,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/push-tokens/{id}",
            summary="Get Push Token",
            description="Return a specific push token based on its ID.",
            scopes=("profiles:read", "push-tokens:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_push_token_ids_for_profile(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfilePushTokensRelationshipsResponseCollection | _D:
        """Get Push Token IDs for Profile.

        Return the IDs of all push tokens associated with the given profile.

        Scopes: `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/relationships/push-tokens"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetProfilePushTokensRelationshipsResponseCollection | _D",
            _to_response(
                GetProfilePushTokensRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_push_token_ids_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/relationships/push-tokens",
            summary="Get Push Token IDs for Profile",
            description="Return the IDs of all push tokens associated with the given profile.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_profile_relationships_push_tokens = _deprecated_alias(
        "get_profile_relationships_push_tokens", "get_push_token_ids_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_push_tokens(
        self,
        *,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "id",
                    "image",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "properties",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `equals` (string) `profile.id`: `equals` (string) `enablement_status`: `equals` (allowed values: `'AUTHORIZED'`, `'UNAUTHORIZED'`, `'DENIED'`, `'PROVISIONAL'`, `'NOT_DETERMINED'`) `platform`: `equals` (allowed values: `'ios'`, `'android'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["profile"]] | None,
            Field(description="Include related profile."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetPushTokenResponseCollection | _D:
        """Get Push Tokens.

        Return push tokens associated with company.

        Scopes: `profiles:read`, `push-tokens:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/push-tokens"
        params: dict[str, Any] = {}
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        if fields_push_token is not None:
            params["fields[push-token]"] = ",".join(str(_x) for _x in fields_push_token)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetPushTokenResponseCollection | _D",
            _to_response(
                GetPushTokenResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_push_tokens(
        self,
        *,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "id",
                    "image",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "properties",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `equals` (string) `profile.id`: `equals` (string) `enablement_status`: `equals` (allowed values: `'AUTHORIZED'`, `'UNAUTHORIZED'`, `'DENIED'`, `'PROVISIONAL'`, `'NOT_DETERMINED'`) `platform`: `equals` (allowed values: `'ios'`, `'android'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["profile"]] | None,
            Field(description="Include related profile."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetPushTokenResponseCollection | _D]:
        """Iterate every page of `/api/push-tokens`, calling `get_push_tokens`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_push_tokens(
                fields_profile=fields_profile,
                fields_push_token=fields_push_token,
                filter=filter,
                include=include,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_push_tokens_items(
        self,
        *,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "id",
                    "image",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "properties",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `equals` (string) `profile.id`: `equals` (string) `enablement_status`: `equals` (allowed values: `'AUTHORIZED'`, `'UNAUTHORIZED'`, `'DENIED'`, `'PROVISIONAL'`, `'NOT_DETERMINED'`) `platform`: `equals` (allowed values: `'ios'`, `'android'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["profile"]] | None,
            Field(description="Include related profile."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[PushTokenResponseResource | _D]:
        """Iterate every resource of `/api/push-tokens`, across pages: the
        items of each page `iter_push_tokens` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_push_tokens`).
        """
        async for page in self.iter_push_tokens(
            fields_profile=fields_profile,
            fields_push_token=fields_push_token,
            filter=filter,
            include=include,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_push_tokens,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/push-tokens",
            summary="Get Push Tokens",
            description="Return push tokens associated with company.",
            scopes=("profiles:read", "push-tokens:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "id": {"operators": ["equals"]},
                "profile.id": {"operators": ["equals"]},
                "enablement_status": {
                    "operators": ["equals"],
                    "enum": [
                        "AUTHORIZED",
                        "UNAUTHORIZED",
                        "DENIED",
                        "PROVISIONAL",
                        "NOT_DETERMINED",
                    ],
                },
                "platform": {"operators": ["equals"], "enum": ["ios", "android"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_push_tokens_for_profile(
        self,
        id: str,
        *,
        fields_push_token: Annotated[
            list[_PushTokenFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetPushTokenResponseCollection | _D:
        """Get Push Tokens for Profile.

        Return all push tokens that belong to the given profile.

        Scopes: `profiles:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/push-tokens"
        params: dict[str, Any] = {}
        if fields_push_token is not None:
            params["fields[push-token]"] = ",".join(str(_x) for _x in fields_push_token)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetPushTokenResponseCollection | _D",
            _to_response(
                GetPushTokenResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_push_tokens_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/push-tokens",
            summary="Get Push Tokens for Profile",
            description="Return all push tokens that belong to the given profile.",
            scopes=("profiles:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_profile_push_tokens = _deprecated_alias(
        "get_profile_push_tokens", "get_push_tokens_for_profile"
    )

    async def get_segment_ids_for_profile(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetProfileSegmentsRelationshipsResponseCollection | _D:
        """Get Segment IDs for Profile.

        Get segment membership relationships for a profile with the given profile ID.

        Scopes: `profiles:read`, `segments:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/relationships/segments"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetProfileSegmentsRelationshipsResponseCollection | _D",
            _to_response(
                GetProfileSegmentsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_segment_ids_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/relationships/segments",
            summary="Get Segment IDs for Profile",
            description="Get segment membership relationships for a profile with the given profile ID.",
            scopes=("profiles:read", "segments:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_relationships_segments = _deprecated_alias(
        "get_profile_relationships_segments", "get_segment_ids_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_segments_for_profile(
        self,
        id: str,
        *,
        fields_segment: Annotated[
            list[_SegmentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSegmentResponseCollection | _D:
        """Get Segments for Profile.

        Get segment memberships for a profile with the given profile ID.

        Scopes: `profiles:read`, `segments:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profiles/{_path_segment(id)}/segments"
        params: dict[str, Any] = {}
        if fields_segment is not None:
            params["fields[segment]"] = ",".join(str(_x) for _x in fields_segment)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSegmentResponseCollection | _D",
            _to_response(
                GetSegmentResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_segments_for_profile,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profiles/{id}/segments",
            summary="Get Segments for Profile",
            description="Get segment memberships for a profile with the given profile ID.",
            scopes=("profiles:read", "segments:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_profile_segments = _deprecated_alias(
        "get_profile_segments", "get_segments_for_profile"
    )

    @requires_dict_responses_for_sparse_fields
    async def merge_profiles(
        self,
        body: ProfileMergeQuery | dict[str, Any] | None = None,
        *,
        relationships: MergeProfilesRelationships | None = None,
        id: str | None = None,
        fields_profile: Annotated[
            list[Literal["id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostProfileMergeResponse | _D | None:
        """Merge Profiles.

        Merge a given related profile into a profile with the given profile ID.

        Scopes: `profiles:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `relationships=` and `id=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-merge"
        params: dict[str, Any] = {}
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        payload = _build_body(
            ProfileMergeQuery,
            body,
            resource_type="profile-merge",
            relationships=relationships,
            relationship_spec={"profiles": ("profiles", "profile", True)},
            resource_id=id,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostProfileMergeResponse | _D | None",
            _to_response(
                PostProfileMergeResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        merge_profiles,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-merge",
            summary="Merge Profiles",
            description='Merge a given related profile into a profile with the given profile ID.\n\nThe profile provided under `relationships` (the "source" profile) will be merged into the profile provided by the ID in the base data object (the "destination" profile). This endpoint queues an asynchronous task which will merge data from the source profile into the destination profile, deleting the source profile in the process. This endpoint accepts only one source profile.\n\nTo learn more about how profile data is preserved or overwritten during a merge, please [visit our Help Center](https://help.klaviyo.com/hc/en-us/articles/115005073847#merge-2-profiles3).',
            scopes=("profiles:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_profile_merge = _deprecated_alias("create_profile_merge", "merge_profiles")

    @requires_dict_responses_for_sparse_fields
    async def update_profile(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this profile. Generated by Klaviyo."
            ),
        ],
        body: ProfilePartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateProfileAttributes
        | ProfilePartialUpdateQueryAttributes
        | None = None,
        meta: UpdateProfileMeta | ProfileMeta | None = None,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[_ProfileFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchProfileResponse | _D | None:
        """Update Profile.

        Update the profile with the given profile ID.

        Scopes: `profiles:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `meta=`, and the SDK builds the
        JSON:API document; or pass the whole document as `body=`. `data.id` comes
        from the `id` argument.
        """
        path = f"/api/profiles/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
        payload = _build_body(
            ProfilePartialUpdateQuery,
            body,
            resource_type="profile",
            path_id=id,
            attributes=attributes,
            meta=meta,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchProfileResponse | _D | None",
            _to_response(
                PatchProfileResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_profile,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/profiles/{id}",
            summary="Update Profile",
            description="Update the profile with the given profile ID.\n\nUse the `additional-fields` parameter to include subscriptions and predictive analytics data in your response.\n\nNote that setting a field to `null` will clear out the field, whereas not including a field in your request will leave it unchanged.\n\nThe maximum allowed payload size is 100KB.",
            scopes=("profiles:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )
