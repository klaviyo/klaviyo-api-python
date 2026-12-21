# This file is generated — do not edit by hand.
from __future__ import annotations

from contextlib import AbstractAsyncContextManager, AbstractContextManager
from typing import TYPE_CHECKING, Any, ClassVar, Literal, Mapping, overload

from typing_extensions import Never, Self, Unpack

from klaviyo_api._base_client import AsyncBaseKlaviyoClient
from klaviyo_api._sync_base_client import BaseKlaviyoClient
from klaviyo_api._types import ClientOptions, _D
from klaviyo_api.exceptions import KlaviyoAuthError

from ._beta_namespace import _AsyncBetaNamespace, _BetaNamespace

if TYPE_CHECKING:
    from .apis import (
        AsyncAccounts,
        Accounts,
        AsyncBilling,
        Billing,
        AsyncBrands,
        Brands,
        AsyncCampaigns,
        Campaigns,
        AsyncCatalogs,
        Catalogs,
        AsyncConversations,
        Conversations,
        AsyncCoupons,
        Coupons,
        AsyncCustomObjects,
        CustomObjects,
        AsyncDataPrivacy,
        DataPrivacy,
        AsyncEvents,
        Events,
        AsyncFlows,
        Flows,
        AsyncForms,
        Forms,
        AsyncImages,
        Images,
        AsyncLists,
        Lists,
        AsyncMetrics,
        Metrics,
        AsyncProfiles,
        Profiles,
        AsyncReporting,
        Reporting,
        AsyncReviews,
        Reviews,
        AsyncSegments,
        Segments,
        AsyncTags,
        Tags,
        AsyncTemplates,
        Templates,
        AsyncTextMessaging,
        TextMessaging,
        AsyncTrackingSettings,
        TrackingSettings,
        AsyncTranslations,
        Translations,
        AsyncWebFeeds,
        WebFeeds,
        AsyncWebhooks,
        Webhooks,
    )


