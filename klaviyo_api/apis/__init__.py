# This file is generated — do not edit by hand.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .accounts import AsyncAccounts, Accounts
    from .billing import AsyncBilling, Billing
    from .brands import AsyncBrands, Brands
    from .campaigns import AsyncCampaigns, Campaigns
    from .catalogs import AsyncCatalogs, Catalogs
    from .conversations import AsyncConversations, Conversations
    from .coupons import AsyncCoupons, Coupons
    from .custom_objects import AsyncCustomObjects, CustomObjects
    from .data_privacy import AsyncDataPrivacy, DataPrivacy
    from .events import AsyncEvents, Events
    from .flows import AsyncFlows, Flows
    from .forms import AsyncForms, Forms
    from .images import AsyncImages, Images
    from .lists import AsyncLists, Lists
    from .metrics import AsyncMetrics, Metrics
    from .profiles import AsyncProfiles, Profiles
    from .reporting import AsyncReporting, Reporting
    from .reviews import AsyncReviews, Reviews
    from .segments import AsyncSegments, Segments
    from .tags import AsyncTags, Tags
    from .templates import AsyncTemplates, Templates
    from .text_messaging import AsyncTextMessaging, TextMessaging
    from .tracking_settings import AsyncTrackingSettings, TrackingSettings
    from .translations import AsyncTranslations, Translations
    from .web_feeds import AsyncWebFeeds, WebFeeds
    from .webhooks import AsyncWebhooks, Webhooks

_MODULES = {
    "AsyncAccounts": "accounts",
    "Accounts": "accounts",
    "AsyncBilling": "billing",
    "Billing": "billing",
    "AsyncBrands": "brands",
    "Brands": "brands",
    "AsyncCampaigns": "campaigns",
    "Campaigns": "campaigns",
    "AsyncCatalogs": "catalogs",
    "Catalogs": "catalogs",
    "AsyncConversations": "conversations",
    "Conversations": "conversations",
    "AsyncCoupons": "coupons",
    "Coupons": "coupons",
    "AsyncCustomObjects": "custom_objects",
    "CustomObjects": "custom_objects",
    "AsyncDataPrivacy": "data_privacy",
    "DataPrivacy": "data_privacy",
    "AsyncEvents": "events",
    "Events": "events",
    "AsyncFlows": "flows",
    "Flows": "flows",
    "AsyncForms": "forms",
    "Forms": "forms",
    "AsyncImages": "images",
    "Images": "images",
    "AsyncLists": "lists",
    "Lists": "lists",
    "AsyncMetrics": "metrics",
    "Metrics": "metrics",
    "AsyncProfiles": "profiles",
    "Profiles": "profiles",
    "AsyncReporting": "reporting",
    "Reporting": "reporting",
    "AsyncReviews": "reviews",
    "Reviews": "reviews",
    "AsyncSegments": "segments",
    "Segments": "segments",
    "AsyncTags": "tags",
    "Tags": "tags",
    "AsyncTemplates": "templates",
    "Templates": "templates",
    "AsyncTextMessaging": "text_messaging",
    "TextMessaging": "text_messaging",
    "AsyncTrackingSettings": "tracking_settings",
    "TrackingSettings": "tracking_settings",
    "AsyncTranslations": "translations",
    "Translations": "translations",
    "AsyncWebFeeds": "web_feeds",
    "WebFeeds": "web_feeds",
    "AsyncWebhooks": "webhooks",
    "Webhooks": "webhooks",
}


def __getattr__(name: str) -> Any:
    slug = _MODULES.get(name)
    if slug is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = getattr(importlib.import_module(f"{__name__}.{slug}"), name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted({*globals(), *_MODULES})


__all__ = [
    "AsyncAccounts",
    "Accounts",
    "AsyncBilling",
    "Billing",
    "AsyncBrands",
    "Brands",
    "AsyncCampaigns",
    "Campaigns",
    "AsyncCatalogs",
    "Catalogs",
    "AsyncConversations",
    "Conversations",
    "AsyncCoupons",
    "Coupons",
    "AsyncCustomObjects",
    "CustomObjects",
    "AsyncDataPrivacy",
    "DataPrivacy",
    "AsyncEvents",
    "Events",
    "AsyncFlows",
    "Flows",
    "AsyncForms",
    "Forms",
    "AsyncImages",
    "Images",
    "AsyncLists",
    "Lists",
    "AsyncMetrics",
    "Metrics",
    "AsyncProfiles",
    "Profiles",
    "AsyncReporting",
    "Reporting",
    "AsyncReviews",
    "Reviews",
    "AsyncSegments",
    "Segments",
    "AsyncTags",
    "Tags",
    "AsyncTemplates",
    "Templates",
    "AsyncTextMessaging",
    "TextMessaging",
    "AsyncTrackingSettings",
    "TrackingSettings",
    "AsyncTranslations",
    "Translations",
    "AsyncWebFeeds",
    "WebFeeds",
    "AsyncWebhooks",
    "Webhooks",
]
