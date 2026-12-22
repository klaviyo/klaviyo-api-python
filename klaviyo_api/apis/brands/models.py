from __future__ import annotations
from enum import Enum, IntEnum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class AgentHints(KlaviyoModel):
    """
    Optional hints emitted by the API for agent callers
    """

    next_steps: Annotated[
        list[str] | None,
        Field(
            description="Suggested follow-up actions for agents to take after this response"
        ),
    ] = None


class BorderStylesBorderStyle(OpenStrEnum):
    """
    Border style.
    """

    dashed = "dashed"
    dotted = "dotted"
    solid = "solid"


class BorderStyles(KlaviyoModel):
    border_color: str
    border_style: Annotated[
        BorderStylesBorderStyle,
        Field(description="Border style.", title="BorderStylesBorderStyle"),
    ]
    border_width: int
    is_border_active: bool | None = False


class BrandButtonEnum(RootModel[Literal["brand-button"]]):
    root: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")]


class BrandButtonResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    id: str


class BrandEmailDefaultPartialUpdateQueryRelationshipsBrandButton(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        BrandButtonResourceIdentifier, Field(title="BrandButtonResourceIdentifier")
    ]


class BrandEmailFooterSocialGroupColor(OpenStrEnum):
    """
    Color treatment to apply to social-group icons in the footer (`black`, `default`, `grey`, or `white`).
    """

    black = "black"
    default = "default"
    grey = "grey"
    white = "white"


class BrandLibraryButtonStyles(KlaviyoModel):
    background_color: str
    border_radius: int
    box_shadow: str
    is_shadow_active: bool | None = False


class BrandLibraryTextStylesFontStyle(OpenStrEnum):
    """
    Font style.
    """

    italic = "italic"
    normal = "normal"


class FontWeight(IntEnum):
    """
    Font weight.
    """

    integer_100 = 100
    integer_200 = 200
    integer_300 = 300
    integer_400 = 400
    integer_500 = 500
    integer_600 = 600
    integer_700 = 700
    integer_800 = 800
    integer_900 = 900


class BrandLibraryTextStylesTextDecoration(OpenStrEnum):
    """
    Text decoration.
    """

    empty = ""
    line_through = "line-through"
    line_through_underline = "line-through underline"
    none_ = "none"
    underline = "underline"
    underline_line_through = "underline line-through"


class BrandLibraryTextStyles(KlaviyoModel):
    color: str
    font_size: int
    font_style: Annotated[
        BrandLibraryTextStylesFontStyle,
        Field(description="Font style.", title="BrandLibraryTextStylesFontStyle"),
    ]
    font_family: str
    font_weight: Annotated[FontWeight, Field(description="Font weight.")]
    letter_spacing: str | int
    text_decoration: Annotated[
        BrandLibraryTextStylesTextDecoration,
        Field(
            description="Text decoration.", title="BrandLibraryTextStylesTextDecoration"
        ),
    ]


class BrandLogoCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    width: Annotated[int | None, Field(description="Rendered width in pixels.")] = None
    height: Annotated[int | None, Field(description="Rendered height in pixels.")] = (
        None
    )
    alt_text: Annotated[
        str | None, Field(description="Accessibility alt-text for screen readers.")
    ] = None
    link_url: Annotated[
        str | None,
        Field(description="Destination URL when the logo is clicked in an email."),
    ] = None
    name: Annotated[
        str | None, Field(description="Human-readable name for this logo.")
    ] = None


class BrandLogoEnum(RootModel[Literal["brand-logo"]]):
    root: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")]


class BrandLogoPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    width: int | None = None
    height: int | None = None
    alt_text: str | None = None
    link_url: str | None = None
    name: str | None = None


class BrandLogoResponseAttributes(KlaviyoModel):
    width: Annotated[
        int | None, Field(description="Rendered width in pixels.", examples=[200])
    ] = None
    height: Annotated[
        int | None, Field(description="Rendered height in pixels.", examples=[60])
    ] = None
    alt_text: Annotated[
        str | None,
        Field(
            description="Accessibility alt-text for screen readers.",
            examples=["Company logo"],
        ),
    ] = None
    link_url: Annotated[
        str | None,
        Field(
            description="Destination URL when the logo is clicked in an email.",
            examples=["https://example.com"],
        ),
    ] = None
    name: Annotated[
        str | None,
        Field(description="Human-readable name for this logo.", examples=["Main logo"]),
    ] = None


