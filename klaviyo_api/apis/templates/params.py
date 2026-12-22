# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CloneTemplateAttributes(TypedDict, total=False):
    name: str | None


class CloneUniversalContentAttributes(TypedDict, total=False):
    id: Required[str]
    name: str | None


class BodyPropertiesParam(TypedDict, total=False):
    id: str | None
    css_class: str | None


class BodyStylesParam(TypedDict, total=False):
    background_color: str | None
    width: int | None


class SectionPropertiesParam(TypedDict, total=False):
    is_ai_generated: bool | None
    is_prebuilt_content: bool | None


class ContentRepeatV1Param(TypedDict, total=False):
    repeat_for: Required[str]
    item_alias: Required[str]


class VisibilityParam(TypedDict, total=False):
    check: str | None
    definition: str | None
    is_code_only: bool | None


class VariationParam(TypedDict, total=False):
    group_key: Required[str]
    name: str | None


class DisplayOptionsParam(TypedDict, total=False):
    show_on: Literal["all", "desktop", "mobile"] | None
    content_repeat: ContentRepeatV1Param | None
    visibility: VisibilityParam | None
    layout_type: str | None
    layout_config: Mapping[str, Any] | None
    variation: VariationParam | None


class SectionStylesParam(TypedDict, total=False):
    background_asset_id: str | None
    background_color: str | None
    background_format: Literal["auto", "contain", "cover", "initial", "repeat"] | None
    background_image_full_width: bool | None
    background_position: (
        Literal[
            "center-bottom",
            "center-center",
            "center-top",
            "left-bottom",
            "left-center",
            "left-top",
            "right-bottom",
            "right-center",
            "right-top",
        ]
        | None
    )
    background_repeat: bool | None
    background_url: str | None
    border_color: str | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    column_align: Literal["baseline", "bottom", "middle", "top"] | None
    column_direction: Literal["ltr", "no-stack", "rtl"] | None
    content_color: str | None
    content_color_type: Literal["none", "section", "template"] | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    stack_on_mobile: bool | None


class SectionDataParam(TypedDict, total=False):
    properties: Required[SectionPropertiesParam]
    display_options: Required[DisplayOptionsParam]
    styles: Required[SectionStylesParam]


class RowStylesParam(TypedDict, total=False):
    column_layout: (
        Literal[
            "1-column-full-width",
            "2-columns-25%-75%",
            "2-columns-33%-67%",
            "2-columns-67%-33%",
            "2-columns-75%-25%",
            "2-columns-equal-width",
            "3-columns-25%-25%-50%",
            "3-columns-25%-50%-25%",
            "3-columns-50%-25%-25%",
            "3-columns-equal-width",
            "4-columns-equal-width",
        ]
        | None
    )


class RowDataParam(TypedDict, total=False):
    styles: Required[RowStylesParam]


class ButtonBlockPropertiesParam(TypedDict, total=False):
    href: str | None


class ButtonBlockStylesParam(TypedDict, total=False):
    background_color: str | None
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_color: str | None
    border_radius: int | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    color: str | None
    drop_shadow_color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    letter_spacing: int | None
    mobile_stretch_content: bool | None
    stretch: bool | None
    text_align: Literal["center", "left", "right"] | None
    text_decoration: str | None


class ButtonBlockDataParam(TypedDict, total=False):
    content: Required[str | None]
    properties: Required[ButtonBlockPropertiesParam]
    display_options: Required[DisplayOptionsParam]
    styles: Required[ButtonBlockStylesParam]


class ButtonBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["button"]]
    data: Required[ButtonBlockDataParam | None]


class CouponBlockPropertiesParam(TypedDict, total=False):
    coupon_id: str | None
    coupon: str | None
    header_enabled: bool | None
    href: str | None


class CouponBlockStylesParam(TypedDict, total=False):
    background_color: str | None
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_color: str | None
    border_radius: int | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    header_font_family: str | None
    header_font_size: int | None
    header_padding_bottom: int | None
    header_padding_left: int | None
    header_padding_right: int | None
    header_padding_top: int | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    letter_spacing: int | None
    mobile_stretch_content: bool | None
    stretch: bool | None
    text_align: Literal["center", "left", "right"] | None
    text_decoration: str | None


