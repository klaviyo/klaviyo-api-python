from __future__ import annotations
from enum import Enum, IntEnum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import ConfigDict, Field, RootModel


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


class BrandFontCreateQueryFontType(StrEnum):
    """
    The kind of font to add.
    """

    google = "google"
    websafe = "websafe"


class BrandFontCreateQueryFallback(StrEnum):
    """
    The web-safe font used while a Google font loads or where it is unsupported. Defaults to `helvetica`.
    """

    arial = "arial"
    arial_black = "arial-black"
    century_gothic = "century-gothic"
    comic_sans = "comic-sans"
    courier = "courier"
    courier_new = "courier-new"
    geneva = "geneva"
    georgia = "georgia"
    helvetica = "helvetica"
    lucida = "lucida"
    lucida_grande = "lucida-grande"
    lucida_sans = "lucida-sans"
    ms_serif = "ms-serif"
    new_york = "new-york"
    palatino = "palatino"
    palatino_linotype = "palatino-linotype"
    tahoma = "tahoma"
    times_new_roman = "times-new-roman"
    trebuchet_ms = "trebuchet-ms"
    verdana = "verdana"


class BrandFontPartialUpdateQueryFallback(StrEnum):
    """
    The web-safe fallback font. Google fonts only; cannot be null.
    """

    arial = "arial"
    arial_black = "arial-black"
    century_gothic = "century-gothic"
    comic_sans = "comic-sans"
    courier = "courier"
    courier_new = "courier-new"
    geneva = "geneva"
    georgia = "georgia"
    helvetica = "helvetica"
    lucida = "lucida"
    lucida_grande = "lucida-grande"
    lucida_sans = "lucida-sans"
    ms_serif = "ms-serif"
    new_york = "new-york"
    palatino = "palatino"
    palatino_linotype = "palatino-linotype"
    tahoma = "tahoma"
    times_new_roman = "times-new-roman"
    trebuchet_ms = "trebuchet-ms"
    verdana = "verdana"


class BrandFontResponseFontType(OpenStrEnum):
    """
    The kind of font.
    """

    custom = "custom"
    google = "google"
    typekit = "typekit"
    websafe = "websafe"


class BrandFontResponseFallback(OpenStrEnum):
    """
    The web-safe font used while this font loads or where it is unsupported. Null for web-safe fonts.
    """

    arial = "arial"
    arial_black = "arial-black"
    century_gothic = "century-gothic"
    comic_sans = "comic-sans"
    courier = "courier"
    courier_new = "courier-new"
    geneva = "geneva"
    georgia = "georgia"
    helvetica = "helvetica"
    lucida = "lucida"
    lucida_grande = "lucida-grande"
    lucida_sans = "lucida-sans"
    ms_serif = "ms-serif"
    new_york = "new-york"
    palatino = "palatino"
    palatino_linotype = "palatino-linotype"
    tahoma = "tahoma"
    times_new_roman = "times-new-roman"
    trebuchet_ms = "trebuchet-ms"
    verdana = "verdana"