class BrandSocialGroupEnum(RootModel[Literal["brand-social-group"]]):
    root: Annotated[Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")]


class BrandVoiceDescriptor(KlaviyoModel):
    name: str
    description: str
    user_modified: bool | None = False


class BrandVoicePartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    tone_descriptors: Annotated[
        list[BrandVoiceDescriptor] | None,
        Field(
            description="Tone descriptors to set on the brand voice. Replaces the existing list."
        ),
    ] = None
    language_patterns: Annotated[
        list[BrandVoiceDescriptor] | None,
        Field(
            description="Language patterns to set on the brand voice. Replaces the existing list."
        ),
    ] = None


class BrandVoicePartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-voice"], Field(title="BrandVoiceEnum")] = (
        "brand-voice"
    )
    id: Annotated[
        str | None,
        Field(
            description="The company ID. Must match the authenticated account.",
            examples=["abc123"],
        ),
    ] = None
    attributes: Annotated[
        BrandVoicePartialUpdateQueryAttributes,
        Field(title="BrandVoicePartialUpdateQueryAttributes"),
    ]


class BrandVoiceResponseAttributes(KlaviyoModel):
    version: Annotated[
        str,
        Field(
            description="The version identifier of this brand voice.", examples=["v1"]
        ),
    ]
    tone_descriptors: Annotated[
        list[BrandVoiceDescriptor],
        Field(description="Tone descriptors that characterize the brand voice."),
    ]
    language_patterns: Annotated[
        list[BrandVoiceDescriptor],
        Field(description="Language patterns that characterize the brand voice."),
    ]


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class Color(KlaviyoModel):
    hex: str
    name: str


class CustomSocialLink(KlaviyoModel):
    link_url: str
    platform: Annotated[Literal["custom"], Field(title="CustomSocialLinkPlatform")]
    asset_id: int | None = None
    asset_url: str | None = None
    width: int | None = None
    height: int | None = None


class EmailHeaderLink(KlaviyoModel):
    text: str
    url: str


class FirstPartySocialLink(KlaviyoModel):
    link_url: str
    platform: Annotated[
        Literal["x_twitter"], Field(title="FirstPartySocialLinkPlatform")
    ]


class ImageEnum(RootModel[Literal["image"]]):
    root: Annotated[Literal["image"], Field(title="ImageEnum")]


class ImageResponseAttributes(KlaviyoModel):
    name: str
    image_url: str
    format: str
    size: int
    hidden: bool
    updated_at: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]


class LinkTextStyles(KlaviyoModel):
    color: str
    font_size: int | None = None
    font_style: Annotated[
        BrandLibraryTextStylesFontStyle,
        Field(description="Font style.", title="LinkTextStylesFontStyle"),
    ]
    font_weight: Annotated[FontWeight | None, Field(description="Font weight.")] = None
    font_family: str | None = None
    letter_spacing: str | int | None = None
    text_decoration: Annotated[
        BrandLibraryTextStylesTextDecoration,
        Field(description="Text decoration.", title="LinkTextStylesTextDecoration"),
    ]


class Links(KlaviyoModel):
    self: str


class PatchBrandColorResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(
            description="Human-readable name for this color group (palette).",
            examples=["Primary"],
        ),
    ] = None
    colors: Annotated[
        list[Color] | None,
        Field(description="Ordered list of named hex colors in this group."),
    ] = None


class PatchBrandColorResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-color"], Field(title="BrandColorEnum")] = (
        "brand-color"
    )
    id: Annotated[
        str, Field(description="The ID of the brand color group.", examples=["42"])
    ]
    attributes: Annotated[
        PatchBrandColorResponseAttributes,
        Field(title="PatchBrandColorResponseAttributes"),
    ]
    links: Links


class BrandLogoResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")] = "brand-logo"
    id: str


class BrandSocialGroupResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")
    ] = "brand-social-group"
    id: str


class PatchBrandLogoResponseAttributes(BrandLogoResponseAttributes):
    pass


class ImageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["image"], Field(title="ImageEnum")] = "image"
    id: str


class PatchBrandSocialGroupResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(
            description="Human-readable name for this social group.",
            examples=["Footer socials"],
        ),
    ] = None
    social_links: Annotated[
        list[
            FirstPartySocialLink
            | CustomSocialLink
            | Annotated[UnknownVariant, KnownKinds("platform", "custom", "x_twitter")]
        ]
        | None,
        Field(description="Ordered list of social links."),
    ] = None


class PatchBrandSocialGroupResponseData(KlaviyoModel):
    type: Annotated[
        Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")
    ] = "brand-social-group"
    id: Annotated[
        str, Field(description="The ID of the brand social group.", examples=["42"])
    ]
    attributes: Annotated[
        PatchBrandSocialGroupResponseAttributes,
        Field(title="PatchBrandSocialGroupResponseAttributes"),
    ]
    links: Links


class PatchBrandVoiceResponseAttributes(BrandVoiceResponseAttributes):
    pass


class PatchBrandVoiceResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-voice"], Field(title="BrandVoiceEnum")] = (
        "brand-voice"
    )
    id: Annotated[
        str,
        Field(
            description="The company ID this brand voice belongs to.",
            examples=["abc123"],
        ),
    ]
    attributes: Annotated[
        PatchBrandVoiceResponseAttributes,
        Field(title="PatchBrandVoiceResponseAttributes"),
    ]
    links: Links


class PostBrandColorResponseAttributes(PatchBrandColorResponseAttributes):
    pass


class PostBrandColorResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-color"], Field(title="BrandColorEnum")] = (
        "brand-color"
    )
    id: Annotated[
        str, Field(description="The ID of the brand color group.", examples=["42"])
    ]
    attributes: Annotated[
        PostBrandColorResponseAttributes,
        Field(title="PostBrandColorResponseAttributes"),
    ]
    links: Links


class PostBrandLogoResponseAttributes(BrandLogoResponseAttributes):
    pass


class PostBrandSocialGroupResponseAttributes(PatchBrandSocialGroupResponseAttributes):
    pass


class PostBrandSocialGroupResponseData(KlaviyoModel):
    type: Annotated[
        Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")
    ] = "brand-social-group"
    id: Annotated[
        str, Field(description="The ID of the brand social group.", examples=["42"])
    ]
    attributes: Annotated[
        PostBrandSocialGroupResponseAttributes,
        Field(title="PostBrandSocialGroupResponseAttributes"),
    ]
    links: Links


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class SpacingStyles(KlaviyoModel):
    padding_top: int
    padding_right: int
    padding_bottom: int
    padding_left: int


class BrandButtonCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    style: Annotated[BrandLibraryButtonStyles, Field(description="Misc button styles.")]
    border: Annotated[BorderStyles, Field(description="Border styles.")]
    spacing: Annotated[SpacingStyles, Field(description="Spacing styles.")]
    text: Annotated[BrandLibraryTextStyles, Field(description="Button-text styles.")]
    name: Annotated[
        str | None, Field(description="Human-readable name for this button.")
    ] = None
    is_primary: Annotated[
        bool | None,
        Field(
            description="Whether this button is the account's primary brand button. Setting to `true` demotes any existing primary."
        ),
    ] = None
    preview_page_hex: Annotated[
        str | None,
        Field(description="Optional hex color for the preview-page background."),
    ] = None


class BrandButtonCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    attributes: Annotated[
        BrandButtonCreateQueryAttributes,
        Field(title="BrandButtonCreateQueryAttributes"),
    ]


class BrandButtonPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: str | None = None
    is_primary: bool | None = None
    style: BrandLibraryButtonStyles | None = None
    border: BorderStyles | None = None
    spacing: SpacingStyles | None = None
    text: BrandLibraryTextStyles | None = None
    preview_page_hex: str | None = None


class BrandButtonPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    id: Annotated[
        str | None, Field(description="The ID of the brand button.", examples=["42"])
    ] = None
    attributes: Annotated[
        BrandButtonPartialUpdateQueryAttributes,
        Field(title="BrandButtonPartialUpdateQueryAttributes"),
    ]


class BrandButtonResponseAttributes(KlaviyoModel):
    name: Annotated[
        str | None,
        Field(
            description="Human-readable name for this button.", examples=["Primary CTA"]
        ),
    ] = None
    is_primary: Annotated[
        bool | None,
        Field(
            description="Whether this button is the account's primary brand button. Only one button per account can be primary at a time — promoting another button automatically demotes the previous primary.",
            examples=[True],
        ),
    ] = None
    style: Annotated[
        BrandLibraryButtonStyles | None,
        Field(description="Misc button styles (background, radius, shadow)."),
    ] = None
    border: Annotated[
        BorderStyles | None,
        Field(description="Border styles (color, width, style, active flag)."),
    ] = None
    spacing: Annotated[
        SpacingStyles | None,
        Field(description="Spacing styles (padding on each side, in pixels)."),
    ] = None
    text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Button-text styles (color, font, weight, decoration)."),
    ] = None
    preview_page_hex: Annotated[
        str | None,
        Field(
            description="Optional hex color for the preview-page background.",
            examples=["#ffffff"],
        ),
    ] = None


class BrandButtonResponseResource(KlaviyoModel):
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    id: Annotated[
        str, Field(description="The ID of the brand button.", examples=["42"])
    ]
    attributes: Annotated[
        BrandButtonResponseAttributes, Field(title="BrandButtonResponseAttributes")
    ]
    links: Links


class BrandColorCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(description="Human-readable name for this color group (palette)."),
    ] = None
    colors: Annotated[
        list[Color] | None,
        Field(description="Ordered list of named hex colors. Optional at create time."),
    ] = None


class BrandColorCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-color"], Field(title="BrandColorEnum")] = (
        "brand-color"
    )
    attributes: Annotated[
        BrandColorCreateQueryAttributes, Field(title="BrandColorCreateQueryAttributes")
    ]


class BrandColorPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: str | None = None
    colors: list[Color] | None = None


class BrandColorPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-color"], Field(title="BrandColorEnum")] = (
        "brand-color"
    )
    id: Annotated[
        str | None,
        Field(description="The ID of the brand color group.", examples=["42"]),
    ] = None
    attributes: Annotated[
        BrandColorPartialUpdateQueryAttributes,
        Field(title="BrandColorPartialUpdateQueryAttributes"),
    ]


class BrandColorResponseAttributes(PatchBrandColorResponseAttributes):
    pass


class BrandColorResponseResource(KlaviyoModel):
    type: Annotated[Literal["brand-color"], Field(title="BrandColorEnum")] = (
        "brand-color"
    )
    id: Annotated[
        str, Field(description="The ID of the brand color group.", examples=["42"])
    ]
    attributes: Annotated[
        BrandColorResponseAttributes, Field(title="BrandColorResponseAttributes")
    ]
    links: Links


class BrandEmailBodyAttributes(KlaviyoModel):
    background_color: Annotated[
        str,
        Field(
            description="Hex color for the body section background.",
            examples=["#ffffff"],
        ),
    ]
    body_background_color: Annotated[
        str,
        Field(
            description="Hex color for the canvas behind the body content. Visible as a frame around the body when the email is wider than the body.",
            examples=["#f5f5f5"],
        ),
    ]
    text: Annotated[
        BrandLibraryTextStyles,
        Field(description="Default text styles for paragraph copy in the body."),
    ]
    h1_text: Annotated[BrandLibraryTextStyles, Field(description="H1 heading styles.")]
    h2_text: Annotated[BrandLibraryTextStyles, Field(description="H2 heading styles.")]
    h3_text: Annotated[BrandLibraryTextStyles, Field(description="H3 heading styles.")]
    h4_text: Annotated[BrandLibraryTextStyles, Field(description="H4 heading styles.")]
    link_text: Annotated[
        LinkTextStyles, Field(description="Default styles for inline body links.")
    ]


class BrandEmailBodyPatchAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    background_color: Annotated[
        str | None,
        Field(
            description="Hex color for the body section background.",
            examples=["#ffffff"],
        ),
    ] = None
    body_background_color: Annotated[
        str | None,
        Field(
            description="Hex color for the canvas behind the body content. Visible as a frame around the body when the email is wider than the body.",
            examples=["#f5f5f5"],
        ),
    ] = None
    text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Default text styles for paragraph copy in the body."),
    ] = None
    h1_text: Annotated[
        BrandLibraryTextStyles | None, Field(description="H1 heading styles.")
    ] = None
    h2_text: Annotated[
        BrandLibraryTextStyles | None, Field(description="H2 heading styles.")
    ] = None
    h3_text: Annotated[
        BrandLibraryTextStyles | None, Field(description="H3 heading styles.")
    ] = None
    h4_text: Annotated[
        BrandLibraryTextStyles | None, Field(description="H4 heading styles.")
    ] = None
    link_text: Annotated[
        LinkTextStyles | None,
        Field(description="Default styles for inline body links."),
    ] = None


class BrandEmailDefaultPartialUpdateQueryRelationshipsBrandLogo(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        BrandLogoResourceIdentifier, Field(title="BrandLogoResourceIdentifier")
    ]


class BrandEmailDefaultPartialUpdateQueryRelationshipsBrandSocialGroup(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        BrandSocialGroupResourceIdentifier,
        Field(title="BrandSocialGroupResourceIdentifier"),
    ]


class BrandEmailDefaultPartialUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    brand_button: Annotated[
        BrandEmailDefaultPartialUpdateQueryRelationshipsBrandButton | None,
        Field(
            alias="brand-button",
            title="BrandEmailDefaultPartialUpdateQueryRelationshipsBrandButton",
        ),
    ] = None
    brand_logo: Annotated[
        BrandEmailDefaultPartialUpdateQueryRelationshipsBrandLogo | None,
        Field(
            alias="brand-logo",
            title="BrandEmailDefaultPartialUpdateQueryRelationshipsBrandLogo",
        ),
    ] = None
    brand_social_group: Annotated[
        BrandEmailDefaultPartialUpdateQueryRelationshipsBrandSocialGroup | None,
        Field(
            alias="brand-social-group",
            title="BrandEmailDefaultPartialUpdateQueryRelationshipsBrandSocialGroup",
        ),
    ] = None