class CouponBlockDataParam(TypedDict, total=False):
    content: Required[str | None]
    properties: Required[CouponBlockPropertiesParam]
    display_options: Required[DisplayOptionsParam]
    styles: Required[CouponBlockStylesParam]


class CouponBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["coupon"]]
    data: Required[CouponBlockDataParam | None]


class DropShadowBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    mobile_stretch_content: bool | None
    shadow_color: Literal["dark", "light", "medium"] | None


class DropShadowBlockDataParam(TypedDict, total=False):
    display_options: Required[DisplayOptionsParam]
    styles: Required[DropShadowBlockStylesParam]


class DropShadowBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["drop_shadow"]]
    data: Required[DropShadowBlockDataParam | None]


class HeaderBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_color: str | None
    border_radius: int | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    color: str | None
    desktop_layout: Literal["centered", "inline", "links", "stacked"] | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    item_align: Literal["center", "left", "right"] | None
    item_spacing: int | None
    item_spacing_type: Literal["auto", "manual"] | None
    letter_spacing: int | None
    logo_align: Literal["center", "left", "right"] | None
    logo_link_spacing: int | None
    mobile_layout: (
        Literal["inline", "links", "links-stacked", "logo-stacked", "stacked"] | None
    )
    mobile_spacing: int | None
    mobile_wrap: bool | None
    text_decoration: str | None
    vertical_align: Literal["baseline", "bottom", "middle", "top"] | None


class HeaderBlockDataParam(TypedDict, total=False):
    display_options: Required[DisplayOptionsParam]
    styles: Required[HeaderBlockStylesParam]


class HeaderLinkSubBlockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["header_link_bar_button"]]
    background_color: str | None
    content: str | None
    drop_shadow_color: str | None
    href: str | None
    show_on: Literal["all", "desktop", "mobile"] | None


class HeaderImageSubBlockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["header_link_bar_image"]]
    alt_text: str | None
    asset_id: str | None
    background_color: str | None
    height: int | None
    href: str | None
    max_width: int | None
    show_on: Literal["all", "desktop", "mobile"] | None
    src: str | None
    width: int | None


class HeaderLogoSubBlockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["header_link_bar_logo"]]
    alt_text: str | None
    asset_id: str | None
    height: int | None
    href: str | None
    max_width: int | None
    show_on: Literal["all", "desktop", "mobile"] | None
    src: str | None
    width: int | None


class HeaderBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["header"]]
    data: Required[HeaderBlockDataParam | None]
    subblocks: (
        Sequence[
            HeaderLinkSubBlockParam | HeaderImageSubBlockParam | HeaderLogoSubBlockParam
        ]
        | None
    )


class HorizontalRuleBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_color: str | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    mobile_stretch_content: bool | None


class HorizontalRuleBlockDataParam(TypedDict, total=False):
    display_options: Required[DisplayOptionsParam]
    styles: Required[HorizontalRuleBlockStylesParam]


class HorizontalRuleBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["horizontal_rule"]]
    data: Required[HorizontalRuleBlockDataParam | None]


class HTMLBlockDataV1Param(TypedDict, total=False):
    content: Required[str]
    display_options: Required[DisplayOptionsParam]


class HTMLBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["html"]]
    data: Required[HTMLBlockDataV1Param]


class ImageBlockCroppingPropertiesParam(TypedDict, total=False):
    aspect_ratio: str | None
    asset_id: str | None
    height: int | None
    src: str | None
    width: int | None
    x: int | None
    y: int | None


class StaticImageBlockPropertiesParam(TypedDict, total=False):
    dynamic: Required[Literal[False] | None]
    alt_text: str | None
    asset_id: str | None
    cropping_properties: ImageBlockCroppingPropertiesParam | None
    href: str | None
    src: str | None


class DynamicImageBlockPropertiesParam(TypedDict, total=False):
    dynamic: Required[Literal[True]]
    alt_text: str | None
    href: str | None
    src: str | None


class ImageBlockStylesParam(TypedDict, total=False):
    align: Literal["center", "left", "right"] | None
    background_color: str | None
    block_background_color: str | None
    block_border_color: str | None
    block_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    block_border_width: int | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_radius: int | None
    full_width_mobile: bool | None
    height: int | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    max_width: int | None
    mobile_stretch_content: bool | None
    width: int | None


