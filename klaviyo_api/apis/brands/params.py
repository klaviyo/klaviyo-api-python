# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class BrandLibraryButtonStylesParam(TypedDict, total=False):
    background_color: Required[str]
    border_radius: Required[int]
    box_shadow: Required[str]
    is_shadow_active: bool


class BorderStylesParam(TypedDict, total=False):
    border_color: Required[str]
    border_style: Required[Literal["dashed", "dotted", "solid"]]
    border_width: Required[int]
    is_border_active: bool


class SpacingStylesParam(TypedDict, total=False):
    padding_top: Required[int]
    padding_right: Required[int]
    padding_bottom: Required[int]
    padding_left: Required[int]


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


class CreateBrandButtonAttributes(TypedDict, total=False):
    style: Required[BrandLibraryButtonStylesParam]
    border: Required[BorderStylesParam]
    spacing: Required[SpacingStylesParam]
    text: Required[BrandLibraryTextStylesParam]
    name: str | None
    is_primary: bool | None
    preview_page_hex: str | None


class ColorParam(TypedDict, total=False):
    hex: Required[str]
    name: Required[str]


class CreateBrandColorAttributes(TypedDict, total=False):
    name: str | None
    colors: Sequence[ColorParam] | None


class CreateBrandLogoAttributes(TypedDict, total=False):
    width: int | None
    height: int | None
    alt_text: str | None
    link_url: str | None
    name: str | None


class CreateBrandLogoRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    image: str


class FirstPartySocialLinkParam(TypedDict, total=False):
    link_url: Required[str]
    platform: Required[Literal["x_twitter"]]


class CustomSocialLinkParam(TypedDict, total=False):
    link_url: Required[str]
    platform: Required[Literal["custom"]]
    asset_id: int | None
    asset_url: str | None
    width: int | None
    height: int | None


class CreateBrandSocialGroupAttributes(TypedDict, total=False):
    social_links: Required[Sequence[FirstPartySocialLinkParam | CustomSocialLinkParam]]
    name: str | None


class UpdateBrandButtonAttributes(TypedDict, total=False):
    name: str | None
    is_primary: bool | None
    style: BrandLibraryButtonStylesParam | None
    border: BorderStylesParam | None
    spacing: SpacingStylesParam | None
    text: BrandLibraryTextStylesParam | None
    preview_page_hex: str | None


class UpdateBrandColorAttributes(TypedDict, total=False):
    name: str | None
    colors: Sequence[ColorParam] | None


class LinkTextStylesParam(TypedDict, total=False):
    color: Required[str]
    font_size: int | None
    font_style: Required[Literal["italic", "normal"]]
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    font_family: str | None
    letter_spacing: str | int | None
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


class BrandEmailBodyPatchAttributesParam(TypedDict, total=False):
    background_color: str | None
    body_background_color: str | None
    text: BrandLibraryTextStylesParam | None
    h1_text: BrandLibraryTextStylesParam | None
    h2_text: BrandLibraryTextStylesParam | None
    h3_text: BrandLibraryTextStylesParam | None
    h4_text: BrandLibraryTextStylesParam | None
    link_text: LinkTextStylesParam | None


class EmailHeaderLinkParam(TypedDict, total=False):
    text: Required[str]
    url: Required[str]


class BrandEmailHeaderPatchAttributesParam(TypedDict, total=False):
    background_color: str | None
    links: Sequence[EmailHeaderLinkParam] | None
    link_text: LinkTextStylesParam | None
    logo_max_width: int | None


class BrandEmailFooterPatchAttributesParam(TypedDict, total=False):
    background_color: str | None
    text: BrandLibraryTextStylesParam | None
    link_text: LinkTextStylesParam | None
    social_group_color: Literal["black", "default", "grey", "white"] | None


class UpdateBrandEmailDefaultAttributes(TypedDict, total=False):
    body: BrandEmailBodyPatchAttributesParam | None
    header: BrandEmailHeaderPatchAttributesParam | None
    footer: BrandEmailFooterPatchAttributesParam | None


UpdateBrandEmailDefaultRelationships = TypedDict(
    "UpdateBrandEmailDefaultRelationships",
    {"brand-button": "str", "brand-logo": "str", "brand-social-group": "str"},
    total=False,
)


class UpdateBrandLogoAttributes(TypedDict, total=False):
    width: int | None
    height: int | None
    alt_text: str | None
    link_url: str | None
    name: str | None


class UpdateBrandLogoRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    image: str


class UpdateBrandSocialGroupAttributes(TypedDict, total=False):
    name: str | None
    social_links: Sequence[FirstPartySocialLinkParam | CustomSocialLinkParam] | None


class BrandVoiceDescriptorParam(TypedDict, total=False):
    name: Required[str]
    description: Required[str]
    user_modified: bool


class UpdateBrandVoiceAttributes(TypedDict, total=False):
    tone_descriptors: Sequence[BrandVoiceDescriptorParam] | None
    language_patterns: Sequence[BrandVoiceDescriptorParam] | None
