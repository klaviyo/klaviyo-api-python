# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class BrandFontVariantParam(TypedDict, total=False):
    weight: Required[Literal[100, 200, 300, 400, 500, 600, 700, 800, 900]]
    style: Required[Literal["italic", "normal"]]


class CreateBrandFontAttributes(TypedDict, total=False):
    font_type: Required[Literal["google", "websafe"]]
    family: Required[str]
    name: str | None
    variants: Sequence[BrandFontVariantParam] | None
    fallback: (
        Literal[
            "arial",
            "arial-black",
            "century-gothic",
            "comic-sans",
            "courier",
            "courier-new",
            "geneva",
            "georgia",
            "helvetica",
            "lucida",
            "lucida-grande",
            "lucida-sans",
            "ms-serif",
            "new-york",
            "palatino",
            "palatino-linotype",
            "tahoma",
            "times-new-roman",
            "trebuchet-ms",
            "verdana",
        ]
        | None
    )


class UpdateBrandFontAttributes(TypedDict, total=False):
    name: str | None
    variants: Sequence[BrandFontVariantParam] | None
    fallback: (
        Literal[
            "arial",
            "arial-black",
            "century-gothic",
            "comic-sans",
            "courier",
            "courier-new",
            "geneva",
            "georgia",
            "helvetica",
            "lucida",
            "lucida-grande",
            "lucida-sans",
            "ms-serif",
            "new-york",
            "palatino",
            "palatino-linotype",
            "tahoma",
            "times-new-roman",
            "trebuchet-ms",
            "verdana",
        ]
        | None
    )


class BrandLibraryTextStylesParam(TypedDict, total=False):
    color: Required[str]
    font_size: Required[int]
    font_style: Required[Literal["italic", "normal"]]
    font_family: Required[str]
    font_weight: Required[Literal[100, 200, 300, 400, 500, 600, 700, 800, 900]]
    letter_spacing: Required[str | int]
    text_decoration: Required[
        Literal[
            "",
            "line-through",
            "line-through underline",
            "none",
            "underline",
            "underline line-through",
        ]
    ]


class BrandFormInputPatchAttributesParam(TypedDict, total=False):
    label_text: BrandLibraryTextStylesParam | None
    input_text: BrandLibraryTextStylesParam | None
    placeholder_text: BrandLibraryTextStylesParam | None
    background_color: str | None
    border_color: str | None
    focus_border_color: str | None
    corner_radius: int | None
    input_field_height: int | None


class UpdateBrandFormDefaultAttributes(TypedDict, total=False):
    heading_text: BrandLibraryTextStylesParam | None
    body_text: BrandLibraryTextStylesParam | None
    input: BrandFormInputPatchAttributesParam | None
    background_color: str | None
    corner_radius: int | None


UpdateBrandFormDefaultRelationships = TypedDict(
    "UpdateBrandFormDefaultRelationships",
    {"brand-button": "str", "secondary-brand-button": "str"},
    total=False,
)