class ImageBlockDataParam(TypedDict, total=False):
    properties: Required[
        StaticImageBlockPropertiesParam | DynamicImageBlockPropertiesParam
    ]
    display_options: Required[DisplayOptionsParam]
    styles: Required[ImageBlockStylesParam]


class ImageBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["image"]]
    data: Required[ImageBlockDataParam | None]


class StaticProductBlockPropertiesParam(TypedDict, total=False):
    is_ai_generated: bool | None
    is_prebuilt_content: bool | None
    item_subtype_id: int | None
    show_button: bool | None
    show_original_price: bool | None
    show_price: bool | None
    show_rating: bool | None
    show_rating_count: bool | None
    show_title: bool | None
    show_title_links: bool | None
    title_placeholder: str | None
    dynamic: Required[Literal[False] | None]
    show_description: bool | None
    localize_for_recipient: bool | None
    language: str | None
    region: str | None


class DynamicProductBlockPropertiesParam(TypedDict, total=False):
    is_ai_generated: bool | None
    is_prebuilt_content: bool | None
    item_subtype_id: int | None
    show_button: bool | None
    show_original_price: bool | None
    show_price: bool | None
    show_rating: bool | None
    show_rating_count: bool | None
    show_title: bool | None
    show_title_links: bool | None
    title_placeholder: str | None
    dynamic: Required[Literal[True]]
    button_text: str | None
    feed: str | None
    feed_offset: int | None
    is_nbp: bool | None


class ProductBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    button_alignment: Literal["center", "left", "right"] | None
    button_background_color: str | None
    button_border_color: str | None
    button_border_radius: int | None
    button_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    button_border_width: int | None
    button_drop_shadow_color: str | None
    button_font_color: str | None
    button_font_family: str | None
    button_font_size: int | None
    button_font_style: Literal["italic", "normal"] | None
    button_font_weight: str | None
    button_letter_spacing: int | None
    button_padding_bottom: int | None
    button_padding_left: int | None
    button_padding_right: int | None
    button_padding_top: int | None
    button_text_decoration: str | None
    description_font_color: str | None
    description_font_family: str | None
    description_font_size: int | None
    description_font_style: Literal["italic", "normal"] | None
    description_font_weight: str | None
    description_letter_spacing: int | None
    description_padding_bottom: int | None
    description_padding_top: int | None
    description_text_decoration: str | None
    item_border_color: str | None
    item_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    item_border_width: int | None
    item_max_height: int | None
    item_padding_bottom: int | None
    item_padding_left: int | None
    item_padding_right: int | None
    item_padding_top: int | None
    item_text_alignment: Literal["center", "left", "right"] | None
    layout: Literal["horizontal", "vertical-left-image", "vertical-right-image"] | None
    num_columns: int | None
    num_rows: int | None
    original_price_font_color: str | None
    original_price_font_family: str | None
    original_price_font_size: int | None
    original_price_font_style: Literal["italic", "normal"] | None
    original_price_font_weight: str | None
    original_price_text_decoration: str | None
    price_font_color: str | None
    price_font_family: str | None
    price_font_size: int | None
    price_font_style: Literal["italic", "normal"] | None
    price_font_weight: str | None
    price_letter_spacing: int | None
    price_padding_bottom: int | None
    price_padding_top: int | None
    price_text_decoration: str | None
    rating_font_color: str | None
    rating_font_family: str | None
    rating_font_size: int | None
    rating_font_style: Literal["italic", "normal"] | None
    rating_font_weight: str | None
    rating_letter_spacing: int | None
    rating_padding_bottom: int | None
    rating_padding_top: int | None
    rating_text_decoration: str | None
    stack_on_mobile: bool | None
    title_font_color: str | None
    title_font_family: str | None
    title_font_size: int | None
    title_font_style: Literal["italic", "normal"] | None
    title_font_weight: str | None
    title_letter_spacing: int | None
    title_padding_bottom: int | None
    title_padding_top: int | None
    title_text_decoration: str | None


class ProductBlockDataParam(TypedDict, total=False):
    properties: Required[
        StaticProductBlockPropertiesParam | DynamicProductBlockPropertiesParam
    ]
    display_options: Required[DisplayOptionsParam]
    styles: Required[ProductBlockStylesParam]


class ProductSubBlockParam(TypedDict, total=False):
    id: str | None
    type: Literal["product"]
    product_id: str | None
    external_id: str | None
    autogenerate_link: bool | None
    button_text: str | None
    description: str | None
    image_url: str | None
    link: str | None
    name: str | None
    original_price: str | None
    price: str | None
    currency_code: str | None
    title: str | None
    url: str | None


class ProductBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["product"]]
    data: Required[ProductBlockDataParam | None]
    subblocks: Sequence[ProductSubBlockParam] | None


class StaticReviewBlockPropertiesParam(TypedDict, total=False):
    show_rating: bool | None
    show_reviewer_name: bool | None
    show_product_name: bool | None
    show_variant_name: bool | None
    show_verified_badge: bool | None
    author_placeholder: str | None
    quote_placeholder: str | None
    product_name_placeholder: str | None
    product_variant_name_placeholder: str | None
    verified_badge_language: (
        Literal[
            "dutch",
            "english",
            "french",
            "german",
            "hungarian",
            "italian",
            "japanese",
            "korean",
            "portuguese",
            "spanish",
        ]
        | None
    )
    dynamic: Required[Literal[False] | None]
    author: str | None
    product_name: str | None
    product_variant_name: str | None
    quote: str | None
    stars: int | None
    verified: bool | None


class DynamicReviewBlockPropertiesParam(TypedDict, total=False):
    show_rating: bool | None
    show_reviewer_name: bool | None
    show_product_name: bool | None
    show_variant_name: bool | None
    show_verified_badge: bool | None
    author_placeholder: str | None
    quote_placeholder: str | None
    product_name_placeholder: str | None
    product_variant_name_placeholder: str | None
    verified_badge_language: (
        Literal[
            "dutch",
            "english",
            "french",
            "german",
            "hungarian",
            "italian",
            "japanese",
            "korean",
            "portuguese",
            "spanish",
        ]
        | None
    )
    dynamic: Required[Literal[True]]
    fallback_options: (
        Literal[
            "high-quality-review",
            "high-quality-review-or-static",
            "no-review",
            "recent",
            "static-only",
        ]
        | None
    )
    fallback_content_type: Literal["full", "quote"] | None
    fallback_review_id: str | None
    product_selection_mode: Literal["automatic", "manual"] | None
    product_id: str | None
    product_event_variable: str | None


class ReviewBlockStylesParam(TypedDict, total=False):
    author_align: Literal["center", "left", "right"] | None
    author_color: str | None
    author_font_family: str | None
    author_font_size: int | None
    author_font_style: Literal["italic", "normal"] | None
    author_font_weight: str | None
    author_letter_spacing: int | None
    author_text_decoration: str | None
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_radius: int | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    empty_star_color: str | None
    layout: (
        Literal[
            "big-quotes",
            "centered-in-quote-bubble",
            "centered-rating-first",
            "centered-review-first",
            "clean",
            "left-aligned",
            "message-bubble",
            "rating-highlight",
            "right-aligned-with-quotation-icon",
            "square",
            "stacked-card",
            "subtle-background",
        ]
        | None
    )
    product_name_align: Literal["center", "left", "right"] | None
    product_name_color: str | None
    product_name_font_family: str | None
    product_name_font_size: int | None
    product_name_font_style: Literal["italic", "normal"] | None
    product_name_font_weight: str | None
    product_name_letter_spacing: int | None
    product_name_text_decoration: str | None
    quote_align: Literal["center", "left", "right"] | None
    quote_color: str | None
    quote_font_family: str | None
    quote_font_size: int | None
    quote_font_style: Literal["italic", "normal"] | None
    quote_font_weight: str | None
    quote_letter_spacing: int | None
    quote_line_height: float | None
    quote_style: Literal["line", "square", "standard"] | None
    quote_text_decoration: str | None
    shadow_color: str | None
    star_color: str | None
    star_size: Literal["large", "medium", "small"] | None
    star_rating_shape: Literal["circle", "heart", "star"] | None
    star_icon_spacing: int | None
    star_alignment: Literal["center", "left", "right"] | None
    text_area_bg_color: str | None
    text_area_border_color: str | None
    verified_color: str | None
    verified_font_family: str | None
    verified_font_size: int | None
    verified_font_style: Literal["italic", "normal"] | None
    verified_font_weight: str | None
    verified_letter_spacing: int | None
    verified_text_decoration: str | None
    verified_badge_color: Literal["dark", "default", "light"] | None
    verified_badge_size: int | None
    verified_badge_style: Literal["badge-and-text", "badge-only", "text-only"] | None


