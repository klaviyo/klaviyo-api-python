# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CreateApplicationAttributes(TypedDict, total=False):
    title: Required[str]
    client_jwk: Required[Mapping[str, Any]]
    description: str | None
    oauth_callback_urls: list[str] | tuple[str, ...] | None
    scopes: list[str] | tuple[str, ...] | None


class ApplicationFeatureRequestParam(TypedDict, total=False):
    title: Required[str]
    short_description: Required[str]


class ArticleRequestParam(TypedDict, total=False):
    type: Required[Literal["user_guide", "case_study"]]
    title: Required[str]
    link: Required[str]
    description: str | None
    image_url: str | None


class UpdateApplicationAttributes(TypedDict, total=False):
    title: str | None
    description: str | None
    oauth_callback_urls: list[str] | tuple[str, ...] | None
    scopes: list[str] | tuple[str, ...] | None
    status: Literal["draft", "submitted_for_review", "published", "unpublished"] | None
    short_description: str | None
    developed_by: str | None
    features: Sequence[ApplicationFeatureRequestParam] | None
    support_link: str | None
    website_link: str | None
    preferences_link: str | None
    installation_link: str | None
    privacy_policy_link: str | None
    articles: Sequence[ArticleRequestParam] | None