class KlaviyoClient(BaseKlaviyoClient[_D]):
    """Client for the Klaviyo REST API.

    Endpoint groups hang off the client by tag — `client.Accounts`,
    `client.Profiles`, etc. Beta endpoints live under `client.beta`.

        with KlaviyoClient(api_key="pk_xxx") as client:
            accounts = client.Accounts.get_accounts()

    For asyncio, use `AsyncKlaviyoClient`: the same resources, methods and
    models, with `async def` methods.

    Tracks the latest API revision; each SDK release may move it forward.
    """

    DEFAULT_REVISION = "2026-10-15"

    Accounts: Accounts[_D]
    Billing: Billing[_D]
    Brands: Brands[_D]
    Campaigns: Campaigns[_D]
    Catalogs: Catalogs[_D]
    Conversations: Conversations[_D]
    Coupons: Coupons[_D]
    CustomObjects: CustomObjects[_D]
    DataPrivacy: DataPrivacy[_D]
    Events: Events[_D]
    Flows: Flows[_D]
    Forms: Forms[_D]
    Images: Images[_D]
    Lists: Lists[_D]
    Metrics: Metrics[_D]
    Profiles: Profiles[_D]
    Reporting: Reporting[_D]
    Reviews: Reviews[_D]
    Segments: Segments[_D]
    Tags: Tags[_D]
    Templates: Templates[_D]
    TextMessaging: TextMessaging[_D]
    TrackingSettings: TrackingSettings[_D]
    Translations: Translations[_D]
    WebFeeds: WebFeeds[_D]
    Webhooks: Webhooks[_D]
    beta: _BetaNamespace[_D]

    _RESOURCES: ClassVar[Mapping[str, tuple[str, str]]] = {
        "Accounts": ("klaviyo_api.apis.accounts", "Accounts"),
        "Billing": ("klaviyo_api.apis.billing", "Billing"),
        "Brands": ("klaviyo_api.apis.brands", "Brands"),
        "Campaigns": ("klaviyo_api.apis.campaigns", "Campaigns"),
        "Catalogs": ("klaviyo_api.apis.catalogs", "Catalogs"),
        "Conversations": ("klaviyo_api.apis.conversations", "Conversations"),
        "Coupons": ("klaviyo_api.apis.coupons", "Coupons"),
        "CustomObjects": ("klaviyo_api.apis.custom_objects", "CustomObjects"),
        "DataPrivacy": ("klaviyo_api.apis.data_privacy", "DataPrivacy"),
        "Events": ("klaviyo_api.apis.events", "Events"),
        "Flows": ("klaviyo_api.apis.flows", "Flows"),
        "Forms": ("klaviyo_api.apis.forms", "Forms"),
        "Images": ("klaviyo_api.apis.images", "Images"),
        "Lists": ("klaviyo_api.apis.lists", "Lists"),
        "Metrics": ("klaviyo_api.apis.metrics", "Metrics"),
        "Profiles": ("klaviyo_api.apis.profiles", "Profiles"),
        "Reporting": ("klaviyo_api.apis.reporting", "Reporting"),
        "Reviews": ("klaviyo_api.apis.reviews", "Reviews"),
        "Segments": ("klaviyo_api.apis.segments", "Segments"),
        "Tags": ("klaviyo_api.apis.tags", "Tags"),
        "Templates": ("klaviyo_api.apis.templates", "Templates"),
        "TextMessaging": ("klaviyo_api.apis.text_messaging", "TextMessaging"),
        "TrackingSettings": ("klaviyo_api.apis.tracking_settings", "TrackingSettings"),
        "Translations": ("klaviyo_api.apis.translations", "Translations"),
        "WebFeeds": ("klaviyo_api.apis.web_feeds", "WebFeeds"),
        "Webhooks": ("klaviyo_api.apis.webhooks", "Webhooks"),
    }

    @overload
    def __init__(
        self: KlaviyoClient[Never],
        *,
        dict_responses: Literal[False] = False,
        **options: Unpack[ClientOptions],
    ) -> None: ...
    @overload
    def __init__(
        self: KlaviyoClient[dict[str, Any]],
        *,
        dict_responses: Literal[True],
        **options: Unpack[ClientOptions],
    ) -> None: ...
    @overload
    def __init__(
        self: KlaviyoClient[dict[str, Any]],
        *,
        dict_responses: bool,
        **options: Unpack[ClientOptions],
    ) -> None: ...
    def __init__(self, *, dict_responses: bool = False, **options: Any) -> None:
        super().__init__(dict_responses=dict_responses, **options)

    @overload  # type: ignore[override]
    def options(
        self, *, dict_responses: Literal[True], **overrides: Unpack[ClientOptions]
    ) -> AbstractContextManager[KlaviyoClient[dict[str, Any]]]: ...
    @overload
    def options(
        self, *, dict_responses: Literal[False], **overrides: Unpack[ClientOptions]
    ) -> AbstractContextManager[KlaviyoClient[Never]]: ...
    @overload
    def options(
        self, **overrides: Unpack[ClientOptions]
    ) -> AbstractContextManager[Self]: ...
    def options(self, **overrides: Any) -> AbstractContextManager[Any]:
        return super().options(**overrides)

    def _attach_resources(self) -> None:
        self.beta = _BetaNamespace(self._transport, return_dict=self._return_dict)