class ReviewBlockDataParam(TypedDict, total=False):
    properties: Required[
        StaticReviewBlockPropertiesParam | DynamicReviewBlockPropertiesParam
    ]
    display_options: Required[DisplayOptionsParam]
    styles: Required[ReviewBlockStylesParam]


class ReviewBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["review"]]
    data: Required[ReviewBlockDataParam | None]


class SocialBlockPropertiesParam(TypedDict, total=False):
    show_labels: bool | None


class SocialBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    icon_align: Literal["center", "left", "right"] | None
    icon_color: Literal["black", "default", "grey", "white"] | None
    icon_size: Literal["large", "medium", "small"] | None
    icon_spacing: int | None
    label_color: str | None
    label_font_family: str | None
    label_font_size: int | None
    label_font_style: Literal["italic", "normal"] | None
    label_text_decoration: str | None
    label_font_weight: str | None
    stack_on_mobile: bool | None


class SocialBlockDataParam(TypedDict, total=False):
    properties: Required[SocialBlockPropertiesParam]
    display_options: Required[DisplayOptionsParam]
    styles: Required[SocialBlockStylesParam]


class SocialIconSubBlockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["social_link_icon"]]
    custom_asset_id: str | None
    custom_src: str | None
    custom_size: int | None
    label: str | None
    link_type: (
        Literal[
            "android",
            "apple",
            "custom",
            "discord",
            "email",
            "facebook",
            "google-plus",
            "instagram",
            "linkedin",
            "pinterest",
            "rss",
            "snapchat",
            "threads",
            "tiktok",
            "twitch",
            "twitter",
            "whatsapp",
            "x-twitter",
            "yelp",
            "youtube",
        ]
        | None
    )
    link_url: str | None


class SocialSpacerSubBlockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["social_link_spacer"]]
    width: int | None


class SocialBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["social"]]
    data: Required[SocialBlockDataParam | None]
    subblocks: Sequence[SocialIconSubBlockParam | SocialSpacerSubBlockParam] | None


class SpacerBlockStylesParam(TypedDict, total=False):
    background_color: str | None
    height: int | None


class SpacerBlockDataParam(TypedDict, total=False):
    display_options: Required[DisplayOptionsParam]
    styles: Required[SpacerBlockStylesParam]


class SpacerBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["spacer"]]
    data: Required[SpacerBlockDataParam | None]


class SplitBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    column_widths: str | None
    mobile_stack_order: Literal["ltr", "no-stack", "rtl"] | None
    padding_in_between: int | None


class SplitBlockDataParam(TypedDict, total=False):
    display_options: Required[DisplayOptionsParam]
    styles: Required[SplitBlockStylesParam]


class TableTextSubBlockParam(TypedDict, total=False):
    content: str | None
    cell_text_align: Literal["center", "left", "right"] | None
    color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    letter_spacing: int | None
    show_on: Literal["all", "desktop", "mobile"] | None
    table_column_width: str | None
    text_decoration: str | None
    id: str | None
    type: Required[Literal["table_text"]]


class TableImageSubBlockParam(TypedDict, total=False):
    dynamic: bool | None
    alt_text: str | None
    asset_id: str | None
    href: str | None
    src: str | None
    width: int | None
    height: int | None
    image_width: int | None
    image_align: Literal["center", "left", "right"] | None
    show_on: Literal["all", "desktop", "mobile"] | None
    table_column_width: str | None
    cell_text_align: Literal["center", "left", "right"] | None
    cropped_asset_id: str | None
    cropped_src: str | None
    cropping_aspect_ratio: str | None
    cropping_height: int | None
    cropping_width: int | None
    cropping_x: int | None
    cropping_y: int | None
    id: str | None
    type: Required[Literal["table_image"]]


class TableHtmlSubBlockParam(TypedDict, total=False):
    content: str | None
    show_on: Literal["all", "desktop", "mobile"] | None
    id: str | None
    type: Required[Literal["table_html"]]


class SplitBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["split"]]
    data: Required[SplitBlockDataParam | None]
    subblocks: (
        Sequence[
            TableTextSubBlockParam | TableImageSubBlockParam | TableHtmlSubBlockParam
        ]
        | None
    )


class StaticTableBlockPropertiesParam(TypedDict, total=False):
    dynamic: Required[Literal[False] | None]
    num_columns: int | None
    show_headers: bool | None


