# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateWebFeedAttributes(TypedDict, total=False):
    name: Required[str]
    url: Required[str]
    request_method: Required[Literal["get", "post"]]
    content_type: Required[Literal["json", "xml"]]


class UpdateWebFeedAttributes(TypedDict, total=False):
    name: str | None
    url: str | None
    request_method: Literal["get", "post"] | None
    content_type: Literal["json", "xml"] | None
