# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

NOTE: For more granular API-specific changes, please see our [API Changelog](https://developers.klaviyo.com/en/docs/changelog_)

## [26.0.0b4] - revision 2026-10-15
### Added

- Beta: A new `client.beta.Experiments` resource with these methods:
  - `get_experiment()`
  - `get_experiments()`
  - `iter_experiments()` iterates every page of `get_experiments()`.
  - `iter_experiments_items()` iterates every experiment across pages.
- Beta: `client.beta.Images` can list images:
  - `get_images()`
  - `iter_images()` iterates every page of `get_images()`.
  - `iter_images_items()` iterates every image across pages.
- Beta: Service ticket imports in `client.beta.Service` support attachments:
  - `ServiceTicketImportMessageRequest` has an `attachments` field.
  - `ServiceTicketBulkImportJobResponse` has `failed_attachments` and `pending_attachment_count` fields.

### Changed

- **Breaking (beta):** The customer agent response models in `client.beta.CustomerAgent` have new names. The old models are removed.
  - `create_customer_agent()`, `get_customer_agent()` and `update_customer_agent()` now return `CustomerAgentResponse20260415DataWrapper` instead of `CustomerAgentResponseDataWrapper`.
  - `get_customer_agents()` now returns `CustomerAgentResponse20260415DataListWrapper` instead of `CustomerAgentResponseDataListWrapper`.
  - `CustomerAgentResponse`, `CustomerAgentResponseData`, `CustomerAgentResponseDataWrapper` and `CustomerAgentResponseDataListWrapper` are removed. If you import these models or use them in type annotations or `isinstance` checks, switch to the new types.
- **Breaking (beta):** The request models for `client.beta.CustomerAgent.update_customer_agent()` have new names. The old models are removed.
  - `attributes` now takes `CustomerAgentUpdateRequest20260415Request` or `UpdateCustomerAgentAttributes`. It no longer takes `CustomerAgentUpdateRequestRequest`.
  - `body` now takes `CustomerAgentUpdateRequest20260415RequestDataWrapper` or a dict. It no longer takes `CustomerAgentUpdateRequestRequestDataWrapper`.
  - `CustomerAgentUpdateRequestRequest`, `CustomerAgentUpdateRequestRequestData` and `CustomerAgentUpdateRequestRequestDataWrapper` are removed. If you build update requests with these models, switch to the new types.

## [26.0.0b3] - revision 2026-10-15
### Added

- A `data_sharing_and_selling` field on subscription models:
  - Events: `Subscriptions`
  - Lists: `Subscriptions`
  - Profiles: `Subscriptions`, `SubscriptionChannels` and `UnsubscriptionChannels`
  - Segments: `Subscriptions`
- Beta: `ApplicationUpdateRequestRequest` in `client.beta.Applications` has new fields: `articles`, `developed_by`, `features`, `installation_link`, `preferences_link`, `privacy_policy_link`, `short_description`, `support_link` and `website_link`.
- Beta: Service tickets in `client.beta.Service` have a `tags` relationship. It is on `ServiceTicketResponseRelationships` and `ServiceTicketUpdateRequestRequestRelationships`.

### Changed

- **Breaking:** `timeframe_filter` on `SegmentsProfileMetricCondition` no longer accepts `RelativeAnniversaryDateFilter`.
  - If you build a profile metric condition with a `RelativeAnniversaryDateFilter`, switch to one of the remaining types: `AlltimeDateFilter`, `AlltimeUntilNowDateFilter`, `RelativeDateOperatorBaseRelativeDateFilter`, `RelativeDateRangeFilter`, `StaticDateFilter` or `StaticDateRangeFilter`.
  - If your code checks for `RelativeAnniversaryDateFilter` when it reads this field, remove that check.

## [26.0.0b2] - revision 2026-10-15
### Changed

- **Breaking (beta):** The agent knowledge methods on `client.beta.CustomerAgent` have new names. The old methods are removed, so switch to the new ones:
  - `create_agent_knowledge()` → `create_agent_knowledge_item()`
  - `get_agent_knowledge()` → `get_agent_knowledge_item()`
  - `update_agent_knowledge()` → `update_agent_knowledge_item()`
  - `delete_agent_knowledge()` → `delete_agent_knowledge_item()`
  - The `CreateAgentKnowledgeAttributes`, `CreateAgentKnowledgeRelationships` and `UpdateAgentKnowledgeAttributes` parameter types are removed.
- **Breaking (beta):** The agent knowledge resource type is now `agent-knowledge-item` instead of `agent-knowledge`.
  - If you send a full request document with `body=` to create or update agent knowledge, set `type` to `agent-knowledge-item`.
  - `AgentKnowledgeResourceIdentifier` and `AgentKnowledgeResourceName` are removed. The `parent` relationship on agent knowledge requests and responses now uses `AgentKnowledgeItemResourceIdentifier`.
- **Breaking (beta):** The `fields_agent_knowledge` parameter is removed from these `client.beta.CustomerAgent` methods. Remove it from your calls:
  - `create_agent_knowledge_file()`
  - `list_agent_knowledge()`
  - `iter_list_agent_knowledge()`
  - `iter_list_agent_knowledge_items()`
- **Breaking (beta):** On agent tools, `created` and `updated` have moved from `details` to the top level of the tool.
  - Read `created` and `updated` from the `AgentToolResponse` object. They are no longer on `AgentToolCustomReadDetails`.
  - In `fields_agent_tool`, replace `details.created` and `details.updated` with `created` and `updated`. This affects these `client.beta.CustomerAgent` methods:
    - `get_agent_tool()`
    - `get_agent_tools()`
    - `iter_agent_tools()`
    - `iter_agent_tools_items()`
    - `create_agent_tool()`
    - `update_agent_tool()`
    - `get_tools_for_agent_secret()`
    - `iter_tools_for_agent_secret()`
    - `iter_tools_for_agent_secret_items()`

## [26.0.0b1] - revision 2026-10-15
### Added

- A new SDK, with `KlaviyoClient` (sync) and `AsyncKlaviyoClient` (async), alongside the existing `KlaviyoAPI`. See the README to get started, and [MIGRATING.md](MIGRATING.md) to move existing code over at your own pace.
  - Typed parameters and response models for every endpoint. The package ships its type hints (`py.typed`).
  - Shorter request bodies: pass `attributes=`, `relationships=` or `ids=` instead of the whole JSON:API document. The SDK fills in `type` and the ID. `body=` still takes the whole document.
  - Pagination helpers, such as `iter_profiles()` (pages) and `iter_profiles_items()` (items).
  - Response fields the SDK doesn't know yet are kept on the response object instead of raising an error.
  - Beta APIs under `client.beta`, which warn with `KlaviyoBetaWarning`.
  - `FilterBuilder`, available as `from klaviyo_api import FilterBuilder`.
  - `inline_includes=True`, which puts included resources in place on each relationship.
  - `raw_request()` for endpoints the SDK doesn't have yet, and `dict_responses=True` for plain dicts.
  - Per-call options with `request_options=`, and per-block overrides with `client.options()`.
  - Errors as exceptions for each kind of failure, such as `NotFoundError` and `RateLimitError`, with the API's `errors` list.
  - Retries with backoff for rate limits and server errors, honoring `Retry-After`.

### Changed

- Requires Python 3.11 or later. On Python 3.7–3.10, pip keeps installing 25.x.
- `KlaviyoAPI`, `openapi_client` and the rest of the 25.0.0 SDK are now bundled unchanged, so existing code keeps working. They always call revision `2026-10-15`.
- `KlaviyoAPI` and `openapi_client` are deprecated: getting them from `klaviyo_api` warns with `KlaviyoDeprecationWarning`. They will be removed in a major release before October 2028, when revision `2026-10-15` retires. [MIGRATING.md](MIGRATING.md) explains how to move to `KlaviyoClient`, and how to silence the warning until then.
- New dependencies: `httpx`, `pydantic` 2.5.2 or later, and `typing_extensions`. `aenum` and `setuptools` are no longer required.
- The `User-Agent` header now names the client: `(sync)`, `(async)` or `(legacy)`.

## [25.0.0] - revision 2026-10-15
### Added
- Brands API
  - Create, read, update and delete brand logos, colors, buttons and social groups, e.g. `client.Brands.create_brand_logo()`, `client.Brands.get_brand_color()`, `client.Brands.update_brand_button()`, `client.Brands.delete_brand_social_group()`.
  - Read and update brand voice with `client.Brands.get_brand_voice()` and `client.Brands.update_brand_voice()`.
  - Read and update brand email defaults with `client.Brands.get_brand_email_defaults()`, `client.Brands.get_brand_email_default()` and `client.Brands.update_brand_email_default()`.
  - Requires the `brands:read` and `brands:write` scopes.
- Text Messaging API
  - Create and retrieve senders with `client.TextMessaging.create_text_messaging_sender()`, `client.TextMessaging.get_text_messaging_senders()` and `client.TextMessaging.get_text_messaging_sender()`.
  - Track and resubmit sender registrations with `client.TextMessaging.get_text_messaging_sender_registration()` and `client.TextMessaging.create_text_messaging_sender_registration()`.
  - Create and retrieve your account's text messaging configuration with `client.TextMessaging.create_text_messaging_configuration()` and `client.TextMessaging.get_text_messaging_configuration()`.
  - Requires the `sender-config:read` and `sender-config:write` scopes.
  - For more information, see our [Text Messaging API overview](https://developers.klaviyo.com/en/reference/text_messaging_api_overview).
- Templates API
  - New send test email endpoint `client.Templates.create_template_preview_send_job()` sends a test email of a template to one or more recipients. Requires the `templates:write` scope.
- Billing Usage API
  - Read your account's current-period metered usage against plan caps with `client.BillingUsage.list_billing_usage()` and `client.BillingUsage.get_billing_usage()`. Requires the `usage:read` scope.
- Translations API
  - List, retrieve, create, update and delete translations with `client.Translations.get_translations()`, `client.Translations.get_translation()`, `client.Translations.create_translation()`, `client.Translations.update_translation()` and `client.Translations.delete_translation()`.
  - New relationship endpoints retrieve the campaign variation, flow message, email template or template universal content associated with a translation.
- Forms API
  - New update form endpoint `client.Forms.update_form()`.
  - New publish and unpublish endpoints `client.Forms.publish_form()` and `client.Forms.unpublish_form()`.
- Flows API
  - New create flow action endpoint `client.Flows.create_flow_action()`. Place the new action after an existing action, before an existing action, or as the first action in a flow that has none. Requires the `flows:write` scope.
- Universal Content API
  - New clone endpoint `client.Templates.clone_universal_content()`. Requires the `templates:write` scope.
- Campaigns API
  - The campaign audience, campaign variation and campaign scheduling endpoints are now generally available, including scheduling one message or all messages in a campaign.
  - `client.Campaigns.create_campaign()` now accepts a partial structure. Send a campaign with only some of its audiences, messages and variations and add the rest with the individual endpoints, or still send the full structure in one request.
### Changed
- **Breaking:** Campaigns API now uses the omnichannel model
  - Affects `get_campaigns()`, `get_campaign()`, `create_campaign()`, `update_campaign()`, `create_campaign_clone()`, and the campaign message endpoints including `get_campaign_message()` and `update_campaign_message()`. Request and response shapes have been replaced.
  - A campaign is now a container with defaults for send timezone, send strategy and exit conditions. It has one or more audiences, and each audience has one or more messages.
  - A campaign no longer has a channel, and `get_campaigns()` no longer requires a channel filter.
  - Each message belongs to one audience and sends on one channel. Each message has one variation, which holds the channel-specific content. A/B tests are not supported.
  - The relationship from a campaign message to its campaign now returns the omnichannel campaign.
  - If you used the omnichannel beta, request and response shapes are unchanged. The `include=campaign` parameter on the campaign message endpoints is fixed.
  - For more information, see our [Campaigns API overview](https://developers.klaviyo.com/en/reference/campaigns_api_overview).
- **Breaking:** Universal Content blocks and sections have a new `display_options` shape
  - Universal content now supports all block types and sections, where only seven block types were supported before.
  - If you read or write `display_options` through `get_all_universal_content()`, `get_universal_content()`, `create_universal_content()`, `update_universal_content()` or `delete_universal_content()`, update your code.
  - For more information, see our [Universal Content API overview](https://developers.klaviyo.com/en/reference/universal_content_api_overview).

## [24.0.0] - revision 2026-07-15
### Added
  - Custom Objects API
    - Full CRUD support across four groups of endpoints:
      - Object Types: `create_object_type`, `get_object_type`, `get_object_types`, `delete_object_type`.
      - Object Schemas: `create_object_schema`, `get_object_schema`, `update_object_schema`, plus schema versions via `get_current_schema_for_object_type`, `get_draft_schema_for_object_type`, and `get_schema_versions_for_object_type`.
      - Source Mappings: `get_source_mapping`, `update_source_mapping`, `get_source_mapping_for_object_schema`, and `get_source_mapping_id_for_object_schema`.
      - Object Records: `get_object_record`, `get_records_for_object_type`, `get_record_ids_for_object_type`, and `bulk_delete_object_records`.
  - Conversations API
    - Added support for creating conversation messages with `create_conversation_message`.
  - Client API
    - Added `get_client_ip_allowlist` to retrieve your account's client-side IP allowlist.
  - Flows API
    - Added `delete_flow_action` to remove an action from a flow.
### Changed
  - **Breaking:** Conversations API
    - Conversation endpoints are now plural — e.g. `get_conversation_for_profile` is now `get_conversations_for_profile` (and `get_conversation_id_for_profile` is now `get_conversation_ids_for_profile`), as well as the relevant relationship
  methods and parameters.
    - Response shapes are now lists, instead of single objects.
  - Events API
    - Added a new `backfill` flag on `create_event` & `bulk_create_events`, which records historical events without triggering flows.
    - `get_events` now returns events with unresolvable metrics by default, matching `get_event`. Use the new `has(metric)` filter to exclude them.

## [23.0.0] - revision 2026-04-15
### Added
- Conversations API
  - Send an outbound message to a profile with Create Conversation Message. Supports SMS and WhatsApp — the channel is determined automatically from the conversation. Conversation message endpoints use the SMALL rate limit tier (3 requests/second burst, 60 requests/minute steady).
  - Retrieve the conversation thread for a given profile with Get Conversation for Profile, or include it inline on profile retrievals using `?include=conversation`.
### Changed
- Drag-and-drop templates
  - Create drag-and-drop email templates programmaatically by setting `editor_type: SYSTEM_DRAGGABLE` and providing a `definition` body (mutually exclusive with `html`) via Create Template. DnD template endpoints use the SMALL rate limit tier (3 requests/second burst, 60 requests/minute steady).
  - List and retrieve drag-and-drog templates with Get Templates and Get Template. Use `additional-fields[template]=definition` to include the full template definition in the response.
  - Update an existing drag-and-drop template’s `definition`, `name`, or `text` independently via Update Template.

## [22.0.0] - revision 2026-01-15
### Added
- Added a new [single data source record create endpoint](https://github.com/klaviyo/klaviyo-api-python?tab=readme-ov-file#create-data-source-record) for one-at-a-time ingestion workloads
### Changed
- **Breaking:** removed `anonymous_id` from profile payloads

## [21.0.0] - revision 2025-10-15
### Added
#### Flow Actions API
- Get flow actions, flow messages, flow action IDs, and more with the [Flow Actions API](https://developers.klaviyo.com/en/reference/get_flow_action).
- Update flow actions within a flow, including associated message content, with the [Update Flow Action](https://developers.klaviyo.com/en/reference/update_flow_action) endpoint.

### Updated
#### Forms API
- Retrieve a form and its definition with the [Forms API](https://developers.klaviyo.com/en/reference/forms_api_overview).
- Use the [Create Form](https://developers.klaviyo.com/en/reference/create_form) endpoint to generate a new form by providing the status, A/B test preference, and name of the form.

## [20.0.0] - revision 2025-07-15
### Added
#### Mapped Metrics API

- Use the [Mapped Metrics API](https://developers.klaviyo.com/en/reference/get_mapped_metrics) to retrieve some or all mapped metrics in your Klaviyo account, or [update](https://developers.klaviyo.com/en/reference/update_mapped_metric) a mapped metric.
- Get the [metric](https://developers.klaviyo.com/en/reference/get_metric_for_mapped_metric), [custom metric](https://developers.klaviyo.com/en/reference/get_custom_metric_for_mapped_metric), or associated metric IDs for a given mapped metric.

#### Custom Objects API

- Use the [Custom Objects API](https://developers.klaviyo.com/en/reference/custom_objects_api_overview) to ingest data records from other third-party sources into Klaviyo and retrieve all available data sources for an account.
- Use ingested data records to create [custom objects](https://help.klaviyo.com/hc/en-us/articles/35105337172123) in a Klaviyo account.

## [19.0.2] - revision 2025-04-15
### Fixed
- Fixed return value of `campaign_message_assign_template`

## [19.0.1] - revision 2025-04-15
### Changed
- Removed API revision from comment on files

## [19.0.0] - revision 2025-04-15

### Added
#### Web Feeds API

- Create, retrieve, update, and/or delete web feeds via the [Web Feeds API](https://developers.klaviyo.com/en/reference/web_feeds_api_overview).
- Create universal content blocks referencing these web feeds with our [Universal Content API](https://developers.klaviyo.com/en/reference/universal_content_api_overview).

#### Custom Metrics API

- Create, retrieve, update, and/or delete custom metrics via the [Custom Metrics API](https://developers.klaviyo.com/en/reference/custom_metrics_api_overview).
- Report on custom metric conversions in our Campaign and Flow [Reporting APIs](https://developers.klaviyo.com/en/reference/reporting_api_overview) (set the custom metric ID as the `conversion_metric_id`).

> 🚧
>
> Standard accounts can only have 1 custom metric. Upgrade to Klaviyo's [Advanced KDP](https://www.klaviyo.com/products/advanced-cdp) or [Marketing Analytics](https://www.klaviyo.com/solutions/analytics) plan to create up to 50 custom metrics. To learn more about these plans, visit our [billing guide](https://help.klaviyo.com/hc/en-us/articles/115000976672).

#### Get and Delete Push Token APIs

- Retrieve and/or delete a given push token via [Get Push Token](https://developers.klaviyo.com/en/reference/get_push_token) and [Delete Push Token APIs](https://developers.klaviyo.com/en/reference/delete_push_token).
- [Include](https://developers.klaviyo.com/en/docs/relationships_#the-include-query-parameter) push tokens on `GET /api/profiles`.
- We've added relationship endpoints for both profiles and push tokens:
  - Retrieve push tokens associated with a profile (`GET /api/profiles/{ID}/push-tokens`).
  - Get IDs for push tokens associated with a profile (`GET /api/profiles/{ID}/relationships/push-tokens`).
  - Retrieve the profile associated with a push token (`GET /api/push-tokens/{ID}/profile`).
  - Get ID for the profile associated with a push token (`GET /api/push-tokens/{ID}/relationships/profile`).

### Changed
#### Campaigns API endpoints updated to support options for push notification badges

- Badge count settings are supported on the "campaign-message" resource for push messages.
  - The following options for incrementing badge count have been added to the Campaigns API: `increment_one` (increment by 1), `set_count` (increment by a given value), and `set_property` (increment by profile property).

#### Optional AMP MIME-type field for Templates API

- We've added support for creating and updating AMP versions of an email template through an optional `amp` field (under `attributes`) in our Create and Update Template APIs.
- This field requires AMP Email to be enabled. Refer to our [AMP Email setup guide](https://developers.klaviyo.com/en/docs/send_amp_emails_in_klaviyo) for more information.

## [18.0.0] - revision 2025-01-15
### Changed
- **Breaking:** Minimum Python version is now 3.7
- Lazy importing now happens automatically. No need to use the `KLAVIYO_PYTHON_SDK_LAZY_IMPORTS` environment variable.
- **Breaking:** Renamed classes
  - `BaseEventCreateQueryResourceObject` -> `BaseEventCreateQueryBulkEntryResourceObject`
  - `BaseEventCreateQueryResourceObjectAttributes` -> `BaseEventCreateQueryBulkEntryResourceObjectAttributes`
  - `UnionFilter` -> `FlowDefinitionProfileFilter`
  - `UnionConditionGroup` -> `FlowDefinitionProfileFilterConditionGroupsInner`

## [17.0.0] - revision 2025-01-15
### Added
- Get and Update Reviews APIs
  - Retrieve all reviews with `Reviews.get_reviews` or return a review with a specified ID using the `Reviews.get_review` endpoint.
  - Manage your reviews programmatically with the `Reviews.update_review` endpoint, which allows you to change the status of a review, such as to reject or approve it. This endpoint modifies the moderation status of a review based on the provided review ID and status.
- Get and Create Flows APIs
  - Return a flow with the given flow ID using the `Flows.get_flow` endpoint.
  - Create a new flow with the `Flows.create_flow` endpoint.
- Campaigns API
  - Manage the images for your campaigns with a new set of endpoints for the `Campaigns` API, including: `get_image_for_campaign_message`, `get_image_id_for_campaign_message`, and `update_image_for_campaign_message`.
### Changed
- **Breaking:** Subscription endpoints required field
  - Calls to `Profiles.bulk_subscribe_profiles` and `Profiles.unsubscribe_profiles` now require the `subscriptions` field, which grants or revokes consent for the indicated message types on the specified channels, such as email or sms.
- **Breaking:** Campaigns API push notification support
  - The Campaigns API now supports the push notification channel.
  - Support for push notifications includes **significant changes** to the following endpoints: `get_campaigns`, `get_campaign`, `create_campaign`, `update_campaign`, `create_campaign_clone`, `get_messages_for_campaign`, `get_campaign_message`, `update_campaign_message`, `get_campaign_for_campaign_message`, `get_campaign_id_for_campaign_message`.
  - We recommend that you review the [Campaigns API Overview](https://developers.klaviyo.com/en/reference/campaigns_api_overview) for more detailed information about changes to the structure and responses of these endpoints.
- **Breaking:** Pagination updates
  - The `Flows.get_messages_for_flow_action` and `Flows.get_action_id_for_flow_message` endpoints have been updated from offset pagination to cursor pagination.
- Create Template API
  - The `Templates.create_template` endpoint now supports the creation of hybrid templates when `editor_type` is `USER_DRAGGABLE` and hybrid template HTML is included.
- Profiles API
  - The following server-side APIs have been updated to an enhanced identity resolution processor to better follow the Klaviyo identity resolution identifier priority order.
    - `Profiles.create_profile`
    - `Profiles.update_profile`
- **Breaking:** Renamed models
  - `AudiencesSubObject` -> `Audiences`
  - `GetCampaignTagRelationshipListResponseCollection` -> `GetCampaignTagsRelationshipsResponseCollection`
  - `GetCatalogCategoryItemListResponseCollection` -> `GetCatalogCategoryItemsRelationshipsResponseCollection`
  - `GetCatalogCategoryItemListResponseCollectionDataInner` -> `GetCatalogCategoryItemsRelationshipsResponseCollectionDataInner`
  - `GetCatalogItemCategoryListResponseCollection` -> `GetCatalogItemCategoriesRelationshipsResponseCollection`
  - `GetCatalogItemCategoryListResponseCollectionDataInner` -> `GetCatalogItemCategoriesRelationshipsResponseCollectionDataInner`
  - `GetCouponRelationshipCouponCodesListResponseCollection` -> `GetCouponCodesRelationshipsResponseCollection`
  - `GetCouponRelationshipCouponCodesListResponseCollectionDataInner` -> `GetCouponCodesRelationshipsResponseCollectionDataInner`
  - `GetEventMetricRelationshipResponseData` -> `GetEventResponseCollectionCompoundDocumentDataInnerAllOfRelationshipsMetricData`
  - `GetFlowResponseCompoundDocument` -> `GetFlowResponseCompoundDocument`
  - `GetFlowTagRelationshipListResponseCollection` -> `GetFlowTagsRelationshipsResponseCollection`
  - `GetFormFormVersionRelationshipsResponseCollection` -> `GetFormVersionsRelationshipsResponseCollection`
  - `GetListRelationshipsResponseCollection` -> `GetListProfilesRelationshipsResponseCollection`
  - `GetListTagRelationshipListResponseCollection` -> `GetListTagsRelationshipsResponseCollection`
  - `GetProfileImportJobProfileRelationshipsResponseCollection` -> `GetProfileBulkImportJobProfilesRelationshipsResponseCollection`
  - `GetProfileListRelationshipsResponseCollection` -> `GetProfileListsRelationshipsResponseCollection`
  - `GetProfileSegmentRelationshipsResponseCollection` -> `GetProfileSegmentsRelationshipsResponseCollection`
  - `GetReviewResponseDTO20240715CollectionCompoundDocument` -> `GetReviewResponseDTOCollectionCompoundDocument`
  - `GetReviewResponseDTO20240715CollectionCompoundDocumentDataInner` -> `GetReviewResponseDTOCollectionCompoundDocumentDataInner`
  - `GetReviewResponseDTO20240715CollectionCompoundDocumentDataInnerAllOfRelationships` -> `GetReviewResponseDTOCollectionCompoundDocumentDataInnerAllOfRelationships`
  - `GetReviewResponseDTO20240715CollectionCompoundDocumentDataInnerAllOfRelationshipsEvents` -> `GetReviewResponseDTOCollectionCompoundDocumentDataInnerAllOfRelationshipsEvents`
  - `GetReviewResponseDTO20240715CollectionCompoundDocumentDataInnerAllOfRelationshipsEventsDataInner` -> `GetReviewResponseDTOCollectionCompoundDocumentDataInnerAllOfRelationshipsEventsDataInner`
  - `GetReviewResponseDTO20240715CompoundDocument` -> `GetReviewResponseDTOCompoundDocument`
  - `GetReviewResponseDTO20240715CompoundDocument` -> `GetReviewResponseDTOCompoundDocument`
  - `GetSegmentTagRelationshipListResponseCollection` -> `GetSegmentTagsRelationshipsResponseCollection`
  - `ReviewResponseDTO20240715ObjectResource` -> `ReviewResponseDTOObjectResource`
  - `ReviewResponseDTO20240715ObjectResourceAttributes` -> `ReviewResponseDTOObjectResourceAttributes`

## [16.0.0] - revision 2024-10-15
### Changed
- **Breaking:** New `RetryWithExponentialBackoff` class for smart retries to replace the `tenacity` retry decorator that wraps each API method.
- **Breaking:** Renamed models:
  - `GetCampaignMessagesRelationshipListResponseCollection` -> `GetCampaignMessagesRelationshipsResponseCollection`
  - `GetCampaignMessagesRelationshipListResponseCollectionDataInner` -> `GetCampaignMessagesRelationshipsResponseCollectionDataInner`
  - `GetTagGroupTagRelationshipsResponseCollection` -> `GetTagGroupTagsRelationshipsResponseCollection`
  - `GetTagGroupTagRelationshipsResponseCollectionDataInner` -> `GetListListResponseCollectionCompoundDocumentDataInnerAllOfRelationshipsTagsDataInner`
  - `GetTagTagGroupRelationshipsResponse` -> `GetTagGroupRelationshipResponse`
  - `GetTagTagGroupRelationshipsResponseData` -> `GetTagResponseCollectionCompoundDocumentDataInnerAllOfRelationshipsTagGroupData`
  - `GetCouponCodeRelationshipCouponResponse` -> `GetCouponCodeCouponRelationshipResponse`
  - `GetCouponCodeRelationshipCouponResponseData` -> `GetCouponCodeCouponRelationshipResponseData`
  - `GetFlowMessageFlowActionRelationshipResponse` -> `GetFlowMessageActionRelationshipResponse`
  - `GetMetricPropertyRelationshipMetricResponse` -> `GetMetricPropertyMetricRelationshipResponse`
  - `GetMetricPropertyRelationshipMetricResponseData` -> `GetEventMetricRelationshipResponseData`
  - `GetMetricRelationshipMetricPropertyResponseCollection` -> `GetMetricPropertiesRelationshipsResponseCollection`
  - `GetMetricRelationshipMetricPropertyResponseCollectionDataInner` -> `GetMetricPropertiesRelationshipsResponseCollectionDataInner`
  - `GetProfileImportJobListRelationshipsResponseCollection` -> `GetProfileBulkImportJobListsRelationshipsResponseCollection`

## [15.0.0] - 2024-10-15
### Added
- Lazy imports (optional)
  - Set `KLAVIYO_PYTHON_SDK_LAZY_IMPORTS` environment variable to `true` to use lazy imports, which will reduce initial load time of library
  - Note that using this option may break imports from `openapi_client`
  - See [README](https://github.com/klaviyo/klaviyo-api-python-internal/blob/main/README.md#lazy-imports) for more details
### Changed
- **Breaking:** renamed several models:
  - `GetCampaignMessageTemplateRelationshipListResponse` -> `GetCampaignMessageTemplateRelationshipResponse`
  - `GetListFlowTriggersRelationshipResponseCollection` -> `GetListFlowTriggersRelationshipsResponseCollection`
  - `GetMetricFlowTriggersRelationshipResponseCollection` -> `GetMetricFlowTriggersRelationshipsResponseCollection`
  - `PostListCreateResponseDataRelationshipsFlowTriggers` -> `GetMetricResponseCollectionCompoundDocumentDataInnerAllOfRelationshipsFlowTriggers`
  - `GetMetricFlowTriggersRelationshipResponseCollectionDataInner` -> `GetMetricResponseCollectionCompoundDocumentDataInnerAllOfRelationshipsFlowTriggersDataInner`

## [14.0.0] - 2024-10-15
### Added
- Universal Content API
  - Read, update, and delete universal content
  - For more information, see our [Universal Content API overview](https://developers.klaviyo.com/en/reference/universal_content_api_overview)
- Form Reporting API
  - Query form performance
  - For more information, see our [Reporting API overview](https://developers.klaviyo.com/en/reference/reporting_api_overview#forms)
- Segment Reporting API
  - Query segment growth data
  - For more information, see our [Reporting API overview](https://developers.klaviyo.com/en/reference/reporting_api_overview#segments)
- Reviews API
  - Get and list reviews
  - For more information, see our [Reviews API overview](https://developers.klaviyo.com/en/reference/reviews_api_overview)
- Tracking Settings API
  - Read and update the Tracking Settings for an account (Account -> Settings -> UTM Tracking in UI)
  - For more information, see our [Tracking Settings API documentation](https://developers.klaviyo.com/en/reference/get_tracking_settings)
- Metric Properties API
  - Access the properties for a given metric (e.g. "Placed Order")
  - For more information, see our [Metric Properties API documentation](https://developers.klaviyo.com/en/reference/get_metric_property)
- Suppress/Unsuppress profile job APIs
  - Monitor the status of jobs created by Suppress Profiles and Unsuppress Profiles requests
  - For more information, see our [Suppress Profiles Job API documentation](https://developers.klaviyo.com/en/reference/get_bulk_suppress_profiles_job)

### Changed
- `Profiles.create_or_update_profile` has been updated to an enhanced identity resolution processor to better follow the Klaviyo identity resolution identifier priority order
- Added support for `$locale` property for `Profiles`
- Numerous methods have been renamed as part of a large renaming effort - the old methods are now deprecated aliases

## [13.0.0] - 2024-07-15
### Fixed
- **Breaking**
	- Fixed types in several DTO classes


## [12.0.0] - 2024-07-15
### Added
- Added several method aliases based on previous operation IDs
### Fixed
- **Breaking**
	- Removed incorrect `links` property from several DTO classes. From issue https://github.com/klaviyo/klaviyo-api-python/issues/64


## [11.0.1] - 2024-07-15
### Fixed
- Typing error when using `additional_fields_profile=['subscriptions']` on `get_profiles`. From issue https://github.com/klaviyo/klaviyo-api-python/issues/61


## [11.0.0] Typed SDK - revision 2024-07-15

### Added
- Typed Responses (Breaking change)
    - By default, all API methods will return a type representing the response payload instead of dictionary, as was the case in previous versions of this SDK. Using the typed response, you can access fields of a response using dot notation, like so:
      ```python
      from klaviyo_api import KlaviyoAPI

      client = KlaviyoAPI(
        api_key,
        max_delay=0,
        max_retries=0
      )

      profiles = client.Profiles.get_profiles()
      profile_id = profiles.data[0].id
      profile = client.Profiles.get_profile(profile_id)
      profile_id = profile.data.id
      profile_email = profile.data.attributes.email

      print(type(profile).__name__) # prints GetProfileResponseCompoundDocument
      ```
      The class used in this example is found [here](src/openapi_client/models/get_profile_response_collection_compound_document.py). 

      This is a breaking change, as response objects will now require dot notation to access their fields versus the subscriptable access method used for dictionaries, i.e. `profile.data.id` vs `profile['data']['id']`. We have provided a [backwards compatibility strategy](#backwards-compatibility) to smooth the transition from dictionary responses to typed responses.

      #### Backwards Compatibility
      To maintain backwards compatibility with previous versions of this SDK, we have added an `options` argument that allows you to continue using dictionaries as response values. There are two ways to use this `options` argument:
        ```python
        from klaviyo_api import KlaviyoAPI
        from openapi_client.api_arg_options import USE_DICTIONARY_FOR_RESPONSE_DATA

        client = KlaviyoAPI(
            api_key,
            max_delay=0,
            max_retries=0
        )


        # 1: Passing options to an individual API method
        profiles = client.Profiles.get_profiles(options= {
              USE_DICTIONARY_FOR_RESPONSE_DATA: True
          })
        profile_id = profiles["data"][0]['id']
        profile_email = profiles["data"][0]['attributes']['email']

        # 2: Passing options to API Client
        dictionary_client = KlaviyoAPI(
          api_key,
          max_delay=0,
          max_retries=0,
          options={USE_DICTIONARY_FOR_RESPONSE_DATA : True}
        )
        profiles_ = dictionary_client.Profiles.get_profiles()
        profile_0_id = profiles_["data"][0]['id']

        profile_0 = dictionary_client.Profiles.get_profile(id=profile_0_id)
        profile_0_email = profile_0["data"]['attributes']['email']
        ```
        The first way will only return a dictionary for that specific `get_profiles` call. The second makes it so that all API methods called using `dictionary_client` will return dictionaries as responses.

  - Some API methods still return response data that is not fully typed. See the [Untyped Response Data for Specific APIs](README.md#untyped-response-data-for-specific-apis) in the README for more details.
- Filter Builder - A new class to help construct filter query parameters.
  ```python
  old_date = datetime.datetime(2023, 8, 15, 12, 30, 0, 0, tzinfo=datetime.timezone.utc)
  f = FilterBuilder()
  f.any("email", ["sarah.mason@klaviyo-demo.com", "sm@klaviyo-demo.com"])
  f.greater_than("created", old_date)

  # f.build() returns 'any(email,["sarah.mason@klaviyo-demo.com","sm@klaviyo-demo.com"]),greater-than(created,2023-08-15T12:30:00+00:00)'
  profile_response = client.Profiles.get_profiles(filter=f.build())

  # You can also chain FilterBuilder methods
  f = FilterBuilder()
  filters = f.any("email", ["sarah.mason@klaviyo-demo.com", "sm@klaviyo-demo.com"]).greater_than("created", date).build()
  assert filters == "any(email,['sarah.mason@klaviyo-demo.com','sm@klaviyo-demo.com']),greater-than(created,2023-08-15T12:30:00+00:00)"
  ```


## [10.0.0] - revision 2024-07-15

### Added

 - Forms API
  - New `klaviyo.Forms` class with methods to get forms, form versions and relationships
 - Webhooks API
  - new `klaviyo.Webooks` class containing CRUD operations for webhooks

### Changed
 - `klaviyo.Profiles.subscribe()`
  - added `historical_import` flag for importing historically consented profiles can now be optionally supplied in the payload for the Subscribe Profiles endpoint.
  - When using this flag, a consented_at date must be provided and must be in the past.


## [9.0.0] - revision 2024-06-15

### Added
  - Segments Api
    - New create segment endpoint `SegmentsApi.createSegment()`.
    - New delete segment endpoint `SegementsApi.deleteSegment()`.
    - Updated exisiting segments endpoints to include the segment definition
    - For more information, see our [Segments API overview](https://developers.klaviyo.com/en/reference/segments_api_overview).

  - Flows Api
    - New delete flows endpoint `FlowsApi.deleteFlow()`


## [8.0.1] - revision 2024-05-15

### Added

- Fixes issue where `filter` query params for any API call were being duplicated on request send. See issue: https://github.com/klaviyo/klaviyo-api-python/issues/51


## [8.0.0] - revision 2024-05-15

### Added

- Bulk Create Events API with 
	- We have added support for creating events in bulk via the EventsApi.bulkCreateEvents method
- Create multiple events for new and existing profiles and/or update profile properties in a single API call. For more information, see our [Events API overview](https://developers.klaviyo.com/en/reference/events_api_overview).

### Changed

  - Accounts API
	- `Accounts.get_account` and `Accounts.get_accounts` have been updated to return the account's locale, e.g.     `"en-US"`.

  - **Breaking**
    - Subscribe API Synchronous Validation Improved
        - To provide better feedback for handling SMS subscriptions, we’ve added improved validation behavior to ProfilesApi.subscribeProfiles method. In prior revisions, such requests may appear as 202s but will fail to update SMS consent. To handle this issue, 400 validation errors are returned for the following cases
            1. If a profile is subscribed to SMS marketing and [age-gating is enabled](https://help.klaviyo.com/hc/en-us/articles/4408311712667) but age_gated_date_of_birth is not provided, or the DOB does not meet the region's requirements.
            2. If the account does not have a sending number in the phone number’s region.
            3. If the phone number is in a region not supported by Klaviyo.
            4. If consented_at is set and the list or global setting is double opt-in.
    - Pydantic V2
        - This SDK now uses Pydantic V2. This may cause some compatibility issues if your source code depends on Pydantic V1.
    - Renamed Fields in SDK
        - As of the 2024-05-15 release, some models fields are named differently than they appear in API documentation. These fields are
            - `datetime`: renamed to `datetime_`
            - `date`: renamed to `date_`

            This is to manage compatibility with Pydantic v2. An example of this can be seen in [StaticScheduleOptions](src/openapi_client/models/static_schedule_options.py).

            ```python
            class StaticScheduleOptions(BaseModel):
                """
                StaticScheduleOptions
                """ # noqa: E501
                datetime_: datetime = Field(description="The time to send at", alias="datetime")

            schedule_options = StaticScheduleOptions(datetime_=datetime.datetime.strptime("2024-05-19T00:00:00+00:00", "%Y-%m-%dT%H:%M:%S%z")
            print(schedule_options.datetime_)
            ```


## [7.0.0] - revision 2024-02-15

### Added: 

- New `ReportingApi` allows you to request campaign and flow performance data that you can view in the Klaviyo UI.

- `campaign_values_query`
  - Request campaign analytics data, for example, a campaign performance report on the open rate over the past 30 days.

- `flow_values_query`
  - Request flow analytics data, for example, a flow performance report on the revenue per recipient value over the past 3 months.

- `flow_series_query`
  - Fetch flow series data for a specific interval and timeframe, for example, a flow performance report on weekly click rates  over the past 12 months.


- New `ProfilesApi` endpoint allows you to create or update a profile with a set of profile attributes.

  - `create_or_update_profile`
    - This endpoint operates synchronously and offers an upsert pattern similar to the [v1/v2 Identify API](https://developers.klaviyo.com/en/docs/apis_comparison_chart).

### Changed:
	
- Removed the $attribution field from event_properties in get_event and  get_events (breaking change).
	
  - To include this data in your request, add include=attributions to your request.


## [6.1.0] - revision 2023-12-15

### Added

#### New Endpoints: Bulk Profile Imports

We have added the following endpoints to enable bulk profile imports:
- `Profiles.spawn_bulk_profile_import_job`
- `Profiles.get_bulk_profile_import_job`
- `Profiles.get_bulk_profile_import_jobs`
- `Profiles.get_bulk_profile_import_job_lists`
- `Profiles.get_bulk_profile_import_job_profiles`
- `Profiles.get_bulk_profile_import_job_import_errors`
- `Profiles.get_bulk_profile_import_job_relationships_profiles`
- `Profiles.get_bulk_profile_import_job_relationships_lists`

### Changed

#### Relationships field of `Profiles.subscribe_profiles` payload is now optional

When using `Profiles.subscribe_profiles`, the `relationships` field of the payload is now optional (see [Profiles.subscribe_profiles reference](https://developers.klaviyo.com/en/reference/subscribe_profiles) for details).

## [6.0.1] - revision 2023-10-15

### Fixed

#### Patched a bug that was causing query_metric_aggregates to return None upon success

A bug was introduced in version 5.0.0 until this patch, that resulted in this SDK specifically returning None upon success for the following operation [Metrics.query_metrics_aggregates](https://developers.klaviyo.com/en/reference/query_metric_aggregates).

## [6.0.0] - revision 2023-10-15

### Added

#### Support for returning list suppressions via the [/profiles endpoint](https://developers.klaviyo.com/en/reference/get_profiles)

We now support filtering on list suppression with the get profiles endpoint, which brings us to parity with v2 list suppression endpoint that was the previously recommended solution.

Rules for suppression [filtering](https://developers.klaviyo.com/en/docs/filtering_):  

- You may not mix-and-match list and global filters  
- You may only specify a single date filter  
- You may or may not specify a reason  
- You must specify a list_id to filter on any list suppression properties

Examples:

- To return profiles who were suppressed after a certain date:  
  `filter="greater-than(subscriptions.email.marketing.suppression.timestamp,2023-03-01T01:00:00Z)"`
- To return profiles who were suppressed from a specific list after a certain date:  
  `filter="greater-than(subscriptions.email.marketing.list_suppressions.timestamp,2023-03-01T01:00:00Z),equals(subscriptions.email.marketing.list_suppressions.list_id,\"LIST_ID\")"`
- To return all profiles who were suppressed for a specific reason after a certain date:  
  `filter="greater-than(subscriptions.email.marketing.suppression.timestamp,2023-03-01T01:00:00Z),equals(subscriptions.email.marketing.suppression.reason,\"user_suppressed\")"`

#### Optionally retrieve subscription status on Get List Profiles, Get Segment Profiles, Get Event Profile

Now you can retrieve subscription status on any endpoint that returns profiles, including Get List Profiles, Get Segment Profiles and Get Event Profile.  Use `additional_fields_profile="subscriptions"` on these endpoints to include subscription information.

### Changed

#### Subscription object not returned by default on Get Profile / Get Profiles

The subscription object is no longer returned by default with get profile(s) requests. However, it can be included by adding the  `additional_fields_profile="subscriptions"` to the request. This change will allow us to provide a more performant experience when making requests to Get Profiles without including the subscriptions object.

#### Profile Subscription Fields Renamed

In the interest of providing more clarity and information on the subscription object, we have renamed several fields, and added several as well. This will provide more context on a contact's subscriptions and consent, as well as boolean fields to see who you can or cannot message.

For SMSMarketing:

- `timestamp` is now `consent_timestamp`
- `last_updated` is a new field that mirrors `consent_timestamp`
- `can_receive_sms_marketing` is a new field which is `True` if the profile is consented for SMS 

For EmailMarketing:

- `timestamp` is now `consent_timestamp`
- `can_receive_email_marketing` is True if the profile does not have a global suppression
- `suppressions` is now `suppression`
- `last_updated` is a new field that is the most recent of all the dates on the object

## [5.2.0] - revision 2023-09-15

### Added

- `Images` API
  - We now support the following operations to work with images:
    - `get_image`
    - `get_images`
    - `update_image`
    - `upload_image_from_file`
    - `upload_image_from_url`
- `Coupons` API
  - We now support CRUD operations for both Coupons and Coupon Codes
  - Check out [Coupons API guide](https://developers.klaviyo.com/en/docs/use_klaviyos_coupons_api) for more information.
- Additional filtering/sorting option for getting profiles from `Lists` and `Segments`: `joined_group_at`
- New profile merge endpoint: `Profiles.merge_profiles`
- Increased the maximum page size limit for `Lists.get_list_relationships_profiles` and `Segments.get_segment_relationships_profiles` to 1000

## [5.1.2] - revision 2023-08-15

### Added

- override `api_key` with OAuth access token by setting client `access_token` keyword arg


## [5.1.1] - revision 2023-08-15

### Fixed

- Fixed a bug that was impacting the `unset` functionality for `update_profile`

## [5.1.0] - revision 2023-08-15

### Added

- Flow Message Template endpoints:
  - You can now retrieve the templates associated with flow messages using `Flows.get_flow_message_template()` or `Flows.get_flow_message_relationships_template()`. You can also include the template HTML for a flow message using `Flows.get_flow_message(id, include=['template'])`.
- Create or Update Push Token endpoint:
  - We have added an endpoint to create or update push tokens, `Profiles.create_push_token()`. This endpoint can be used to migrate profiles and their push tokens from another platform to Klaviyo. If you’re looking to register push tokens from users’ devices, please use our [mobile SDKs](https://developers.klaviyo.com/en/docs/sdk_overview#mobile-sdks).

## [5.0.0] - revision 2023-07-15

### Changed

- To override the client-level `api_key` for a specific request, you will now need to use the following new keyword arg: `_request_auth`
  - previously, this keyword arg was called `api_key`

### Fixed

- Fixed errors that were occurring on requests using oneOf schemas

## [4.0.0] - revision 2023-07-15

### Added

- Back-In-stock APIs
  - We have added support for subscribing profiles to back-in-stock notifications, for both email and SMS, using the new [create_back_in_stock_subscription](./README.md#create-back-in-stock-subscription) endpoint.  
- New functionality to Campaigns API
  - CRUD support for SMS campaigns is now available
  - You can now also retrieve all messages for a campaign to determine performance data on campaigns where you’re running A/B tests
    - To support this functionality, we introduced a relationship between [campaigns and campaign messages](./README.md#get-campaign-relationships-campaign-messages), and between [campaign messages and templates](./README.md#get-campaign-message-relationships-template)


### Changed

- Relationship Standardization
  - We are making a number of changes across endpoints to standardize how we handle [relationships](https://developers.klaviyo.com/en/docs/relationships_) in our APIs and leverage consistently typed objects across endpoints. For example, you can create a profile in our APIs in the same shape, regardless of whether you’re calling the profiles endpoint or the events endpoint.
  - The changes include:
    - Updating 1:1 relationships to use singular tense and an object (instead of plural and an array) 
      - example: for [get_flow_action](./README.md#get-flow-action), if you want to use the `include` param, you would set `include=` to `"flow"` (instead of `"flows"`)
    - Moving related object IDs from the attributes payload to relationships
      - example: The format for the [body](https://developers.klaviyo.com/en/reference/create_tag) of [create_tag](./README.md#create-tag) has changed, with `tag_group_id` previously at `data.attributes.tag_group_id` being removed and replaced by a `data` object containing `type`+`id` and located at `data.relationships.tag-group.data`.
    - Specifying a relationship between two Klaviyo objects to allow for improved consistency and greater interoperability across endpoints 
      - example: for [create_event](./README.md#create-event), you can now create/update a profile for an event in the same way you would when using the profiles API directly
  - NOTE: The examples for the above relationship changes are illustrative, not comprehensive. For a complete list of ALL the endpoints that have changed and exactly how, please refer to our latest [API Changelog](https://developers.klaviyo.com/en/docs/changelog_#revision-2023-07-15)
- For [get_campaigns](./README.md#get-campaigns) endpoint, `filter` param is now required, to, at minimum, filter on `messages.channel`


### Removed

- We removed the `company_id` from the response for [get_template](./README.md#get-template) and [get_templates](./README.md#get-templates). If you need to obtain the company ID / public API key for an account, please use the [Accounts API](./README.md#accounts).

## [3.0.0] - revision 2023-06-15

### Added

- Accounts API is now available, this will allow you to access information about the Klaviyo account associated with your API key.
  - `get_accounts`
  - `get_account`
  
**Note:** You will need to generate a new API key with either the `Accounts` scope enabled or `Full Access` to use these endpoints.

### Changed

- The names of positional arguments have changed from `[resource_type]_id` to `id` (i.e. `campaign_id` to `id`) for some relationship endpoints. If keyword arguments were used instead of positional arguments for `[resource_type]_id` you might need to slightly refactor the code.

### Removed

- All `client` endpoint:
  - `create_client_event`
  - `create_client_profile`
  - `create_client_subscription`

## [2.0.0] - revision 2023-04-06

### Added

- Profiles API now returns predictive analytics when calling `get_profile` and `get_profiles` by passing in `additional_fields_profile = ["predictive_analytics"]`.

### Changed

- Relationship endpoints that were previously grouped together are now split into related-resource-specific endpoints. This means that all relationship endpoints have new function names. 

### Migration Guide

- To migrate to this latest version, all calls to relationship endpoints need to be updated, as in the following example:
  - `get_campaign_relationships(campaign_id, "tags")` will become `get_campaign_relationships_tags(campaign_id)`.

## [1.3.1] - revision 2023-03-09

### Added

- Added `page_size` support for paging through endpoints that return profiles.

## [1.2.1] - revision 2023-02-23

### Fixed
- Fixed a bug that caused paging through events to periodically fail.

## [1.2.0] - revision 2023-02-23

### Added

- Added support for Campaigns (which were previously in our Beta API/SDKs).

### Changed

- Pagination for Flows changed from page offset to cursor.

## [1.1.0] - revision 2023-01-25

### Added

- Added the following endpoints (which were previously in our Beta API/SDKs):
  - Data Privacy
  - All Tags endpoints, as well as the following related resource-specific endpoints:
    - Get Flow Tags
    - Get List Tags
    - Get Segment Tags

## [1.0.0] - revision 2022-10-19

### Added

- Initial release

### Changed

- Namespace changes:
  - Pypi package name: `klaviyo–sdk-beta` → `klaviyo-api`
  - Module name: `klaviyo_sdk_beta` → `klaviyo_api`
  - client name: `Client` → `KlaviyoAPI`
  - Client variable name in readme examples: `client` → `klaviyo`
  - Some functions have changed name
- New resources and endpoints: see [API Changelog](https://developers.klaviyo.com/en/docs/changelog_) for full details