class DynamicTableBlockPropertiesParam(TypedDict, total=False):
    dynamic: Required[Literal[True]]
    num_columns: int | None
    row_content_repeat: ContentRepeatV1Param | None
    show_headers: bool | None
    show_fallback_content: bool | None
    show_static_row: bool | None


class TableBlockStylesParam(TypedDict, total=False):
    block_background_color: str | None
    block_border_color: str | None
    block_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    block_border_width: int | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    cell_horizontal_border_color: str | None
    cell_horizontal_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    cell_horizontal_border_width: int | None
    cell_padding_bottom: int | None
    cell_padding_left: int | None
    cell_padding_right: int | None
    cell_padding_top: int | None
    cell_vertical_align: Literal["baseline", "bottom", "middle", "top"] | None
    cell_vertical_border_color: str | None
    cell_vertical_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    cell_vertical_border_width: int | None
    header_background_color: str | None
    header_font_color: str | None
    header_font_family: str | None
    header_font_size: int | None
    header_font_style: Literal["italic", "normal"] | None
    header_font_weight: str | None
    header_letter_spacing: int | None
    header_line_height: float | None
    header_padding_bottom: int | None
    header_padding_left: int | None
    header_padding_right: int | None
    header_padding_top: int | None
    header_text_decoration: str | None
    table_background_color: str | None
    table_font_color: str | None
    table_font_family: str | None
    table_font_size: int | None
    table_text_align: Literal["center", "left", "right"] | None
    use_legacy_mobile_padding: bool | None


class TableBlockDataParam(TypedDict, total=False):
    properties: Required[
        StaticTableBlockPropertiesParam | DynamicTableBlockPropertiesParam
    ]
    display_options: Required[DisplayOptionsParam]
    styles: Required[TableBlockStylesParam]


class TableHeaderSubBlockParam(TypedDict, total=False):
    content: str | None
    cell_text_align: Literal["center", "left", "right"] | None
    color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    letter_spacing: int | None
    show_on: Literal["all", "desktop", "mobile"] | None
    table_column_width: str | None
    text_decoration: str | None
    id: str | None
    type: Required[Literal["table_header"]]


class TableFallbackHtmlSubBlockParam(TypedDict, total=False):
    content: str | None
    show_on: Literal["all", "desktop", "mobile"] | None
    id: str | None
    type: Required[Literal["table_fallback_html"]]


class TableFallbackImageSubBlockParam(TypedDict, total=False):
    dynamic: bool | None
    alt_text: str | None
    asset_id: str | None
    href: str | None
    src: str | None
    width: int | None
    height: int | None
    image_width: int | None
    image_align: Literal["center", "left", "right"] | None
    show_on: Literal["all", "desktop", "mobile"] | None
    table_column_width: str | None
    cell_text_align: Literal["center", "left", "right"] | None
    cropped_asset_id: str | None
    cropped_src: str | None
    cropping_aspect_ratio: str | None
    cropping_height: int | None
    cropping_width: int | None
    cropping_x: int | None
    cropping_y: int | None
    id: str | None
    type: Required[Literal["table_fallback_image"]]


class TableFallbackTextSubBlockParam(TypedDict, total=False):
    content: str | None
    cell_text_align: Literal["center", "left", "right"] | None
    color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    letter_spacing: int | None
    show_on: Literal["all", "desktop", "mobile"] | None
    table_column_width: str | None
    text_decoration: str | None
    id: str | None
    type: Required[Literal["table_fallback_text"]]


class TableBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["table"]]
    data: Required[TableBlockDataParam | None]
    subblocks: (
        Sequence[
            TableHeaderSubBlockParam
            | TableHtmlSubBlockParam
            | TableImageSubBlockParam
            | TableTextSubBlockParam
            | TableFallbackHtmlSubBlockParam
            | TableFallbackImageSubBlockParam
            | TableFallbackTextSubBlockParam
        ]
        | None
    )


class TextBlockStylesV1Param(TypedDict, total=False):
    background_color: str | None
    block_background_color: str | None
    block_border_color: str | None
    block_border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    block_border_width: int | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    color: str | None
    extra_css_class: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    letter_spacing: int | None
    line_height: float | None
    mobile_stretch_content: bool | None
    text_align: Literal["center", "left", "right"] | None
    text_decoration: str | None
    text_table_layout: Literal["auto", "fixed", "inherit", "initial"] | None