class Weight(IntEnum):
    """
    The font weight.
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


class BrandFontVariantStyle(OpenStrEnum):
    """
    The font style.
    """

    italic = "italic"
    normal = "normal"


class BrandFontVariant(KlaviyoModel):
    weight: Annotated[Weight, Field(description="The font weight.", examples=[400])]
    style: Annotated[
        BrandFontVariantStyle,
        Field(
            description="The font style.",
            examples=["normal"],
            title="BrandFontVariantStyle",
        ),
    ]


class BrandButtonResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["brand-button"], Field(title="BrandButtonEnum")] = (
        "brand-button"
    )
    id: str


class BrandFormDefaultPartialUpdateQueryRelationshipsBrandButton(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        BrandButtonResourceIdentifier, Field(title="BrandButtonResourceIdentifier")
    ]


class BrandFormDefaultPartialUpdateQueryRelationshipsSecondaryBrandButton(
    BrandFormDefaultPartialUpdateQueryRelationshipsBrandButton
):
    pass


class BrandFormDefaultPartialUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    brand_button: Annotated[
        BrandFormDefaultPartialUpdateQueryRelationshipsBrandButton | None,
        Field(
            alias="brand-button",
            title="BrandFormDefaultPartialUpdateQueryRelationshipsBrandButton",
        ),
    ] = None
    secondary_brand_button: Annotated[
        BrandFormDefaultPartialUpdateQueryRelationshipsSecondaryBrandButton | None,
        Field(
            alias="secondary-brand-button",
            title="BrandFormDefaultPartialUpdateQueryRelationshipsSecondaryBrandButton",
        ),
    ] = None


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


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class FormInputStyles(KlaviyoModel):
    label_text: BrandLibraryTextStyles
    input_text: BrandLibraryTextStyles
    placeholder_text: BrandLibraryTextStyles
    background_color: str
    border_color: str
    focus_border_color: str
    corner_radius: int
    input_field_height: int


class Links(KlaviyoModel):
    self: str


class PatchBrandFontResponseAttributes(KlaviyoModel):
    font_type: Annotated[
        BrandFontResponseFontType,
        Field(
            description="The kind of font.",
            examples=["google"],
            title="PatchBrandFontResponseFontType",
        ),
    ]
    family: Annotated[
        str, Field(description="The font family name.", examples=["Barlow Condensed"])
    ]
    name: Annotated[
        str,
        Field(
            description="Human-readable name for this font.",
            examples=["Barlow Condensed"],
        ),
    ]
    font_family: Annotated[
        str,
        Field(
            description="The CSS font-family value to set as `font_family` in brand text styles to use this font.",
            examples=["'Barlow Condensed', Helvetica, Arial, sans-serif"],
        ),
    ]
    fallback: Annotated[
        BrandFontResponseFallback | None,
        Field(
            description="The web-safe font used while this font loads or where it is unsupported. Null for web-safe fonts.",
            examples=["helvetica"],
            title="PatchBrandFontResponseFallback",
        ),
    ] = None
    variants: Annotated[
        list[BrandFontVariant] | None,
        Field(
            description="The weights and styles available for this font. Null for fonts without individually selectable variants."
        ),
    ] = None


class PatchBrandFontResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-font"], Field(title="BrandFontEnum")] = "brand-font"
    id: Annotated[
        str, Field(description="The ID of the brand font.", examples=["google:42"])
    ]
    attributes: Annotated[
        PatchBrandFontResponseAttributes,
        Field(title="PatchBrandFontResponseAttributes"),
    ]
    links: Links


class PatchBrandFormDefaultResponseAttributes(KlaviyoModel):
    heading_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Heading text styles. `null` when not set."),
    ] = None
    body_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Body text styles. `null` when not set."),
    ] = None
    input: Annotated[
        FormInputStyles | None,
        Field(description="Input field styles. `null` when not set."),
    ] = None
    background_color: Annotated[
        str | None,
        Field(
            description="Hex color for the form background. `null` when not set.",
            examples=["#ffffff"],
        ),
    ] = None
    corner_radius: Annotated[
        int | None,
        Field(
            description="Corner radius of the form, in pixels. `null` when not set.",
            examples=[8],
        ),
    ] = None


class PostBrandFontResponseAttributes(KlaviyoModel):
    font_type: Annotated[
        BrandFontResponseFontType,
        Field(
            description="The kind of font.",
            examples=["google"],
            title="PostBrandFontResponseFontType",
        ),
    ]
    family: Annotated[
        str, Field(description="The font family name.", examples=["Barlow Condensed"])
    ]
    name: Annotated[
        str,
        Field(
            description="Human-readable name for this font.",
            examples=["Barlow Condensed"],
        ),
    ]
    font_family: Annotated[
        str,
        Field(
            description="The CSS font-family value to set as `font_family` in brand text styles to use this font.",
            examples=["'Barlow Condensed', Helvetica, Arial, sans-serif"],
        ),
    ]
    fallback: Annotated[
        BrandFontResponseFallback | None,
        Field(
            description="The web-safe font used while this font loads or where it is unsupported. Null for web-safe fonts.",
            examples=["helvetica"],
            title="PostBrandFontResponseFallback",
        ),
    ] = None
    variants: Annotated[
        list[BrandFontVariant] | None,
        Field(
            description="The weights and styles available for this font. Null for fonts without individually selectable variants."
        ),
    ] = None


class PostBrandFontResponseData(KlaviyoModel):
    type: Annotated[Literal["brand-font"], Field(title="BrandFontEnum")] = "brand-font"
    id: Annotated[
        str, Field(description="The ID of the brand font.", examples=["google:42"])
    ]
    attributes: Annotated[
        PostBrandFontResponseAttributes, Field(title="PostBrandFontResponseAttributes")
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


class BrandFontCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    font_type: Annotated[
        BrandFontCreateQueryFontType,
        Field(
            description="The kind of font to add.",
            examples=["google"],
            title="BrandFontCreateQueryFontType",
        ),
    ]
    family: Annotated[
        str,
        Field(
            description="The font family name. For web-safe fonts, one of: Arial, Arial Black, Century Gothic, Comic Sans MS, Courier, Courier New, Georgia, Geneva, Helvetica, Lucida, Lucida Grande, Lucida Sans, MS Serif, New York, Palatino, Palatino Linotype, Tahoma, Times New Roman, Trebuchet MS, Verdana.",
            examples=["Barlow Condensed"],
        ),
    ]
    name: Annotated[
        str | None,
        Field(
            description="Human-readable name for this font. Defaults to the family name.",
            examples=["Headings"],
        ),
    ] = None
    variants: Annotated[
        list[BrandFontVariant] | None,
        Field(
            description="The Google font variants to add. Required for Google fonts."
        ),
    ] = None
    fallback: Annotated[
        BrandFontCreateQueryFallback | None,
        Field(
            description="The web-safe font used while a Google font loads or where it is unsupported. Defaults to `helvetica`.",
            examples=["helvetica"],
            title="BrandFontCreateQueryFallback",
        ),
    ] = None


class BrandFontCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-font"], Field(title="BrandFontEnum")] = "brand-font"
    attributes: Annotated[
        BrandFontCreateQueryAttributes, Field(title="BrandFontCreateQueryAttributes")
    ]


class BrandFontPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(
            description="Human-readable name for this font. Cannot be null.",
            examples=["Headings"],
        ),
    ] = None
    variants: Annotated[
        list[BrandFontVariant] | None,
        Field(
            description="The Google font variants, replacing the current ones. Google fonts only; cannot be null or empty."
        ),
    ] = None
    fallback: Annotated[
        BrandFontPartialUpdateQueryFallback | None,
        Field(
            description="The web-safe fallback font. Google fonts only; cannot be null.",
            examples=["helvetica"],
            title="BrandFontPartialUpdateQueryFallback",
        ),
    ] = None


class BrandFontPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["brand-font"], Field(title="BrandFontEnum")] = "brand-font"
    id: Annotated[
        str | None,
        Field(description="The ID of the brand font.", examples=["google:42"]),
    ] = None
    attributes: Annotated[
        BrandFontPartialUpdateQueryAttributes,
        Field(title="BrandFontPartialUpdateQueryAttributes"),
    ]


class BrandFontResponseAttributes(KlaviyoModel):
    font_type: Annotated[
        BrandFontResponseFontType,
        Field(
            description="The kind of font.",
            examples=["google"],
            title="BrandFontResponseFontType",
        ),
    ]
    family: Annotated[
        str, Field(description="The font family name.", examples=["Barlow Condensed"])
    ]
    name: Annotated[
        str,
        Field(
            description="Human-readable name for this font.",
            examples=["Barlow Condensed"],
        ),
    ]
    font_family: Annotated[
        str,
        Field(
            description="The CSS font-family value to set as `font_family` in brand text styles to use this font.",
            examples=["'Barlow Condensed', Helvetica, Arial, sans-serif"],
        ),
    ]
    fallback: Annotated[
        BrandFontResponseFallback | None,
        Field(
            description="The web-safe font used while this font loads or where it is unsupported. Null for web-safe fonts.",
            examples=["helvetica"],
            title="BrandFontResponseFallback",
        ),
    ] = None
    variants: Annotated[
        list[BrandFontVariant] | None,
        Field(
            description="The weights and styles available for this font. Null for fonts without individually selectable variants."
        ),
    ] = None


class BrandFontResponseResource(KlaviyoModel):
    type: Annotated[Literal["brand-font"], Field(title="BrandFontEnum")] = "brand-font"
    id: Annotated[
        str, Field(description="The ID of the brand font.", examples=["google:42"])
    ]
    attributes: Annotated[
        BrandFontResponseAttributes, Field(title="BrandFontResponseAttributes")
    ]
    links: Links


class BrandFormDefaultResponseAttributes(PatchBrandFormDefaultResponseAttributes):
    pass


class BrandFormDefaultResponseRelationshipsBrandButton(KlaviyoModel):
    data: Annotated[
        BrandButtonResponseResource | BrandButtonResourceIdentifier | None,
        Field(title="BrandButtonResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class BrandFormDefaultResponseRelationshipsSecondaryBrandButton(
    BrandFormDefaultResponseRelationshipsBrandButton
):
    pass


class BrandFormDefaultResponseRelationships(KlaviyoModel):
    brand_button: Annotated[
        BrandFormDefaultResponseRelationshipsBrandButton | None,
        Field(
            alias="brand-button",
            title="BrandFormDefaultResponseRelationshipsBrandButton",
        ),
    ] = None
    secondary_brand_button: Annotated[
        BrandFormDefaultResponseRelationshipsSecondaryBrandButton | None,
        Field(
            alias="secondary-brand-button",
            title="BrandFormDefaultResponseRelationshipsSecondaryBrandButton",
        ),
    ] = None


class BrandFormDefaultResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["brand-form-default"], Field(title="BrandFormDefaultEnum")
    ] = "brand-form-default"
    id: Annotated[
        str,
        Field(
            description="The ID of the brand form defaults (equal to the account ID).",
            examples=["abc123"],
        ),
    ]
    attributes: Annotated[
        BrandFormDefaultResponseAttributes,
        Field(title="BrandFormDefaultResponseAttributes"),
    ]
    relationships: Annotated[
        BrandFormDefaultResponseRelationships | None,
        Field(title="BrandFormDefaultResponseRelationships"),
    ] = None
    links: Links


class BrandFormInputPatchAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    label_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Text styles for input field labels. Cannot be null."),
    ] = None
    input_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(
            description="Text styles for text typed into input fields. Cannot be null."
        ),
    ] = None
    placeholder_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Text styles for input field placeholders. Cannot be null."),
    ] = None
    background_color: Annotated[
        str | None,
        Field(
            description="Hex color for the input field background. Cannot be null.",
            examples=["#ffffff"],
        ),
    ] = None
    border_color: Annotated[
        str | None,
        Field(
            description="Hex color for the input field border. Cannot be null.",
            examples=["#b4bbc3"],
        ),
    ] = None
    focus_border_color: Annotated[
        str | None,
        Field(
            description="Hex color for the input field border while it has focus. Cannot be null.",
            examples=["#000000"],
        ),
    ] = None
    corner_radius: Annotated[
        int | None,
        Field(
            description="Corner radius of input fields, in pixels. Cannot be null.",
            examples=[2],
        ),
    ] = None
    input_field_height: Annotated[
        int | None,
        Field(
            description="Height of input fields, in pixels. Cannot be null.",
            examples=[38],
        ),
    ] = None


class GetBrandFontResponse(KlaviyoModel):
    data: BrandFontResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetBrandFontResponseCollection(KlaviyoModel):
    data: list[BrandFontResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetBrandFormDefaultResponseCollection(KlaviyoModel):
    data: list[BrandFormDefaultResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[BrandButtonResponseResource] | None = None


class GetBrandFormDefaultResponse(KlaviyoModel):
    data: BrandFormDefaultResponseResource
    included: list[BrandButtonResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandFontResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandFontResponseData, Field(title="PatchBrandFontResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchBrandFormDefaultResponseRelationshipsBrandButton(
    BrandFormDefaultResponseRelationshipsBrandButton
):
    pass


class PatchBrandFormDefaultResponseRelationshipsSecondaryBrandButton(
    BrandFormDefaultResponseRelationshipsBrandButton
):
    pass


class PatchBrandFormDefaultResponseRelationships(KlaviyoModel):
    brand_button: Annotated[
        PatchBrandFormDefaultResponseRelationshipsBrandButton | None,
        Field(
            alias="brand-button",
            title="PatchBrandFormDefaultResponseRelationshipsBrandButton",
        ),
    ] = None
    secondary_brand_button: Annotated[
        PatchBrandFormDefaultResponseRelationshipsSecondaryBrandButton | None,
        Field(
            alias="secondary-brand-button",
            title="PatchBrandFormDefaultResponseRelationshipsSecondaryBrandButton",
        ),
    ] = None


class PatchBrandFormDefaultResponseData(KlaviyoModel):
    type: Annotated[
        Literal["brand-form-default"], Field(title="BrandFormDefaultEnum")
    ] = "brand-form-default"
    id: Annotated[
        str,
        Field(
            description="The ID of the brand form defaults (equal to the account ID).",
            examples=["abc123"],
        ),
    ]
    attributes: Annotated[
        PatchBrandFormDefaultResponseAttributes,
        Field(title="PatchBrandFormDefaultResponseAttributes"),
    ]
    relationships: Annotated[
        PatchBrandFormDefaultResponseRelationships | None,
        Field(title="PatchBrandFormDefaultResponseRelationships"),
    ] = None
    links: Links


class PatchBrandFormDefaultResponse(KlaviyoModel):
    data: Annotated[
        PatchBrandFormDefaultResponseData,
        Field(title="PatchBrandFormDefaultResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostBrandFontResponse(KlaviyoModel):
    data: Annotated[PostBrandFontResponseData, Field(title="PostBrandFontResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class BrandFontCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandFontCreateQueryResource


class BrandFontPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandFontPartialUpdateQueryResource


class BrandFormDefaultPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    heading_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Heading text styles. Send `null` to clear."),
    ] = None
    body_text: Annotated[
        BrandLibraryTextStyles | None,
        Field(description="Body text styles. Send `null` to clear."),
    ] = None
    input: Annotated[
        BrandFormInputPatchAttributes | None,
        Field(
            description="Patch the input field styles (per-field merge). Send `null` to clear."
        ),
    ] = None
    background_color: Annotated[
        str | None,
        Field(
            description="Hex color for the form background. Send `null` to clear.",
            examples=["#ffffff"],
        ),
    ] = None
    corner_radius: Annotated[
        int | None,
        Field(
            description="Corner radius of the form, in pixels. Send `null` to clear.",
            examples=[8],
        ),
    ] = None


class BrandFormDefaultPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["brand-form-default"], Field(title="BrandFormDefaultEnum")
    ] = "brand-form-default"
    id: Annotated[
        str | None,
        Field(
            description="The ID of the brand form defaults (must equal the account ID).",
            examples=["abc123"],
        ),
    ] = None
    attributes: Annotated[
        BrandFormDefaultPartialUpdateQueryAttributes,
        Field(title="BrandFormDefaultPartialUpdateQueryAttributes"),
    ]
    relationships: Annotated[
        BrandFormDefaultPartialUpdateQueryRelationships | None,
        Field(title="BrandFormDefaultPartialUpdateQueryRelationships"),
    ] = None


class BrandFormDefaultPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: BrandFormDefaultPartialUpdateQueryResource
