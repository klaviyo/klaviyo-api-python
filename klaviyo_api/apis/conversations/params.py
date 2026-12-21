# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class ImageAssetParam(TypedDict, total=False):
    id: Required[int]
    file_path: Required[str]
    name: Required[str]
    format: Required[Literal["gif", "jpeg", "jpg", "png", "webp"]]
    file_size: Required[int]
    updated: Required[str | datetime]
    origin: (
        Literal[
            "ADOPTION_SMS_FORM_FROM_EMAIL_FORM",
            "ADOPTION_SMS_MULTI_STEP_FORM_FROM_EMAIL_FORM",
            "AI",
            "API",
            "APPLICATION",
            "CLONED",
            "COMPOSER",
            "COMPOSER_AI_EDITED",
            "COMPOSER_AI_GENERATED",
            "COMPOSER_USED_IN_KLAVIYO_OBJECT",
            "COMPOSER_USER_UPLOADED",
            "COMPOSER_WEB_SCRAPED",
            "HELPDESK_ATTACHMENT",
            "INTEGRATION",
            "KLAVIYO",
            "KVYO_GROW",
            "LIBRARY",
            "MARKETING_AGENT",
            "SANDBOX",
            "SOCIAL_INSTAGRAM",
            "SOCIAL_INSTAGRAM_OVERLAID",
            "UI",
            "WEB_SCRAPE",
        ]
        | None
    )
    url: Required[str]
    image_type: Required[Literal["dynamic", "static"]]
    l10n_key: str | None


class SlimImageReferenceParam(TypedDict, total=False):
    static_image_asset_id: int | None
    dynamic_image_template: str | None
    rendered_asset_url: str | None


class MediaAssetParam(TypedDict, total=False):
    id: Required[str]
    company_id: Required[str]
    url: Required[str]
    media_type: str
    name: Required[str]
    file_size: Required[int]
    thumbnail_url: str | None
    l10n_key: str | None


class MediaAssetReferenceParam(TypedDict, total=False):
    static_asset_id: str | None
    dynamic_template: str | None
    thumbnail: SlimImageReferenceParam | None


class RCSSuggestionParam(TypedDict, total=False):
    id: Required[str]
    text: Required[str]
    type: Required[Literal["OPEN_URL", "REPLY"]]
    url: str | None
    open_mode: Literal["BROWSER", "WEBVIEW_FULL", "WEBVIEW_HALF", "WEBVIEW_TALL"] | None


class RCSCardParam(TypedDict, total=False):
    id: Required[str]
    title: str | None
    text: str | None
    extra: Mapping[str, Any] | None
    image: ImageAssetParam | SlimImageReferenceParam | None
    video: MediaAssetParam | MediaAssetReferenceParam | None
    buttons: Sequence[RCSSuggestionParam] | None


class RCSRichContentParam(TypedDict, total=False):
    cards: Sequence[RCSCardParam] | None
    suggestions: Sequence[RCSSuggestionParam] | None
    file: MediaAssetReferenceParam | None


class MessageHierarchyRcsItemParam(TypedDict, total=False):
    message: str
    message_format: Literal["RCS"]
    rich_content: RCSRichContentParam | None
    extra: Mapping[str, Any] | None
    image: SlimImageReferenceParam | None


class StaticSMSImageParam(TypedDict, total=False):
    dynamic: Literal[False] | None
    static_image_asset_id: Required[int]


class DynamicSMSImageParam(TypedDict, total=False):
    dynamic: Literal[True]
    dynamic_image_template: Required[str]


class MessageHierarchySmsItemParam(TypedDict, total=False):
    message: Required[str]
    message_format: Literal["SMS"]
    extra: Mapping[str, Any] | None
    image: StaticSMSImageParam | DynamicSMSImageParam | None
    media: MediaAssetParam | MediaAssetReferenceParam | None


class CreateConversationMessageAttributes(TypedDict, total=False):
    body: Required[str]
    message_hierarchy: (
        Sequence[MessageHierarchyRcsItemParam | MessageHierarchySmsItemParam] | None
    )


class CreateConversationMessageRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    conversation: Required[str]