class TextBlockDataV1Param(TypedDict, total=False):
    content: Required[str]
    display_options: Required[DisplayOptionsParam]
    styles: Required[TextBlockStylesV1Param]


class TextBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["text"]]
    data: Required[TextBlockDataV1Param]


class VideoBlockPropertiesParam(TypedDict, total=False):
    raw_asset_id: str | None
    src_asset_id: str | None
    alt_text: str | None
    href: str | None
    overlay_toggle: bool | None
    raw_src: str | None
    src: str | None


class VideoBlockStylesParam(TypedDict, total=False):
    align: Literal["center", "left", "right"] | None
    background_color: str | None
    block_background_color: str | None
    block_padding_bottom: int | None
    block_padding_left: int | None
    block_padding_right: int | None
    block_padding_top: int | None
    border_color: str | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    full_width_mobile: bool | None
    height: int | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    max_width: int | None
    mobile_stretch_content: bool | None
    width: int | None


class VideoBlockDataParam(TypedDict, total=False):
    properties: Required[VideoBlockPropertiesParam]
    display_options: Required[DisplayOptionsParam]
    styles: Required[VideoBlockStylesParam]


class VideoBlockV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["block"]]
    type: Required[Literal["video"]]
    data: Required[VideoBlockDataParam | None]


class ColumnV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    data: Mapping[str, Any] | None
    blocks: (
        Sequence[
            ButtonBlockV1Param
            | CouponBlockV1Param
            | DropShadowBlockV1Param
            | HeaderBlockV1Param
            | HorizontalRuleBlockV1Param
            | HTMLBlockV1Param
            | ImageBlockV1Param
            | ProductBlockV1Param
            | ReviewBlockV1Param
            | SocialBlockV1Param
            | SpacerBlockV1Param
            | SplitBlockV1Param
            | TableBlockV1Param
            | TextBlockV1Param
            | VideoBlockV1Param
        ]
        | None
    )


class RowV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    data: Required[RowDataParam]
    columns: Sequence[ColumnV1Param] | None


class SectionV1Param(TypedDict, total=False):
    id: str | None
    data_id: str | None
    universal_id: str | None
    content_type: Required[Literal["section"]]
    type: Required[Literal["section"]]
    data: Required[SectionDataParam]
    rows: Sequence[RowV1Param] | None


class BodyParam(TypedDict, total=False):
    id: str | None
    properties: Required[BodyPropertiesParam]
    styles: Required[BodyStylesParam]
    sections: Sequence[SectionV1Param] | None


class BaseStylePropertiesParam(TypedDict, total=False):
    currency: str | None
    currency_set_on_template: bool | None
    disable_websafe_fonts: bool | None
    is_user_draggable: bool | None
    mobile_optimizations: bool | None
    tip_tap_enabled: bool | None


class BaseStyleStylesParam(TypedDict, total=False):
    background_asset_id: str | None
    background_format: Literal["auto", "contain", "cover", "initial", "repeat"] | None
    background_position: (
        Literal[
            "center-bottom",
            "center-center",
            "center-top",
            "left-bottom",
            "left-center",
            "left-top",
            "right-bottom",
            "right-center",
            "right-top",
        ]
        | None
    )
    background_repeat: bool | None
    background_url: str | None
    border_color: str | None
    border_radius: int | None
    border_style: (
        Literal[
            "dashed", "dotted", "groove", "inset", "none", "outset", "ridge", "solid"
        ]
        | None
    )
    border_width: int | None
    content_background_color: str | None
    inner_padding_bottom: int | None
    inner_padding_left: int | None
    inner_padding_right: int | None
    inner_padding_top: int | None
    margin_top: int | None


class BaseStyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["base-styles"]]
    properties: Required[BaseStylePropertiesParam]
    styles: Required[BaseStyleStylesParam]


class TextStyleStylesParam(TypedDict, total=False):
    color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    letter_spacing: int | None
    line_height: float | None
    mobile_font_size: int | None
    mobile_line_height: float | None
    text_align: Literal["center", "left", "right"] | None
    text_decoration: str | None


class TextStyleV1Param(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["text-styles"]]
    styles: Required[TextStyleStylesParam]


class HeadingStyleStylesParam(TypedDict, total=False):
    color: str | None
    font_family: str | None
    font_size: int | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    letter_spacing: int | None
    line_height: float | None
    margin_bottom: int | None
    mobile_font_size: int | None
    mobile_line_height: float | None
    text_align: Literal["center", "left", "right"] | None
    text_decoration: str | None


class Heading1StyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["heading-1-styles"]]
    styles: Required[HeadingStyleStylesParam]


class Heading2StyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["heading-2-styles"]]
    styles: Required[HeadingStyleStylesParam]


class Heading3StyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["heading-3-styles"]]
    styles: Required[HeadingStyleStylesParam]


class Heading4StyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["heading-4-styles"]]
    styles: Required[HeadingStyleStylesParam]


class LinkStyleStylesParam(TypedDict, total=False):
    color: str | None
    font_style: Literal["italic", "normal"] | None
    font_weight: str | None
    text_decoration: str | None


class LinkStyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["link-styles"]]
    styles: Required[LinkStyleStylesParam]


class MobileStylePropertiesParam(TypedDict, total=False):
    mobile_padding_override: bool | None


class MobileStyleStylesParam(TypedDict, total=False):
    mobile_block_padding_left: int | None
    mobile_block_padding_right: int | None
    mobile_margin: int | None
    mobile_padding_bottom: int | None
    mobile_padding_left: int | None
    mobile_padding_right: int | None
    mobile_padding_top: int | None


class MobileStyleParam(TypedDict, total=False):
    id: str | None
    style_type: Required[Literal["mobile-styles"]]
    properties: Required[MobileStylePropertiesParam]
    styles: Required[MobileStyleStylesParam]


class TemplateDefinitionParam(TypedDict, total=False):
    id: str | None
    template_id: str | None
    body: Required[BodyParam]
    styles: Required[
        Sequence[
            BaseStyleParam
            | TextStyleV1Param
            | Heading1StyleParam
            | Heading2StyleParam
            | Heading3StyleParam
            | Heading4StyleParam
            | LinkStyleParam
            | MobileStyleParam
        ]
    ]


class CreateTemplateAttributes(TypedDict, total=False):
    name: Required[str]
    editor_type: Required[str]
    html: str | None
    definition: TemplateDefinitionParam | None
    text: str | None
    amp: str | None


CreateTemplateConversionJobRelationships = TypedDict(
    "CreateTemplateConversionJobRelationships",
    {"source-template": "Required[str]"},
    total=False,
)


class CreateTemplatePreviewSendJobAttributes(TypedDict, total=False):
    recipients: Required[list[str] | tuple[str, ...]]
    context: Mapping[str, Any] | None


class CreateTemplatePreviewSendJobRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    template: Required[str]
    profile: str


class CreateUniversalContentAttributes(TypedDict, total=False):
    name: Required[str]
    definition: Required[
        ButtonBlockV1Param
        | CouponBlockV1Param
        | DropShadowBlockV1Param
        | HeaderBlockV1Param
        | HorizontalRuleBlockV1Param
        | HTMLBlockV1Param
        | ImageBlockV1Param
        | ProductBlockV1Param
        | ReviewBlockV1Param
        | SocialBlockV1Param
        | SpacerBlockV1Param
        | SplitBlockV1Param
        | TableBlockV1Param
        | TextBlockV1Param
        | VideoBlockV1Param
        | SectionV1Param
    ]


class RenderTemplateAttributes(TypedDict, total=False):
    context: Required[Mapping[str, Any]]


class UpdateTemplateAttributes(TypedDict, total=False):
    name: str | None
    html: str | None
    definition: TemplateDefinitionParam | None
    text: str | None
    amp: str | None


class UpdateUniversalContentAttributes(TypedDict, total=False):
    name: str | None
    definition: (
        ButtonBlockV1Param
        | CouponBlockV1Param
        | DropShadowBlockV1Param
        | HeaderBlockV1Param
        | HorizontalRuleBlockV1Param
        | HTMLBlockV1Param
        | ImageBlockV1Param
        | ProductBlockV1Param
        | ReviewBlockV1Param
        | SocialBlockV1Param
        | SpacerBlockV1Param
        | SplitBlockV1Param
        | TableBlockV1Param
        | TextBlockV1Param
        | VideoBlockV1Param
        | SectionV1Param
        | None
    )