class AsyncKlaviyoClient(AsyncBaseKlaviyoClient[_D]):
    """Async client for the Klaviyo REST API.

    Endpoint groups hang off the client by tag — `client.Accounts`,
    `client.Profiles`, etc. Beta endpoints live under `client.beta`.

        async with AsyncKlaviyoClient(api_key="pk_xxx") as client:
            accounts = await client.Accounts.get_accounts()

    For blocking code, use `KlaviyoClient`: the same resources, methods and
    models, without `await`.

    Tracks the latest API revision; each SDK release may move it forward.
    """

    DEFAULT_REVISION = "2026-10-15"

    Accounts: AsyncAccounts[_D]
    Billing: AsyncBilling[_D]
    Brands: AsyncBrands[_D]
    Campaigns: AsyncCampaigns[_D]
    Catalogs: AsyncCatalogs[_D]
    Conversations: AsyncConversations[_D]
    Coupons: AsyncCoupons[_D]
    CustomObjects: AsyncCustomObjects[_D]
    DataPrivacy: AsyncDataPrivacy[_D]
    Events: AsyncEvents[_D]
    Flows: AsyncFlows[_D]
    Forms: AsyncForms[_D]
    Images: AsyncImages[_D]
    Lists: AsyncLists[_D]
    Metrics: AsyncMetrics[_D]
    Profiles: AsyncProfiles[_D]
    Reporting: AsyncReporting[_D]
    Reviews: AsyncReviews[_D]
    Segments: AsyncSegments[_D]
    Tags: AsyncTags[_D]
    Templates: AsyncTemplates[_D]
    TextMessaging: AsyncTextMessaging[_D]
    TrackingSettings: AsyncTrackingSettings[_D]
    Translations: AsyncTranslations[_D]
    WebFeeds: AsyncWebFeeds[_D]
    Webhooks: AsyncWebhooks[_D]
    beta: _AsyncBetaNamespace[_D]

    _RESOURCES: ClassVar[Mapping[str, tuple[str, str]]] = {
        "Accounts": ("klaviyo_api.apis.accounts", "AsyncAccounts"),
        "Billing": ("klaviyo_api.apis.billing", "AsyncBilling"),
        "Brands": ("klaviyo_api.apis.brands", "AsyncBrands"),
        "Campaigns": ("klaviyo_api.apis.campaigns", "AsyncCampaigns"),
        "Catalogs": ("klaviyo_api.apis.catalogs", "AsyncCatalogs"),
        "Conversations": ("klaviyo_api.apis.conversations", "AsyncConversations"),
        "Coupons": ("klaviyo_api.apis.coupons", "AsyncCoupons"),
        "CustomObjects": ("klaviyo_api.apis.custom_objects", "AsyncCustomObjects"),
        "DataPrivacy": ("klaviyo_api.apis.data_privacy", "AsyncDataPrivacy"),
        "Events": ("klaviyo_api.apis.events", "AsyncEvents"),
        "Flows": ("klaviyo_api.apis.flows", "AsyncFlows"),
        "Forms": ("klaviyo_api.apis.forms", "AsyncForms"),
        "Images": ("klaviyo_api.apis.images", "AsyncImages"),
        "Lists": ("klaviyo_api.apis.lists", "AsyncLists"),
        "Metrics": ("klaviyo_api.apis.metrics", "AsyncMetrics"),
        "Profiles": ("klaviyo_api.apis.profiles", "AsyncProfiles"),
        "Reporting": ("klaviyo_api.apis.reporting", "AsyncReporting"),
        "Reviews": ("klaviyo_api.apis.reviews", "AsyncReviews"),
        "Segments": ("klaviyo_api.apis.segments", "AsyncSegments"),
        "Tags": ("klaviyo_api.apis.tags", "AsyncTags"),
        "Templates": ("klaviyo_api.apis.templates", "AsyncTemplates"),
        "TextMessaging": ("klaviyo_api.apis.text_messaging", "AsyncTextMessaging"),
        "TrackingSettings": (
            "klaviyo_api.apis.tracking_settings",
            "AsyncTrackingSettings",
        ),
        "Translations": ("klaviyo_api.apis.translations", "AsyncTranslations"),
        "WebFeeds": ("klaviyo_api.apis.web_feeds", "AsyncWebFeeds"),
        "Webhooks": ("klaviyo_api.apis.webhooks", "AsyncWebhooks"),
    }

    @overload
    def __init__(
        self: AsyncKlaviyoClient[Never],
        *,
        dict_responses: Literal[False] = False,
        **options: Unpack[ClientOptions],
    ) -> None: ...
    @overload
    def __init__(
        self: AsyncKlaviyoClient[dict[str, Any]],
        *,
        dict_responses: Literal[True],
        **options: Unpack[ClientOptions],
    ) -> None: ...
    @overload
    def __init__(
        self: AsyncKlaviyoClient[dict[str, Any]],
        *,
        dict_responses: bool,
        **options: Unpack[ClientOptions],
    ) -> None: ...
    def __init__(self, *, dict_responses: bool = False, **options: Any) -> None:
        super().__init__(dict_responses=dict_responses, **options)

    @overload  # type: ignore[override]
    def options(
        self, *, dict_responses: Literal[True], **overrides: Unpack[ClientOptions]
    ) -> AbstractAsyncContextManager[AsyncKlaviyoClient[dict[str, Any]]]: ...
    @overload
    def options(
        self, *, dict_responses: Literal[False], **overrides: Unpack[ClientOptions]
    ) -> AbstractAsyncContextManager[AsyncKlaviyoClient[Never]]: ...
    @overload
    def options(
        self, **overrides: Unpack[ClientOptions]
    ) -> AbstractAsyncContextManager[Self]: ...
    def options(self, **overrides: Any) -> AbstractAsyncContextManager[Any]:
        return super().options(**overrides)

    def _attach_resources(self) -> None:
        self.beta = _AsyncBetaNamespace(self._transport, return_dict=self._return_dict)


__all__ = ["AsyncKlaviyoClient", "KlaviyoClient", "KlaviyoAuthError"]