class BrandEmailDefaultResponseRelationshipsBrandButton(KlaviyoModel):
    data: Annotated[
        BrandButtonResponseResource | BrandButtonResourceIdentifier | None,
        Field(title="BrandButtonResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class BrandEmailDefaultResponseRelationshipsBrandLogo(KlaviyoModel):
    data: Annotated[
        BrandLogoResponseResource | BrandLogoResourceIdentifier | None,
        Field(title="BrandLogoResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class BrandEmailDefaultResponseRelationshipsBrandSocialGroup(KlaviyoModel):
    data: Annotated[
        BrandSocialGroupResponseResource | BrandSocialGroupResourceIdentifier | None,
        Field(title="BrandSocialGroupResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class BrandEmailDefaultResponseRelationships(KlaviyoModel):
    brand_button: Annotated[
        BrandEmailDefaultResponseRelationshipsBrandButton | None,
        Field(
            alias="brand-button",
            title="BrandEmailDefaultResponseRelationshipsBrandButton",
        ),
    ] = None
    brand_logo: Annotated[
        BrandEmailDefaultResponseRelationshipsBrandLogo | None,
        Field(
            alias="brand-logo", title="BrandEmailDefaultResponseRelationshipsBrandLogo"
        ),
    ] = None
    brand_social_group: Annotated[
        BrandEmailDefaultResponseRelationshipsBrandSocialGroup | None,
        Field(
            alias="brand-social-group",
            title="BrandEmailDefaultResponseRelationshipsBrandSocialGroup",
        ),
    ] = None


class BrandEmailFooterAttributes(KlaviyoModel):
    background_color: Annotated[
        str,
        Field(description="Hex color for the footer background.", examples=["#ffffff"]),
    ]
    text: Annotated[
        BrandLibraryTextStyles, Field(description="Footer body text styles.")
    ]
    link_text: Annotated[LinkTextStyles, Field(description="Footer link text styles.")]
    social_group_color: Annotated[
        BrandEmailFooterSocialGroupColor,
        Field(
            description="Color treatment to apply to social-group icons in the footer (`black`, `default`, `grey`, or `white`).",
            examples=["default"],
            title="BrandEmailFooterSocialGroupColor",
        ),
    ]


class BrandEmailFooterPatchAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    background_color: Annotated[
        str | None,
        Field(description="Hex color for the footer background.", examples=["#ffffff"]),
    ] = None
    text: Annotated[
        BrandLibraryTextStyles | None, Field(description="Footer body text styles.")
    ] = None
    link_text: Annotated[
        LinkTextStyles | None, Field(description="Footer link text styles.")
    ] = None
    social_group_color: Annotated[
        BrandEmailFooterSocialGroupColor | None,
        Field(
            description="Color treatment to apply to social-group icons in the footer (`black`, `default`, `grey`, or `white`).",
            examples=["default"],
            title="BrandEmailFooterPatchSocialGroupColor",
        ),
    ] = None


class BrandEmailHeaderAttributes(KlaviyoModel):
    background_color: Annotated[
        str,
        Field(description="Hex color for the header background.", examples=["#000000"]),
    ]
    links: Annotated[
        list[EmailHeaderLink],
        Field(description="Header navigation links rendered above the body."),
    ]
    link_text: Annotated[LinkTextStyles, Field(description="Header link text styles.")]
    logo_max_width: Annotated[
        int | None,
        Field(
            description="Maximum rendered width of the header logo, in pixels. `null` lets the logo render at its natural width.",
            examples=[160],
        ),
    ] = 160


class BrandEmailHeaderPatchAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    background_color: Annotated[
        str | None,
        Field(description="Hex color for the header background.", examples=["#000000"]),
    ] = None
    links: Annotated[
        list[EmailHeaderLink] | None,
        Field(description="Header navigation links rendered above the body."),
    ] = None
    link_text: Annotated[
        LinkTextStyles | None, Field(description="Header link text styles.")
    ] = None
    logo_max_width: Annotated[
        int | None,
        Field(
            description="Maximum rendered width of the header logo, in pixels. Omit to preserve the currently stored value; send `null` to clear it (the logo will render at its natural width).",
            examples=[160],
        ),
    ] = None


class BrandLogoCreateQueryRelationshipsImage(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[ImageResourceIdentifier, Field(title="ImageResourceIdentifier")]


class BrandLogoCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    image: Annotated[
        BrandLogoCreateQueryRelationshipsImage | None,
        Field(title="BrandLogoCreateQueryRelationshipsImage"),
    ] = None


class BrandLogoCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")] = "brand-logo"
    attributes: Annotated[
        BrandLogoCreateQueryAttributes, Field(title="BrandLogoCreateQueryAttributes")
    ]
    relationships: Annotated[
        BrandLogoCreateQueryRelationships | None,
        Field(title="BrandLogoCreateQueryRelationships"),
    ] = None


class BrandLogoPartialUpdateQueryRelationshipsImage(
    BrandLogoCreateQueryRelationshipsImage
):
    pass


class BrandLogoPartialUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    image: Annotated[
        BrandLogoPartialUpdateQueryRelationshipsImage | None,
        Field(title="BrandLogoPartialUpdateQueryRelationshipsImage"),
    ] = None


class BrandLogoPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")] = "brand-logo"
    id: Annotated[
        str | None, Field(description="The ID of the brand logo.", examples=["42"])
    ] = None
    attributes: Annotated[
        BrandLogoPartialUpdateQueryAttributes,
        Field(title="BrandLogoPartialUpdateQueryAttributes"),
    ]
    relationships: Annotated[
        BrandLogoPartialUpdateQueryRelationships | None,
        Field(title="BrandLogoPartialUpdateQueryRelationships"),
    ] = None


class BrandLogoResponseRelationshipsImage(KlaviyoModel):
    data: Annotated[
        ImageResponseResource | ImageResourceIdentifier | None,
        Field(title="ImageResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class BrandLogoResponseRelationships(KlaviyoModel):
    image: Annotated[
        BrandLogoResponseRelationshipsImage | None,
        Field(title="BrandLogoResponseRelationshipsImage"),
    ] = None


class BrandLogoResponseResource(KlaviyoModel):
    type: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")] = "brand-logo"
    id: Annotated[str, Field(description="The ID of the brand logo.", examples=["42"])]
    attributes: Annotated[
        BrandLogoResponseAttributes, Field(title="BrandLogoResponseAttributes")
    ]
    relationships: Annotated[
        BrandLogoResponseRelationships | None,
        Field(title="BrandLogoResponseRelationships"),
    ] = None
    links: Links


class BrandSocialGroupCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    social_links: Annotated[
        list[FirstPartySocialLink | CustomSocialLink],
        Field(description="Ordered list of social links."),
    ]
    name: Annotated[
        str | None, Field(description="Human-readable name for this social group.")
    ] = None


class BrandSocialGroupCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")
    ] = "brand-social-group"
    attributes: Annotated[
        BrandSocialGroupCreateQueryAttributes,
        Field(title="BrandSocialGroupCreateQueryAttributes"),
    ]


class BrandSocialGroupPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: str | None = None
    social_links: list[FirstPartySocialLink | CustomSocialLink] | None = None


class BrandSocialGroupPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")
    ] = "brand-social-group"
    id: Annotated[
        str | None,
        Field(description="The ID of the brand social group.", examples=["42"]),
    ] = None
    attributes: Annotated[
        BrandSocialGroupPartialUpdateQueryAttributes,
        Field(title="BrandSocialGroupPartialUpdateQueryAttributes"),
    ]


class BrandSocialGroupResponseAttributes(PatchBrandSocialGroupResponseAttributes):
    pass


class BrandSocialGroupResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["brand-social-group"], Field(title="BrandSocialGroupEnum")
    ] = "brand-social-group"
    id: Annotated[
        str, Field(description="The ID of the brand social group.", examples=["42"])
    ]
    attributes: Annotated[
        BrandSocialGroupResponseAttributes,
        Field(title="BrandSocialGroupResponseAttributes"),
    ]
    links: Links


class BrandVoicePartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandVoicePartialUpdateQueryResource


class BrandVoiceResponseResource(KlaviyoModel):
    type: Annotated[Literal["brand-voice"], Field(title="BrandVoiceEnum")] = (
        "brand-voice"
    )
    id: Annotated[
        str,
        Field(
            description="The company ID this brand voice belongs to.",
            examples=["abc123"],
        ),
    ]
    attributes: Annotated[
        BrandVoiceResponseAttributes, Field(title="BrandVoiceResponseAttributes")
    ]
    links: Links


class GetBrandButtonResponse(KlaviyoModel):
    data: BrandButtonResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBrandButtonResponseCollection(KlaviyoModel):
    data: list[BrandButtonResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetBrandColorResponse(KlaviyoModel):
    data: BrandColorResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBrandColorResponseCollection(KlaviyoModel):
    data: list[BrandColorResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetBrandSocialGroupResponse(KlaviyoModel):
    data: BrandSocialGroupResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBrandSocialGroupResponseCollection(KlaviyoModel):
    data: list[BrandSocialGroupResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetBrandVoiceResponse(KlaviyoModel):
    data: BrandVoiceResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class ImageResponseResource(KlaviyoModel):
    type: Annotated[Literal["image"], Field(title="ImageEnum")] = "image"
    id: Annotated[str, Field(description="The ID of the image", examples=["7"])]
    attributes: Annotated[
        ImageResponseAttributes, Field(title="ImageResponseAttributes")
    ]
    links: Links


class PatchBrandButtonResponseAttributes(BrandButtonResponseAttributes):
    pass


class PatchBrandButtonResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    id: Annotated[
        str, Field(description="The ID of the brand button.", examples=["42"])
    ]
    attributes: Annotated[
        PatchBrandButtonResponseAttributes,
        Field(title="PatchBrandButtonResponseAttributes"),
    ]
    links: Links


class PatchBrandButtonResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandButtonResponseData, Field(title="PatchBrandButtonResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandColorResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandColorResponseData, Field(title="PatchBrandColorResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandEmailDefaultResponseAttributes(KlaviyoModel):
    body: Annotated[
        BrandEmailBodyAttributes,
        Field(description="Default styling for the email body."),
    ]
    header: Annotated[
        BrandEmailHeaderAttributes,
        Field(description="Default styling for the email header."),
    ]
    footer: Annotated[
        BrandEmailFooterAttributes,
        Field(description="Default styling for the email footer."),
    ]


class PatchBrandEmailDefaultResponseRelationshipsBrandButton(
    BrandEmailDefaultResponseRelationshipsBrandButton
):
    pass


class PatchBrandEmailDefaultResponseRelationshipsBrandLogo(
    BrandEmailDefaultResponseRelationshipsBrandLogo
):
    pass


class PatchBrandEmailDefaultResponseRelationshipsBrandSocialGroup(
    BrandEmailDefaultResponseRelationshipsBrandSocialGroup
):
    pass


class PatchBrandEmailDefaultResponseRelationships(KlaviyoModel):
    brand_button: Annotated[
        PatchBrandEmailDefaultResponseRelationshipsBrandButton | None,
        Field(
            alias="brand-button",
            title="PatchBrandEmailDefaultResponseRelationshipsBrandButton",
        ),
    ] = None
    brand_logo: Annotated[
        PatchBrandEmailDefaultResponseRelationshipsBrandLogo | None,
        Field(
            alias="brand-logo",
            title="PatchBrandEmailDefaultResponseRelationshipsBrandLogo",
        ),
    ] = None
    brand_social_group: Annotated[
        PatchBrandEmailDefaultResponseRelationshipsBrandSocialGroup | None,
        Field(
            alias="brand-social-group",
            title="PatchBrandEmailDefaultResponseRelationshipsBrandSocialGroup",
        ),
    ] = None


class PatchBrandEmailDefaultResponseData(KlaviyoModel):
    type: Annotated[
        Literal["brand-email-default"], Field(title="BrandEmailDefaultEnum")
    ] = "brand-email-default"
    id: Annotated[
        str,
        Field(
            description="The ID of the brand email defaults (equal to the company ID).",
            examples=["abc123"],
        ),
    ]
    attributes: Annotated[
        PatchBrandEmailDefaultResponseAttributes,
        Field(title="PatchBrandEmailDefaultResponseAttributes"),
    ]
    relationships: Annotated[
        PatchBrandEmailDefaultResponseRelationships | None,
        Field(title="PatchBrandEmailDefaultResponseRelationships"),
    ] = None
    links: Links


class PatchBrandEmailDefaultResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandEmailDefaultResponseData,
        Field(title="PatchBrandEmailDefaultResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandLogoResponseRelationshipsImage(BrandLogoResponseRelationshipsImage):
    pass


class PatchBrandLogoResponseRelationships(KlaviyoModel):
    image: Annotated[
        PatchBrandLogoResponseRelationshipsImage | None,
        Field(title="PatchBrandLogoResponseRelationshipsImage"),
    ] = None


class PatchBrandLogoResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")] = "brand-logo"
    id: Annotated[str, Field(description="The ID of the brand logo.", examples=["42"])]
    attributes: Annotated[
        PatchBrandLogoResponseAttributes,
        Field(title="PatchBrandLogoResponseAttributes"),
    ]
    relationships: Annotated[
        PatchBrandLogoResponseRelationships | None,
        Field(title="PatchBrandLogoResponseRelationships"),
    ] = None
    links: Links


class PatchBrandLogoResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandLogoResponseData, Field(title="PatchBrandLogoResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandSocialGroupResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandSocialGroupResponseData,
        Field(title="PatchBrandSocialGroupResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandVoiceResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandVoiceResponseData, Field(title="PatchBrandVoiceResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostBrandButtonResponseAttributes(BrandButtonResponseAttributes):
    pass


class PostBrandButtonResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    id: Annotated[
        str, Field(description="The ID of the brand button.", examples=["42"])
    ]
    attributes: Annotated[
        PostBrandButtonResponseAttributes,
        Field(title="PostBrandButtonResponseAttributes"),
    ]
    links: Links


class PostBrandButtonResponse(KlaviyoModel):
    data: Annotated[
        PostBrandButtonResponseData, Field(title="PostBrandButtonResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostBrandColorResponse(KlaviyoModel):
    data: Annotated[
        PostBrandColorResponseData, Field(title="PostBrandColorResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostBrandLogoResponseRelationshipsImage(BrandLogoResponseRelationshipsImage):
    pass


class PostBrandLogoResponseRelationships(KlaviyoModel):
    image: Annotated[
        PostBrandLogoResponseRelationshipsImage | None,
        Field(title="PostBrandLogoResponseRelationshipsImage"),
    ] = None


class PostBrandLogoResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-logo"], Field(title="BrandLogoEnum")] = "brand-logo"
    id: Annotated[str, Field(description="The ID of the brand logo.", examples=["42"])]
    attributes: Annotated[
        PostBrandLogoResponseAttributes, Field(title="PostBrandLogoResponseAttributes")
    ]
    relationships: Annotated[
        PostBrandLogoResponseRelationships | None,
        Field(title="PostBrandLogoResponseRelationships"),
    ] = None
    links: Links


class PostBrandLogoResponse(KlaviyoModel):
    data: Annotated[PostBrandLogoResponseData, Field(title="PostBrandLogoResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostBrandSocialGroupResponse(KlaviyoModel):
    data: Annotated[
        PostBrandSocialGroupResponseData,
        Field(title="PostBrandSocialGroupResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class BrandButtonCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandButtonCreateQueryResource


class BrandButtonPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandButtonPartialUpdateQueryResource


class BrandColorCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandColorCreateQueryResource


class BrandColorPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandColorPartialUpdateQueryResource


class BrandEmailDefaultPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    body: Annotated[
        BrandEmailBodyPatchAttributes | None,
        Field(description="Patch the body styling block (per-field merge)."),
    ] = None
    header: Annotated[
        BrandEmailHeaderPatchAttributes | None,
        Field(description="Patch the header styling block (per-field merge)."),
    ] = None
    footer: Annotated[
        BrandEmailFooterPatchAttributes | None,
        Field(description="Patch the footer styling block (per-field merge)."),
    ] = None


class BrandEmailDefaultPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["brand-email-default"], Field(title="BrandEmailDefaultEnum")
    ] = "brand-email-default"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the brand email defaults (must equal the account ID).",
            examples=["abc123"],
        ),
    ] = None
    attributes: Annotated[
        BrandEmailDefaultPartialUpdateQueryAttributes,
        Field(title="BrandEmailDefaultPartialUpdateQueryAttributes"),
    ]
    relationships: Annotated[
        BrandEmailDefaultPartialUpdateQueryRelationships | None,
        Field(title="BrandEmailDefaultPartialUpdateQueryRelationships"),
    ] = None


class BrandEmailDefaultResponseAttributes(PatchBrandEmailDefaultResponseAttributes):
    pass


class BrandEmailDefaultResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["brand-email-default"], Field(title="BrandEmailDefaultEnum")
    ] = "brand-email-default"
    id: Annotated[
        str,
        Field(
            description="The ID of the brand email defaults (equal to the company ID).",
            examples=["abc123"],
        ),
    ]
    attributes: Annotated[
        BrandEmailDefaultResponseAttributes,
        Field(title="BrandEmailDefaultResponseAttributes"),
    ]
    relationships: Annotated[
        BrandEmailDefaultResponseRelationships | None,
        Field(title="BrandEmailDefaultResponseRelationships"),
    ] = None
    links: Links


class BrandLogoCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandLogoCreateQueryResource


class BrandLogoPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandLogoPartialUpdateQueryResource


class BrandSocialGroupCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandSocialGroupCreateQueryResource


class BrandSocialGroupPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandSocialGroupPartialUpdateQueryResource


class GetBrandEmailDefaultResponseCollection(KlaviyoModel):
    data: list[BrandEmailDefaultResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                BrandButtonResponseResource
                | BrandLogoResponseResource
                | BrandSocialGroupResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "brand-button", "brand-logo", "brand-social-group"),
            ]
        ]
        | None
    ) = None


class GetBrandEmailDefaultResponse(KlaviyoModel):
    data: BrandEmailDefaultResponseResource
    included: (
        list[
            Annotated[
                BrandButtonResponseResource
                | BrandLogoResponseResource
                | BrandSocialGroupResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "brand-button", "brand-logo", "brand-social-group"),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBrandLogoResponseCollection(KlaviyoModel):
    data: list[BrandLogoResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[ImageResponseResource] | None = None


class GetBrandLogoResponse(KlaviyoModel):
    data: BrandLogoResponseResource
    included: list[ImageResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class BrandEmailDefaultPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandEmailDefaultPartialUpdateQueryResource
