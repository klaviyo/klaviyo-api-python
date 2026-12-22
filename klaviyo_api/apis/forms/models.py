from __future__ import annotations
from enum import Enum, IntEnum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class AdditionalField(KlaviyoModel):
    name: str
    value: str


class AfterCloseTimeoutProperties(KlaviyoModel):
    timeout_days: Annotated[int | None, Field(examples=[5])] = 5


class AgeGateDisplayDevice(OpenStrEnum):
    """
    Enumeration for mobile and desktop.
    """

    both = "both"
    desktop = "desktop"
    mobile = "mobile"


class AgeGatePropertiesSmsCountryCode(OpenStrEnum):
    """
    SMS County Code Enum.
    """

    at = "AT"
    au = "AU"
    ch = "CH"
    de = "DE"
    es = "ES"
    fr = "FR"
    gb = "GB"
    ie = "IE"
    it = "IT"
    pt = "PT"
    us = "US"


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


class AnimationType(OpenStrEnum):
    """
    Enumeration for component entrance animation types.
    """

    fadein = "fadeIn"
    fadeinup = "fadeInUp"
    none_ = "none"
    pulse = "pulse"
    slideindown = "slideInDown"
    slideinleft = "slideInLeft"
    slideinright = "slideInRight"
    slideinup = "slideInUp"
    zoomin = "zoomIn"


class AnimationEasing(OpenStrEnum):
    """
    Enumeration for component animation easing functions.
    """

    ease = "ease"
    ease_in = "ease-in"
    ease_in_out = "ease-in-out"
    ease_out = "ease-out"
    linear = "linear"


class Animation(KlaviyoModel):
    type: Annotated[
        AnimationType | None,
        Field(
            description="Enumeration for component entrance animation types.",
            examples=["none"],
            title="AnimationType",
        ),
    ] = "none"
    duration: Annotated[int | None, Field(examples=[600])] = 600
    delay: int | None = 0
    easing: Annotated[
        AnimationEasing | None,
        Field(
            description="Enumeration for component animation easing functions.",
            examples=["ease-out"],
            title="AnimationEasing",
        ),
    ] = "ease-out"
    repeat: bool | None = False


class BackInStockDynamicButtonBorderStylesStyle(OpenStrEnum):
    """
    Border pattern enumeration.
    """

    dashed = "dashed"
    dotted = "dotted"
    solid = "solid"


class BackInStockDynamicButtonBorderStyles(KlaviyoModel):
    enabled: bool | None = False
    color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    style: Annotated[
        BackInStockDynamicButtonBorderStylesStyle | None,
        Field(
            description="Border pattern enumeration.",
            examples=["solid"],
            title="BackInStockDynamicButtonBorderStylesStyle",
        ),
    ] = "solid"
    width: Annotated[int | None, Field(examples=[1])] = 1


class BackInStockDynamicButtonDataDisplay(OpenStrEnum):
    """
    Back In Stock Dynamic Button display type enumeration.
    """

    next_to = "NEXT_TO"
    replace = "REPLACE"


class BackInStockDynamicButtonDropShadowStyles(KlaviyoModel):
    enabled: bool | None = False
    color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    blur: Annotated[int | None, Field(examples=[15])] = 15
    x_offset: int | None = 0
    y_offset: int | None = 0


class BackInStockDynamicButtonStylesWidth(OpenStrEnum):
    """
    Back In Stock Dynamic Button display type enumeration.
    """

    fittotext = "fitToText"
    fullwidth = "fullWidth"


class BackInStockDynamicButtonStylesAlignment(OpenStrEnum):
    """
    Horizontal alignment enumeration.
    """

    center = "center"
    left = "left"
    right = "right"


class BackInStockDynamicButtonStyles(KlaviyoModel):
    color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    border_radius: int | None = 0
    height: Annotated[int | None, Field(examples=[44])] = 44
    width: Annotated[
        BackInStockDynamicButtonStylesWidth | None,
        Field(
            description="Back In Stock Dynamic Button display type enumeration.",
            examples=["fullWidth"],
            title="BackInStockDynamicButtonStylesWidth",
        ),
    ] = "fullWidth"
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="BackInStockDynamicButtonStylesAlignment",
        ),
    ] = "center"
    border: BackInStockDynamicButtonBorderStyles | None = None
    drop_shadow: BackInStockDynamicButtonDropShadowStyles | None = None


class BackInStockDynamicButtonTextStylesFontFamilyChoice0(OpenStrEnum):
    """
    Web safe font enumeration.
    """

    arial_black_arial = "Arial Black,Arial"
    arial_helvetica_neue_helvetica_sans_serif = (
        "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    )
    century_gothic_applegothic_arial = "Century Gothic,AppleGothic,Arial"
    comic_sans_ms_comic_sans_cursive = "Comic Sans MS,Comic Sans,cursive"
    courier = "Courier"
    courier_new = "Courier New"
    geneva_arial = "Geneva,Arial"
    georgia = "Georgia"
    helvetica_arial = "Helvetica,Arial"
    lucida_grande_lucida_sans_unicode_lucida_sans_geneva_verdana_sans_serif = (
        "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif"
    )
    lucida_sans_unicode_lucida_sans_geneva_verdana_sans_serif = (
        "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif"
    )
    lucida_lucida_sans_unicode_lucida_sans_geneva_verdana_sans_serif = (
        "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif"
    )
    ms_serif_georgia = "MS Serif,Georgia"
    new_york_georgia = "New York,Georgia"
    palatino_linotype_palatino_georgia = "Palatino Linotype,Palatino,Georgia"
    palatino_georgia = "Palatino,Georgia"
    tahoma_sans_serif = "Tahoma,sans-serif"
    times_new_roman = "Times New Roman"
    trebuchet_ms = "Trebuchet MS"
    verdana = "Verdana"


class FontWeight(IntEnum):
    """
    Font weight enumeration.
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


class BackInStockDynamicButtonTextStyles(KlaviyoModel):
    font_family: Annotated[
        BackInStockDynamicButtonTextStylesFontFamilyChoice0 | str | None,
        Field(examples=["Arial, 'Helvetica Neue', Helvetica, sans-serif"]),
    ] = "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    font_weight: Annotated[
        FontWeight | None, Field(description="Font weight enumeration.", examples=[400])
    ] = 400
    font_color: Annotated[str | None, Field(examples=["#FFFFFF"])] = "#FFFFFF"
    font_style: str | None = None
    text_decoration: str | None = None
    letter_spacing: int | None = 0


class BackInStockProperties(KlaviyoModel):
    tag_allowlist: list[str] | None = None
    tag_blocklist: list[str] | None = None


class BackgroundImageStylesPosition(OpenStrEnum):
    """
    Image position enumeration.
    """

    contain = "contain"
    cover = "cover"
    custom = "custom"


class BackgroundImageStylesVerticalAlignment(OpenStrEnum):
    """
    Vertical alignment enumeration.
    """

    bottom = "bottom"
    center = "center"
    top = "top"


class BackgroundImageStyles(KlaviyoModel):
    horizontal_alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="BackgroundImageStylesHorizontalAlignment",
        ),
    ] = "center"
    width: int | None = None
    position: Annotated[
        BackgroundImageStylesPosition | None,
        Field(
            description="Image position enumeration.",
            examples=["contain"],
            title="BackgroundImageStylesPosition",
        ),
    ] = "contain"
    vertical_alignment: Annotated[
        BackgroundImageStylesVerticalAlignment | None,
        Field(
            description="Vertical alignment enumeration.",
            examples=["center"],
            title="BackgroundImageStylesVerticalAlignment",
        ),
    ] = "center"
    custom_width: int | None = None


class BannerStylesDesktopPosition(OpenStrEnum):
    """
    Positioning of banner forms.
    """

    bottom = "bottom"
    top = "top"


class BannerStyles(KlaviyoModel):
    desktop_position: Annotated[
        BannerStylesDesktopPosition | None,
        Field(
            description="Positioning of banner forms.",
            examples=["top"],
            title="BannerStylesDesktopPosition",
        ),
    ] = "top"
    mobile_position: Annotated[
        BannerStylesDesktopPosition | None,
        Field(
            description="Positioning of banner forms.",
            examples=["top"],
            title="BannerStylesMobilePosition",
        ),
    ] = "top"
    scroll_with_page: Annotated[bool | None, Field(examples=[True])] = True


class BorderStyle(KlaviyoModel):
    radius: Annotated[int | None, Field(examples=[8])] = 8
    color: str | None = None
    style: Annotated[
        BackInStockDynamicButtonBorderStylesStyle | None,
        Field(description="Border pattern enumeration.", title="BorderStyleStyle"),
    ] = None
    thickness: int | None = None


class ButtonDropShadowStyles(BackInStockDynamicButtonDropShadowStyles):
    pass


class ButtonStylesWidth(OpenStrEnum):
    """
    Valid button block widths.
    """

    fill = "fill"
    fit = "fit"


class CartItemCountPropertiesComparison(OpenStrEnum):
    """
    Number comparison enumeration.
    """

    equals = "equals"
    greater_than = "greater_than"
    less_than = "less_than"


class CartItemCountProperties(KlaviyoModel):
    comparison: Annotated[
        CartItemCountPropertiesComparison | None,
        Field(
            description="Number comparison enumeration.",
            title="CartItemCountPropertiesComparison",
        ),
    ] = None
    value: int | None = None


class CartProductPropertiesType(OpenStrEnum):
    """
    Product descriptor enumeration.
    """

    brand = "brand"
    categories = "categories"
    id = "id"
    name = "name"


class CartProductProperties(KlaviyoModel):
    type: Annotated[
        CartProductPropertiesType | None,
        Field(
            description="Product descriptor enumeration.",
            title="CartProductPropertiesType",
        ),
    ] = None
    value: str | None = None


class CartValueProperties(KlaviyoModel):
    comparison: Annotated[
        CartItemCountPropertiesComparison | None,
        Field(
            description="Number comparison enumeration.",
            title="CartValuePropertiesComparison",
        ),
    ] = None
    value: float | None = None


class ChannelPropertiesChannel(OpenStrEnum):
    """
    Channel type enumeration.
    """

    email = "email"
    sms = "sms"


class ChannelProperties(KlaviyoModel):
    channel: Annotated[
        ChannelPropertiesChannel,
        Field(
            description="Channel type enumeration.", title="ChannelPropertiesChannel"
        ),
    ]


class CheckboxesStylesArrangement(OpenStrEnum):
    """
    Arrangement enumeration.
    """

    horizontal = "horizontal"
    vertical = "vertical"


class CloseButtonStylePosition(OpenStrEnum):
    """
    Horizontal position of the close button.
    """

    left = "left"
    right = "right"


class CloseProperties(KlaviyoModel):
    list_id: str | None = None


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class ContinueWithShopAutofill(KlaviyoModel):
    name: Annotated[bool | None, Field(examples=[True])] = True
    birthday: bool | None = False
    locale: bool | None = False
    zip: Annotated[bool | None, Field(examples=[True])] = True
    address: bool | None = False


class ContinueWithShopPhoneConsentChannels(OpenStrEnum):
    """
    Consent channel enumeration.
    """

    sms = "sms"
    whatsapp = "whatsapp"


class ContinueWithShopPhoneConsent(KlaviyoModel):
    channels: list[ContinueWithShopPhoneConsentChannels] | None = None
    disclosure_title: str | None = None
    disclosure_text: str | None = None


class ContinueWithShopPropertiesLayout(OpenStrEnum):
    """
    Shop login button layouts.
    """

    or_ = "or"
    standalone = "standalone"


class ContinueWithShopPropertiesButtonType(OpenStrEnum):
    """
    Shop login button types supported by Continue with Shop.
    """

    claim = "claim"
    continue_ = "continue"


class CountdownTimerPropertiesClockFace(OpenStrEnum):
    """
    Options for displaying a timer.
    """

    flip = "flip"
    simple = "simple"


class CountdownTimerPropertiesAnimation(OpenStrEnum):
    """
    Options for timer completion animations.
    """

    flash = "flash"
    heartbeat = "heartbeat"
    pulse = "pulse"


class CountdownTimerPropertiesLabelFormat(OpenStrEnum):
    """
    Label lengths for countdown timer units.
    """

    double_char = "double_char"
    full = "full"
    shortened = "shortened"
    single_char = "single_char"


class CreateTicketPropertiesAfterSubmit(OpenStrEnum):
    """
    What the form does once the ticket exists.
    """

    close = "close"
    next_step = "next_step"
    redirect = "redirect"


class CreateTicketProperties(KlaviyoModel):
    after_submit: Annotated[
        CreateTicketPropertiesAfterSubmit | None,
        Field(
            description="What the form does once the ticket exists.",
            examples=["next_step"],
            title="CreateTicketPropertiesAfterSubmit",
        ),
    ] = "next_step"
    url: str | None = ""
    new_window: bool | None = False


class CustomCss(KlaviyoModel):
    enabled: bool | None = False
    css: str | None = ""


class CustomHTMLStyles(RootModel[dict[str, Any]]):
    root: Annotated[dict[str, Any], Field(max_length=0)]


class DelayProperties(KlaviyoModel):
    seconds: Annotated[int | None, Field(examples=[5])] = 5


class DeviceProperties(KlaviyoModel):
    device: Annotated[
        AgeGateDisplayDevice | None,
        Field(
            description="Enumeration for mobile and desktop.",
            examples=["desktop"],
            title="DevicePropertiesDevice",
        ),
    ] = "desktop"


class DropShadow(KlaviyoModel):
    enabled: bool | None = False
    blur: Annotated[int | None, Field(examples=[30])] = 30
    color: Annotated[str | None, Field(examples=["rgba(0,0,0,0.15)"])] = (
        "rgba(0,0,0,0.15)"
    )


class EncodedFormResponseStatus(OpenStrEnum):
    """
    The status of the form.
    """

    draft = "draft"
    live = "live"


class ErrorMessages(KlaviyoModel):
    required: Annotated[str | None, Field(examples=["This field is required"])] = (
        "This field is required"
    )
    invalid: Annotated[str | None, Field(examples=["This field is invalid"])] = (
        "This field is invalid"
    )


class FixedTimerConfigurationTimezone(OpenStrEnum):
    africa_abidjan = "Africa/Abidjan"
    africa_accra = "Africa/Accra"
    africa_addis_ababa = "Africa/Addis_Ababa"
    africa_algiers = "Africa/Algiers"
    africa_asmara = "Africa/Asmara"
    africa_asmera = "Africa/Asmera"
    africa_bamako = "Africa/Bamako"
    africa_bangui = "Africa/Bangui"
    africa_banjul = "Africa/Banjul"
    africa_bissau = "Africa/Bissau"
    africa_blantyre = "Africa/Blantyre"
    africa_brazzaville = "Africa/Brazzaville"
    africa_bujumbura = "Africa/Bujumbura"
    africa_cairo = "Africa/Cairo"
    africa_casablanca = "Africa/Casablanca"
    africa_ceuta = "Africa/Ceuta"
    africa_conakry = "Africa/Conakry"
    africa_dakar = "Africa/Dakar"
    africa_dar_es_salaam = "Africa/Dar_es_Salaam"
    africa_djibouti = "Africa/Djibouti"
    africa_douala = "Africa/Douala"
    africa_el_aaiun = "Africa/El_Aaiun"
    africa_freetown = "Africa/Freetown"
    africa_gaborone = "Africa/Gaborone"
    africa_harare = "Africa/Harare"
    africa_johannesburg = "Africa/Johannesburg"
    africa_juba = "Africa/Juba"
    africa_kampala = "Africa/Kampala"
    africa_khartoum = "Africa/Khartoum"
    africa_kigali = "Africa/Kigali"
    africa_kinshasa = "Africa/Kinshasa"
    africa_lagos = "Africa/Lagos"
    africa_libreville = "Africa/Libreville"
    africa_lome = "Africa/Lome"
    africa_luanda = "Africa/Luanda"
    africa_lubumbashi = "Africa/Lubumbashi"
    africa_lusaka = "Africa/Lusaka"
    africa_malabo = "Africa/Malabo"
    africa_maputo = "Africa/Maputo"
    africa_maseru = "Africa/Maseru"
    africa_mbabane = "Africa/Mbabane"
    africa_mogadishu = "Africa/Mogadishu"
    africa_monrovia = "Africa/Monrovia"
    africa_nairobi = "Africa/Nairobi"
    africa_ndjamena = "Africa/Ndjamena"
    africa_niamey = "Africa/Niamey"
    africa_nouakchott = "Africa/Nouakchott"
    africa_ouagadougou = "Africa/Ouagadougou"
    africa_porto_minus_novo = "Africa/Porto-Novo"
    africa_sao_tome = "Africa/Sao_Tome"
    africa_timbuktu = "Africa/Timbuktu"
    africa_tripoli = "Africa/Tripoli"
    africa_tunis = "Africa/Tunis"
    africa_windhoek = "Africa/Windhoek"
    america_adak = "America/Adak"
    america_anchorage = "America/Anchorage"
    america_anguilla = "America/Anguilla"
    america_antigua = "America/Antigua"
    america_araguaina = "America/Araguaina"
    america_argentina_buenos_aires = "America/Argentina/Buenos_Aires"
    america_argentina_catamarca = "America/Argentina/Catamarca"
    america_argentina_comodrivadavia = "America/Argentina/ComodRivadavia"
    america_argentina_cordoba = "America/Argentina/Cordoba"
    america_argentina_jujuy = "America/Argentina/Jujuy"
    america_argentina_la_rioja = "America/Argentina/La_Rioja"
    america_argentina_mendoza = "America/Argentina/Mendoza"
    america_argentina_rio_gallegos = "America/Argentina/Rio_Gallegos"
    america_argentina_salta = "America/Argentina/Salta"
    america_argentina_san_juan = "America/Argentina/San_Juan"
    america_argentina_san_luis = "America/Argentina/San_Luis"
    america_argentina_tucuman = "America/Argentina/Tucuman"
    america_argentina_ushuaia = "America/Argentina/Ushuaia"
    america_aruba = "America/Aruba"
    america_asuncion = "America/Asuncion"
    america_atikokan = "America/Atikokan"
    america_atka = "America/Atka"
    america_bahia = "America/Bahia"
    america_bahia_banderas = "America/Bahia_Banderas"
    america_barbados = "America/Barbados"
    america_belem = "America/Belem"
    america_belize = "America/Belize"
    america_blanc_minus_sablon = "America/Blanc-Sablon"
    america_boa_vista = "America/Boa_Vista"
    america_bogota = "America/Bogota"
    america_boise = "America/Boise"
    america_buenos_aires = "America/Buenos_Aires"
    america_cambridge_bay = "America/Cambridge_Bay"
    america_campo_grande = "America/Campo_Grande"
    america_cancun = "America/Cancun"
    america_caracas = "America/Caracas"
    america_catamarca = "America/Catamarca"
    america_cayenne = "America/Cayenne"
    america_cayman = "America/Cayman"
    america_chicago = "America/Chicago"
    america_chihuahua = "America/Chihuahua"
    america_ciudad_juarez = "America/Ciudad_Juarez"
    america_coral_harbour = "America/Coral_Harbour"
    america_cordoba = "America/Cordoba"
    america_costa_rica = "America/Costa_Rica"
    america_coyhaique = "America/Coyhaique"
    america_creston = "America/Creston"
    america_cuiaba = "America/Cuiaba"
    america_curacao = "America/Curacao"
    america_danmarkshavn = "America/Danmarkshavn"
    america_dawson = "America/Dawson"
    america_dawson_creek = "America/Dawson_Creek"
    america_denver = "America/Denver"
    america_detroit = "America/Detroit"
    america_dominica = "America/Dominica"
    america_edmonton = "America/Edmonton"
    america_eirunepe = "America/Eirunepe"
    america_el_salvador = "America/El_Salvador"
    america_ensenada = "America/Ensenada"
    america_fort_nelson = "America/Fort_Nelson"
    america_fort_wayne = "America/Fort_Wayne"
    america_fortaleza = "America/Fortaleza"
    america_glace_bay = "America/Glace_Bay"
    america_godthab = "America/Godthab"
    america_goose_bay = "America/Goose_Bay"
    america_grand_turk = "America/Grand_Turk"
    america_grenada = "America/Grenada"
    america_guadeloupe = "America/Guadeloupe"
    america_guatemala = "America/Guatemala"
    america_guayaquil = "America/Guayaquil"
    america_guyana = "America/Guyana"
    america_halifax = "America/Halifax"
    america_havana = "America/Havana"
    america_hermosillo = "America/Hermosillo"
    america_indiana_indianapolis = "America/Indiana/Indianapolis"
    america_indiana_knox = "America/Indiana/Knox"
    america_indiana_marengo = "America/Indiana/Marengo"
    america_indiana_petersburg = "America/Indiana/Petersburg"
    america_indiana_tell_city = "America/Indiana/Tell_City"
    america_indiana_vevay = "America/Indiana/Vevay"
    america_indiana_vincennes = "America/Indiana/Vincennes"
    america_indiana_winamac = "America/Indiana/Winamac"
    america_indianapolis = "America/Indianapolis"
    america_inuvik = "America/Inuvik"
    america_iqaluit = "America/Iqaluit"
    america_jamaica = "America/Jamaica"
    america_jujuy = "America/Jujuy"
    america_juneau = "America/Juneau"
    america_kentucky_louisville = "America/Kentucky/Louisville"
    america_kentucky_monticello = "America/Kentucky/Monticello"
    america_knox_in = "America/Knox_IN"
    america_kralendijk = "America/Kralendijk"
    america_la_paz = "America/La_Paz"
    america_lima = "America/Lima"
    america_los_angeles = "America/Los_Angeles"
    america_louisville = "America/Louisville"
    america_lower_princes = "America/Lower_Princes"
    america_maceio = "America/Maceio"
    america_managua = "America/Managua"
    america_manaus = "America/Manaus"
    america_marigot = "America/Marigot"
    america_martinique = "America/Martinique"
    america_matamoros = "America/Matamoros"
    america_mazatlan = "America/Mazatlan"
    america_mendoza = "America/Mendoza"
    america_menominee = "America/Menominee"
    america_merida = "America/Merida"
    america_metlakatla = "America/Metlakatla"
    america_mexico_city = "America/Mexico_City"
    america_miquelon = "America/Miquelon"
    america_moncton = "America/Moncton"
    america_monterrey = "America/Monterrey"
    america_montevideo = "America/Montevideo"
    america_montreal = "America/Montreal"
    america_montserrat = "America/Montserrat"
    america_nassau = "America/Nassau"
    america_new_york = "America/New_York"
    america_nipigon = "America/Nipigon"
    america_nome = "America/Nome"
    america_noronha = "America/Noronha"
    america_north_dakota_beulah = "America/North_Dakota/Beulah"
    america_north_dakota_center = "America/North_Dakota/Center"
    america_north_dakota_new_salem = "America/North_Dakota/New_Salem"
    america_nuuk = "America/Nuuk"
    america_ojinaga = "America/Ojinaga"
    america_panama = "America/Panama"
    america_pangnirtung = "America/Pangnirtung"
    america_paramaribo = "America/Paramaribo"
    america_phoenix = "America/Phoenix"
    america_port_minus_au_minus_prince = "America/Port-au-Prince"
    america_port_of_spain = "America/Port_of_Spain"
    america_porto_acre = "America/Porto_Acre"
    america_porto_velho = "America/Porto_Velho"
    america_puerto_rico = "America/Puerto_Rico"
    america_punta_arenas = "America/Punta_Arenas"
    america_rainy_river = "America/Rainy_River"
    america_rankin_inlet = "America/Rankin_Inlet"
    america_recife = "America/Recife"
    america_regina = "America/Regina"
    america_resolute = "America/Resolute"
    america_rio_branco = "America/Rio_Branco"
    america_rosario = "America/Rosario"
    america_santa_isabel = "America/Santa_Isabel"
    america_santarem = "America/Santarem"
    america_santiago = "America/Santiago"
    america_santo_domingo = "America/Santo_Domingo"
    america_sao_paulo = "America/Sao_Paulo"
    america_scoresbysund = "America/Scoresbysund"
    america_shiprock = "America/Shiprock"
    america_sitka = "America/Sitka"
    america_st_barthelemy = "America/St_Barthelemy"
    america_st_johns = "America/St_Johns"
    america_st_kitts = "America/St_Kitts"
    america_st_lucia = "America/St_Lucia"
    america_st_thomas = "America/St_Thomas"
    america_st_vincent = "America/St_Vincent"
    america_swift_current = "America/Swift_Current"
    america_tegucigalpa = "America/Tegucigalpa"
    america_thule = "America/Thule"
    america_thunder_bay = "America/Thunder_Bay"
    america_tijuana = "America/Tijuana"
    america_toronto = "America/Toronto"
    america_tortola = "America/Tortola"
    america_vancouver = "America/Vancouver"
    america_virgin = "America/Virgin"
    america_whitehorse = "America/Whitehorse"
    america_winnipeg = "America/Winnipeg"
    america_yakutat = "America/Yakutat"
    america_yellowknife = "America/Yellowknife"
    antarctica_casey = "Antarctica/Casey"
    antarctica_davis = "Antarctica/Davis"
    antarctica_dumontdurville = "Antarctica/DumontDUrville"
    antarctica_macquarie = "Antarctica/Macquarie"
    antarctica_mawson = "Antarctica/Mawson"
    antarctica_mcmurdo = "Antarctica/McMurdo"
    antarctica_palmer = "Antarctica/Palmer"
    antarctica_rothera = "Antarctica/Rothera"
    antarctica_south_pole = "Antarctica/South_Pole"
    antarctica_syowa = "Antarctica/Syowa"
    antarctica_troll = "Antarctica/Troll"
    antarctica_vostok = "Antarctica/Vostok"
    arctic_longyearbyen = "Arctic/Longyearbyen"
    asia_aden = "Asia/Aden"
    asia_almaty = "Asia/Almaty"
    asia_amman = "Asia/Amman"
    asia_anadyr = "Asia/Anadyr"
    asia_aqtau = "Asia/Aqtau"
    asia_aqtobe = "Asia/Aqtobe"
    asia_ashgabat = "Asia/Ashgabat"
    asia_ashkhabad = "Asia/Ashkhabad"
    asia_atyrau = "Asia/Atyrau"
    asia_baghdad = "Asia/Baghdad"
    asia_bahrain = "Asia/Bahrain"
    asia_baku = "Asia/Baku"
    asia_bangkok = "Asia/Bangkok"
    asia_barnaul = "Asia/Barnaul"
    asia_beirut = "Asia/Beirut"
    asia_bishkek = "Asia/Bishkek"
    asia_brunei = "Asia/Brunei"
    asia_calcutta = "Asia/Calcutta"
    asia_chita = "Asia/Chita"
    asia_choibalsan = "Asia/Choibalsan"
    asia_chongqing = "Asia/Chongqing"
    asia_chungking = "Asia/Chungking"
    asia_colombo = "Asia/Colombo"
    asia_dacca = "Asia/Dacca"
    asia_damascus = "Asia/Damascus"
    asia_dhaka = "Asia/Dhaka"
    asia_dili = "Asia/Dili"
    asia_dubai = "Asia/Dubai"
    asia_dushanbe = "Asia/Dushanbe"
    asia_famagusta = "Asia/Famagusta"
    asia_gaza = "Asia/Gaza"
    asia_harbin = "Asia/Harbin"
    asia_hebron = "Asia/Hebron"
    asia_ho_chi_minh = "Asia/Ho_Chi_Minh"
    asia_hong_kong = "Asia/Hong_Kong"
    asia_hovd = "Asia/Hovd"
    asia_irkutsk = "Asia/Irkutsk"
    asia_istanbul = "Asia/Istanbul"
    asia_jakarta = "Asia/Jakarta"
    asia_jayapura = "Asia/Jayapura"
    asia_jerusalem = "Asia/Jerusalem"
    asia_kabul = "Asia/Kabul"
    asia_kamchatka = "Asia/Kamchatka"
    asia_karachi = "Asia/Karachi"
    asia_kashgar = "Asia/Kashgar"
    asia_kathmandu = "Asia/Kathmandu"
    asia_katmandu = "Asia/Katmandu"
    asia_khandyga = "Asia/Khandyga"
    asia_kolkata = "Asia/Kolkata"
    asia_krasnoyarsk = "Asia/Krasnoyarsk"
    asia_kuala_lumpur = "Asia/Kuala_Lumpur"
    asia_kuching = "Asia/Kuching"
    asia_kuwait = "Asia/Kuwait"
    asia_macao = "Asia/Macao"
    asia_macau = "Asia/Macau"
    asia_magadan = "Asia/Magadan"
    asia_makassar = "Asia/Makassar"
    asia_manila = "Asia/Manila"
    asia_muscat = "Asia/Muscat"
    asia_nicosia = "Asia/Nicosia"
    asia_novokuznetsk = "Asia/Novokuznetsk"
    asia_novosibirsk = "Asia/Novosibirsk"
    asia_omsk = "Asia/Omsk"
    asia_oral = "Asia/Oral"
    asia_phnom_penh = "Asia/Phnom_Penh"
    asia_pontianak = "Asia/Pontianak"
    asia_pyongyang = "Asia/Pyongyang"
    asia_qatar = "Asia/Qatar"
    asia_qostanay = "Asia/Qostanay"
    asia_qyzylorda = "Asia/Qyzylorda"
    asia_rangoon = "Asia/Rangoon"
    asia_riyadh = "Asia/Riyadh"
    asia_saigon = "Asia/Saigon"
    asia_sakhalin = "Asia/Sakhalin"
    asia_samarkand = "Asia/Samarkand"
    asia_seoul = "Asia/Seoul"
    asia_shanghai = "Asia/Shanghai"
    asia_singapore = "Asia/Singapore"
    asia_srednekolymsk = "Asia/Srednekolymsk"
    asia_taipei = "Asia/Taipei"
    asia_tashkent = "Asia/Tashkent"
    asia_tbilisi = "Asia/Tbilisi"
    asia_tehran = "Asia/Tehran"
    asia_tel_aviv = "Asia/Tel_Aviv"
    asia_thimbu = "Asia/Thimbu"
    asia_thimphu = "Asia/Thimphu"
    asia_tokyo = "Asia/Tokyo"
    asia_tomsk = "Asia/Tomsk"
    asia_ujung_pandang = "Asia/Ujung_Pandang"
    asia_ulaanbaatar = "Asia/Ulaanbaatar"
    asia_ulan_bator = "Asia/Ulan_Bator"
    asia_urumqi = "Asia/Urumqi"
    asia_ust_minus_nera = "Asia/Ust-Nera"
    asia_vientiane = "Asia/Vientiane"
    asia_vladivostok = "Asia/Vladivostok"
    asia_yakutsk = "Asia/Yakutsk"
    asia_yangon = "Asia/Yangon"
    asia_yekaterinburg = "Asia/Yekaterinburg"
    asia_yerevan = "Asia/Yerevan"
    atlantic_azores = "Atlantic/Azores"
    atlantic_bermuda = "Atlantic/Bermuda"
    atlantic_canary = "Atlantic/Canary"
    atlantic_cape_verde = "Atlantic/Cape_Verde"
    atlantic_faeroe = "Atlantic/Faeroe"
    atlantic_faroe = "Atlantic/Faroe"
    atlantic_jan_mayen = "Atlantic/Jan_Mayen"
    atlantic_madeira = "Atlantic/Madeira"
    atlantic_reykjavik = "Atlantic/Reykjavik"
    atlantic_south_georgia = "Atlantic/South_Georgia"
    atlantic_st_helena = "Atlantic/St_Helena"
    atlantic_stanley = "Atlantic/Stanley"
    australia_act = "Australia/ACT"
    australia_adelaide = "Australia/Adelaide"
    australia_brisbane = "Australia/Brisbane"
    australia_broken_hill = "Australia/Broken_Hill"
    australia_canberra = "Australia/Canberra"
    australia_currie = "Australia/Currie"
    australia_darwin = "Australia/Darwin"
    australia_eucla = "Australia/Eucla"
    australia_hobart = "Australia/Hobart"
    australia_lhi = "Australia/LHI"
    australia_lindeman = "Australia/Lindeman"
    australia_lord_howe = "Australia/Lord_Howe"
    australia_melbourne = "Australia/Melbourne"
    australia_nsw = "Australia/NSW"
    australia_north = "Australia/North"
    australia_perth = "Australia/Perth"
    australia_queensland = "Australia/Queensland"
    australia_south = "Australia/South"
    australia_sydney = "Australia/Sydney"
    australia_tasmania = "Australia/Tasmania"
    australia_victoria = "Australia/Victoria"
    australia_west = "Australia/West"
    australia_yancowinna = "Australia/Yancowinna"
    brazil_acre = "Brazil/Acre"
    brazil_denoronha = "Brazil/DeNoronha"
    brazil_east = "Brazil/East"
    brazil_west = "Brazil/West"
    cet = "CET"
    cst6cdt = "CST6CDT"
    canada_atlantic = "Canada/Atlantic"
    canada_central = "Canada/Central"
    canada_eastern = "Canada/Eastern"
    canada_mountain = "Canada/Mountain"
    canada_newfoundland = "Canada/Newfoundland"
    canada_pacific = "Canada/Pacific"
    canada_saskatchewan = "Canada/Saskatchewan"
    canada_yukon = "Canada/Yukon"
    chile_continental = "Chile/Continental"
    chile_easterisland = "Chile/EasterIsland"
    cuba = "Cuba"
    eet = "EET"
    est = "EST"
    est5edt = "EST5EDT"
    egypt = "Egypt"
    eire = "Eire"
    etc_gmt = "Etc/GMT"
    etc_gmt_plus_0 = "Etc/GMT+0"
    etc_gmt_plus_1 = "Etc/GMT+1"
    etc_gmt_plus_10 = "Etc/GMT+10"
    etc_gmt_plus_11 = "Etc/GMT+11"
    etc_gmt_plus_12 = "Etc/GMT+12"
    etc_gmt_plus_2 = "Etc/GMT+2"
    etc_gmt_plus_3 = "Etc/GMT+3"
    etc_gmt_plus_4 = "Etc/GMT+4"
    etc_gmt_plus_5 = "Etc/GMT+5"
    etc_gmt_plus_6 = "Etc/GMT+6"
    etc_gmt_plus_7 = "Etc/GMT+7"
    etc_gmt_plus_8 = "Etc/GMT+8"
    etc_gmt_plus_9 = "Etc/GMT+9"
    etc_gmt_minus_0 = "Etc/GMT-0"
    etc_gmt_minus_1 = "Etc/GMT-1"
    etc_gmt_minus_10 = "Etc/GMT-10"
    etc_gmt_minus_11 = "Etc/GMT-11"
    etc_gmt_minus_12 = "Etc/GMT-12"
    etc_gmt_minus_13 = "Etc/GMT-13"
    etc_gmt_minus_14 = "Etc/GMT-14"
    etc_gmt_minus_2 = "Etc/GMT-2"
    etc_gmt_minus_3 = "Etc/GMT-3"
    etc_gmt_minus_4 = "Etc/GMT-4"
    etc_gmt_minus_5 = "Etc/GMT-5"
    etc_gmt_minus_6 = "Etc/GMT-6"
    etc_gmt_minus_7 = "Etc/GMT-7"
    etc_gmt_minus_8 = "Etc/GMT-8"
    etc_gmt_minus_9 = "Etc/GMT-9"
    etc_gmt0 = "Etc/GMT0"
    etc_greenwich = "Etc/Greenwich"
    etc_uct = "Etc/UCT"
    etc_utc = "Etc/UTC"
    etc_universal = "Etc/Universal"
    etc_zulu = "Etc/Zulu"
    europe_amsterdam = "Europe/Amsterdam"
    europe_andorra = "Europe/Andorra"
    europe_astrakhan = "Europe/Astrakhan"
    europe_athens = "Europe/Athens"
    europe_belfast = "Europe/Belfast"
    europe_belgrade = "Europe/Belgrade"
    europe_berlin = "Europe/Berlin"
    europe_bratislava = "Europe/Bratislava"
    europe_brussels = "Europe/Brussels"
    europe_bucharest = "Europe/Bucharest"
    europe_budapest = "Europe/Budapest"
    europe_busingen = "Europe/Busingen"
    europe_chisinau = "Europe/Chisinau"
    europe_copenhagen = "Europe/Copenhagen"
    europe_dublin = "Europe/Dublin"
    europe_gibraltar = "Europe/Gibraltar"
    europe_guernsey = "Europe/Guernsey"
    europe_helsinki = "Europe/Helsinki"
    europe_isle_of_man = "Europe/Isle_of_Man"
    europe_istanbul = "Europe/Istanbul"
    europe_jersey = "Europe/Jersey"
    europe_kaliningrad = "Europe/Kaliningrad"
    europe_kiev = "Europe/Kiev"
    europe_kirov = "Europe/Kirov"
    europe_kyiv = "Europe/Kyiv"
    europe_lisbon = "Europe/Lisbon"
    europe_ljubljana = "Europe/Ljubljana"
    europe_london = "Europe/London"
    europe_luxembourg = "Europe/Luxembourg"
    europe_madrid = "Europe/Madrid"
    europe_malta = "Europe/Malta"
    europe_mariehamn = "Europe/Mariehamn"
    europe_minsk = "Europe/Minsk"
    europe_monaco = "Europe/Monaco"
    europe_moscow = "Europe/Moscow"
    europe_nicosia = "Europe/Nicosia"
    europe_oslo = "Europe/Oslo"
    europe_paris = "Europe/Paris"
    europe_podgorica = "Europe/Podgorica"
    europe_prague = "Europe/Prague"
    europe_riga = "Europe/Riga"
    europe_rome = "Europe/Rome"
    europe_samara = "Europe/Samara"
    europe_san_marino = "Europe/San_Marino"
    europe_sarajevo = "Europe/Sarajevo"
    europe_saratov = "Europe/Saratov"
    europe_simferopol = "Europe/Simferopol"
    europe_skopje = "Europe/Skopje"
    europe_sofia = "Europe/Sofia"
    europe_stockholm = "Europe/Stockholm"
    europe_tallinn = "Europe/Tallinn"
    europe_tirane = "Europe/Tirane"
    europe_tiraspol = "Europe/Tiraspol"
    europe_ulyanovsk = "Europe/Ulyanovsk"
    europe_uzhgorod = "Europe/Uzhgorod"
    europe_vaduz = "Europe/Vaduz"
    europe_vatican = "Europe/Vatican"
    europe_vienna = "Europe/Vienna"
    europe_vilnius = "Europe/Vilnius"
    europe_volgograd = "Europe/Volgograd"
    europe_warsaw = "Europe/Warsaw"
    europe_zagreb = "Europe/Zagreb"
    europe_zaporozhye = "Europe/Zaporozhye"
    europe_zurich = "Europe/Zurich"
    gb = "GB"
    gb_minus_eire = "GB-Eire"
    gmt = "GMT"
    gmt_plus_0 = "GMT+0"
    gmt_minus_0 = "GMT-0"
    gmt0 = "GMT0"
    greenwich = "Greenwich"
    hst = "HST"
    hongkong = "Hongkong"
    iceland = "Iceland"
    indian_antananarivo = "Indian/Antananarivo"
    indian_chagos = "Indian/Chagos"
    indian_christmas = "Indian/Christmas"
    indian_cocos = "Indian/Cocos"
    indian_comoro = "Indian/Comoro"
    indian_kerguelen = "Indian/Kerguelen"
    indian_mahe = "Indian/Mahe"
    indian_maldives = "Indian/Maldives"
    indian_mauritius = "Indian/Mauritius"
    indian_mayotte = "Indian/Mayotte"
    indian_reunion = "Indian/Reunion"
    iran = "Iran"
    israel = "Israel"
    jamaica = "Jamaica"
    japan = "Japan"
    kwajalein = "Kwajalein"
    libya = "Libya"
    met = "MET"
    mst = "MST"
    mst7mdt = "MST7MDT"
    mexico_bajanorte = "Mexico/BajaNorte"
    mexico_bajasur = "Mexico/BajaSur"
    mexico_general = "Mexico/General"
    nz = "NZ"
    nz_minus_chat = "NZ-CHAT"
    navajo = "Navajo"
    prc = "PRC"
    pst8pdt = "PST8PDT"
    pacific_apia = "Pacific/Apia"
    pacific_auckland = "Pacific/Auckland"
    pacific_bougainville = "Pacific/Bougainville"
    pacific_chatham = "Pacific/Chatham"
    pacific_chuuk = "Pacific/Chuuk"
    pacific_easter = "Pacific/Easter"
    pacific_efate = "Pacific/Efate"
    pacific_enderbury = "Pacific/Enderbury"
    pacific_fakaofo = "Pacific/Fakaofo"
    pacific_fiji = "Pacific/Fiji"
    pacific_funafuti = "Pacific/Funafuti"
    pacific_galapagos = "Pacific/Galapagos"
    pacific_gambier = "Pacific/Gambier"
    pacific_guadalcanal = "Pacific/Guadalcanal"
    pacific_guam = "Pacific/Guam"
    pacific_honolulu = "Pacific/Honolulu"
    pacific_johnston = "Pacific/Johnston"
    pacific_kanton = "Pacific/Kanton"
    pacific_kiritimati = "Pacific/Kiritimati"
    pacific_kosrae = "Pacific/Kosrae"
    pacific_kwajalein = "Pacific/Kwajalein"
    pacific_majuro = "Pacific/Majuro"
    pacific_marquesas = "Pacific/Marquesas"
    pacific_midway = "Pacific/Midway"
    pacific_nauru = "Pacific/Nauru"
    pacific_niue = "Pacific/Niue"
    pacific_norfolk = "Pacific/Norfolk"
    pacific_noumea = "Pacific/Noumea"
    pacific_pago_pago = "Pacific/Pago_Pago"
    pacific_palau = "Pacific/Palau"
    pacific_pitcairn = "Pacific/Pitcairn"
    pacific_pohnpei = "Pacific/Pohnpei"
    pacific_ponape = "Pacific/Ponape"
    pacific_port_moresby = "Pacific/Port_Moresby"
    pacific_rarotonga = "Pacific/Rarotonga"
    pacific_saipan = "Pacific/Saipan"
    pacific_samoa = "Pacific/Samoa"
    pacific_tahiti = "Pacific/Tahiti"
    pacific_tarawa = "Pacific/Tarawa"
    pacific_tongatapu = "Pacific/Tongatapu"
    pacific_truk = "Pacific/Truk"
    pacific_wake = "Pacific/Wake"
    pacific_wallis = "Pacific/Wallis"
    pacific_yap = "Pacific/Yap"
    poland = "Poland"
    portugal = "Portugal"
    roc = "ROC"
    rok = "ROK"
    singapore = "Singapore"
    turkey = "Turkey"
    uct = "UCT"
    us_alaska = "US/Alaska"
    us_aleutian = "US/Aleutian"
    us_arizona = "US/Arizona"
    us_central = "US/Central"
    us_east_minus_indiana = "US/East-Indiana"
    us_eastern = "US/Eastern"
    us_hawaii = "US/Hawaii"
    us_indiana_minus_starke = "US/Indiana-Starke"
    us_michigan = "US/Michigan"
    us_mountain = "US/Mountain"
    us_pacific = "US/Pacific"
    us_samoa = "US/Samoa"
    utc = "UTC"
    universal = "Universal"
    w_minus_su = "W-SU"
    wet = "WET"
    zulu = "Zulu"


class FixedTimerConfiguration(KlaviyoModel):
    type: Annotated[Literal["fixed"], Field(title="FixedTimerConfigurationType")]
    timezone: Annotated[
        FixedTimerConfigurationTimezone, Field(title="FixedTimerConfigurationTimezone")
    ]
    end_time: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None


class FormEngagementLookbackUnit(OpenStrEnum):
    """
    Unit of a lookback window.
    """

    days = "days"
    hours = "hours"
    minutes = "minutes"


class FormEngagementLookback(KlaviyoModel):
    value: int
    unit: Annotated[
        FormEngagementLookbackUnit,
        Field(
            description="Unit of a lookback window.", title="FormEngagementLookbackUnit"
        ),
    ]


class FormEngagementPropertiesEngagement(OpenStrEnum):
    """
    How the visitor engaged with another form.
    """

    submitted = "submitted"
    viewed = "viewed"


class FormEngagementProperties(KlaviyoModel):
    engagement: Annotated[
        FormEngagementPropertiesEngagement | None,
        Field(
            description="How the visitor engaged with another form.",
            examples=["viewed"],
            title="FormEngagementPropertiesEngagement",
        ),
    ] = "viewed"
    form_ids: list[str] | None = None
    lookback: FormEngagementLookback | None = None


class FormEnum(RootModel[Literal["form"]]):
    root: Annotated[Literal["form"], Field(title="FormEnum")]


class FormResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    id: str


class FormPublishJobCreateQueryRelationshipsForm(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[FormResourceIdentifier, Field(title="FormResourceIdentifier")]


class FormPublishJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    form: Annotated[
        FormPublishJobCreateQueryRelationshipsForm,
        Field(title="FormPublishJobCreateQueryRelationshipsForm"),
    ]


class FormResponseStatus(OpenStrEnum):
    """
    Status of the form. A live form with an in-progress draft is considered "live".
    """

    draft = "draft"
    live = "live"


class FormResponseAttributes(KlaviyoModel):
    name: Annotated[
        str, Field(description="Name of the form.", examples=["Cyber Monday Deals"])
    ]
    status: Annotated[
        FormResponseStatus,
        Field(
            description='Status of the form. A live form with an in-progress draft is considered "live".',
            title="FormResponseStatus",
        ),
    ]
    ab_test: Annotated[
        bool,
        Field(
            description="Whether the form has an A/B test configured, regardless of its status."
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the form was created.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the form was last updated.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]


class FormUnpublishJobCreateQueryRelationshipsForm(
    FormPublishJobCreateQueryRelationshipsForm
):
    pass


class FormUnpublishJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    form: Annotated[
        FormUnpublishJobCreateQueryRelationshipsForm,
        Field(title="FormUnpublishJobCreateQueryRelationshipsForm"),
    ]


class FormVersionABTest(KlaviyoModel):
    variation_name: Annotated[
        str, Field(description="This is the name of the AB test variation.")
    ]


class FormVersionEnum(RootModel[Literal["form-version"]]):
    root: Annotated[Literal["form-version"], Field(title="FormVersionEnum")]


class FormVersionResponseFormType(OpenStrEnum):
    """
    The type of form.
    """

    banner = "banner"
    embed = "embed"
    flyout = "flyout"
    full_page = "full_page"
    popup = "popup"


class FormVersionResponseStatus(OpenStrEnum):
    """
    Status of the form version. "live" means it's live on site.
    """

    draft = "draft"
    live = "live"


class FormVersionResponseAttributes(KlaviyoModel):
    form_type: Annotated[
        FormVersionResponseFormType,
        Field(description="The type of form.", title="FormVersionResponseFormType"),
    ]
    variation_name: Annotated[str, Field(description="The name of the form version.")]
    ab_test: FormVersionABTest | None = None
    status: Annotated[
        FormVersionResponseStatus,
        Field(
            description='Status of the form version. "live" means it\'s live on site.',
            title="FormVersionResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the form version was created.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the form version was last updated.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]


class FormVersionResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["form-version"], Field(title="FormVersionEnum")]
    id: str


class GoToInbox(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[Literal["go_to_inbox"], Field(title="GoToInboxType")] = (
        "go_to_inbox"
    )
    properties: None = None


class IafDeeplinkToScreenProperties(KlaviyoModel):
    deep_link_url: str | None = ""
    deep_link_url_ios: str | None = ""
    deep_link_url_android: str | None = ""
    use_separate_deep_link_urls: bool | None = None


class IafOpenUrlProperties(KlaviyoModel):
    web_url: str | None = ""


class ImageAssetProperties(KlaviyoModel):
    src: str | None = None
    alt_text: str | None = None
    original_image_url: str | None = None
    id: int | None = None
    asset_id: int | None = None


class ImageBorderRadius(KlaviyoModel):
    top_left: int | None = 0
    top_right: int | None = 0
    bottom_right: int | None = 0
    bottom_left: int | None = 0


class ImageDropShadowStyles(BackInStockDynamicButtonDropShadowStyles):
    pass


class LinkStyles(KlaviyoModel):
    color: Annotated[str | None, Field(examples=["#0066cc"])] = "#0066cc"
    decoration: Annotated[
        Literal["underline"],
        Field(examples=["underline"], title="LinkStylesDecoration"),
    ] = "underline"


class ListsAndSegmentsProperties(KlaviyoModel):
    allow_list: list[str] | None = None
    deny_list: list[str] | None = None


class LocationPropertiesAllowListChoice0(OpenStrEnum):
    """
    Geographic Regions.
    """

    con_af = "con_AF"
    con_as = "con_AS"
    con_eu = "con_EU"
    con_eup = "con_EUP"
    con_na = "con_NA"
    con_oc = "con_OC"
    con_sa = "con_SA"


class LocationPropertiesAllowListChoice1(OpenStrEnum):
    """
    Geographic Country - ISO 3166-1 alpha-2 country codes.
    """

    ad = "AD"
    ae = "AE"
    af = "AF"
    ag = "AG"
    ai = "AI"
    al = "AL"
    am = "AM"
    an = "AN"
    ao = "AO"
    aq = "AQ"
    ar = "AR"
    as_ = "AS"
    at = "AT"
    au = "AU"
    aw = "AW"
    ax = "AX"
    az = "AZ"
    ba = "BA"
    bb = "BB"
    bd = "BD"
    be = "BE"
    bf = "BF"
    bg = "BG"
    bh = "BH"
    bi = "BI"
    bj = "BJ"
    bm = "BM"
    bn = "BN"
    bo = "BO"
    br = "BR"
    bs = "BS"
    bt = "BT"
    bv = "BV"
    bw = "BW"
    by = "BY"
    bz = "BZ"
    ca = "CA"
    cc = "CC"
    cd = "CD"
    cf = "CF"
    cg = "CG"
    ch = "CH"
    ci = "CI"
    ck = "CK"
    cl = "CL"
    cm = "CM"
    cn = "CN"
    co = "CO"
    cr = "CR"
    cu = "CU"
    cv = "CV"
    cx = "CX"
    cy = "CY"
    cz = "CZ"
    de = "DE"
    dj = "DJ"
    dk = "DK"
    dm = "DM"
    do = "DO"
    dz = "DZ"
    ec = "EC"
    ee = "EE"
    eg = "EG"
    eh = "EH"
    er = "ER"
    es = "ES"
    et = "ET"
    fi = "FI"
    fj = "FJ"
    fk = "FK"
    fm = "FM"
    fo = "FO"
    fr = "FR"
    ga = "GA"
    gb = "GB"
    gd = "GD"
    ge = "GE"
    gf = "GF"
    gg = "GG"
    gh = "GH"
    gi = "GI"
    gl = "GL"
    gm = "GM"
    gn = "GN"
    gp = "GP"
    gq = "GQ"
    gr = "GR"
    gs = "GS"
    gt = "GT"
    gu = "GU"
    gw = "GW"
    gy = "GY"
    hk = "HK"
    hm = "HM"
    hn = "HN"
    hr = "HR"
    ht = "HT"
    hu = "HU"
    id = "ID"
    ie = "IE"
    il = "IL"
    im = "IM"
    in_ = "IN"
    io = "IO"
    iq = "IQ"
    ir = "IR"
    is_ = "IS"
    it = "IT"
    je = "JE"
    jm = "JM"
    jo = "JO"
    jp = "JP"
    ke = "KE"
    kg = "KG"
    kh = "KH"
    ki = "KI"
    km = "KM"
    kn = "KN"
    kp = "KP"
    kr = "KR"
    kw = "KW"
    ky = "KY"
    kz = "KZ"
    la = "LA"
    lb = "LB"
    lc = "LC"
    li = "LI"
    lk = "LK"
    lr = "LR"
    ls = "LS"
    lt = "LT"
    lu = "LU"
    lv = "LV"
    ly = "LY"
    ma = "MA"
    mc = "MC"
    md = "MD"
    me = "ME"
    mg = "MG"
    mh = "MH"
    mk = "MK"
    ml = "ML"
    mm = "MM"
    mn = "MN"
    mo = "MO"
    mp = "MP"
    mq = "MQ"
    mr = "MR"
    ms = "MS"
    mt = "MT"
    mu = "MU"
    mv = "MV"
    mw = "MW"
    mx = "MX"
    my = "MY"
    mz = "MZ"
    na = "NA"
    nc = "NC"
    ne = "NE"
    nf = "NF"
    ng = "NG"
    ni = "NI"
    nl = "NL"
    no = "NO"
    np = "NP"
    nr = "NR"
    nu = "NU"
    nz = "NZ"
    om = "OM"
    pa = "PA"
    pe = "PE"
    pf = "PF"
    pg = "PG"
    ph = "PH"
    pk = "PK"
    pl = "PL"
    pm = "PM"
    pn = "PN"
    pr = "PR"
    ps = "PS"
    pt = "PT"
    pw = "PW"
    py = "PY"
    qa = "QA"
    re = "RE"
    ro = "RO"
    rs = "RS"
    ru = "RU"
    rw = "RW"
    sa = "SA"
    sb = "SB"
    sc = "SC"
    sd = "SD"
    se = "SE"
    sg = "SG"
    sh = "SH"
    si = "SI"
    sj = "SJ"
    sk = "SK"
    sl = "SL"
    sm = "SM"
    sn = "SN"
    so = "SO"
    sr = "SR"
    st = "ST"
    sv = "SV"
    sy = "SY"
    sz = "SZ"
    tc = "TC"
    td = "TD"
    tf = "TF"
    tg = "TG"
    th = "TH"
    tj = "TJ"
    tk = "TK"
    tl = "TL"
    tm = "TM"
    tn = "TN"
    to = "TO"
    tr = "TR"
    tt = "TT"
    tv = "TV"
    tw = "TW"
    tz = "TZ"
    ua = "UA"
    ug = "UG"
    um = "UM"
    us = "US"
    uy = "UY"
    uz = "UZ"
    va = "VA"
    vc = "VC"
    ve = "VE"
    vg = "VG"
    vi = "VI"
    vn = "VN"
    vu = "VU"
    wf = "WF"
    ws = "WS"
    ye = "YE"
    yt = "YT"
    za = "ZA"
    zm = "ZM"
    zw = "ZW"


class LocationProperties(KlaviyoModel):
    allow_list: (
        list[LocationPropertiesAllowListChoice0 | LocationPropertiesAllowListChoice1]
        | None
    ) = None
    deny_list: (
        list[LocationPropertiesAllowListChoice0 | LocationPropertiesAllowListChoice1]
        | None
    ) = None


class Margin(KlaviyoModel):
    left: int | None = 0
    right: int | None = 0
    top: int | None = 0
    bottom: int | None = 0


class MarketingTrackingConsentConfigurationSelectedModel(OpenStrEnum):
    """
    Supported marketing and email-tracking consent models.
    """

    all_tracking_combined_consent = "ALL_TRACKING_COMBINED_CONSENT"
    click_tracking_combined_consent = "CLICK_TRACKING_COMBINED_CONSENT"
    marketing_and_all_email_tracking = "MARKETING_AND_ALL_EMAIL_TRACKING"
    marketing_and_click_tracking = "MARKETING_AND_CLICK_TRACKING"
    marketing_and_open_tracking = "MARKETING_AND_OPEN_TRACKING"
    marketing_open_and_click_tracking = "MARKETING_OPEN_AND_CLICK_TRACKING"
    open_tracking_combined_consent = "OPEN_TRACKING_COMBINED_CONSENT"


class MarketingTrackingConsentConfiguration(KlaviyoModel):
    selected_model: Annotated[
        MarketingTrackingConsentConfigurationSelectedModel,
        Field(
            description="Supported marketing and email-tracking consent models.",
            title="MarketingTrackingConsentConfigurationSelectedModel",
        ),
    ]
    content_by_model: Annotated[
        dict[str, Any],
        Field(title="MarketingTrackingConsentConfigurationContentByModel"),
    ]


class MobileOverlay(KlaviyoModel):
    color: Annotated[str | None, Field(examples=["rgba(20, 20, 20, 0.5)"])] = (
        "rgba(20, 20, 20, 0.5)"
    )
    enabled: Literal[False] | None = False


class NextStepProperties(CloseProperties):
    pass


class Links(KlaviyoModel):
    self: str


class OpenFormProperties(KlaviyoModel):
    close_form: Annotated[bool | None, Field(examples=[True])] = True
    form_id_to_open: str


class Padding(Margin):
    pass


class PageVisitsProperties(KlaviyoModel):
    pages: Annotated[int | None, Field(examples=[3])] = 3


class PhoneNumberConsentChannelSettingsConsentType(OpenStrEnum):
    """
    Consent Type Enum.
    """

    phone_number_only = "phone_number_only"
    promotional = "promotional"
    transactional = "transactional"


class PhoneNumberConsentChannelSettings(KlaviyoModel):
    consent_type: Annotated[
        PhoneNumberConsentChannelSettingsConsentType | None,
        Field(
            description="Consent Type Enum.",
            title="PhoneNumberConsentChannelSettingsConsentType",
        ),
    ] = None


class PostFormPublishJobResponseStatus(OpenStrEnum):
    """
    The status of the job. The publish completes synchronously, so this status does not transition and the job cannot be retrieved later.
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class PostFormPublishJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        PostFormPublishJobResponseStatus,
        Field(
            description="The status of the job. The publish completes synchronously, so this status does not transition and the job cannot be retrieved later.",
            title="PostFormPublishJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the job was created.",
            examples=["2026-07-15T00:00:00Z"],
        ),
    ]


class PostFormUnpublishJobResponseStatus(OpenStrEnum):
    """
    The status of the job. The unpublish completes synchronously, so this status does not transition and the job cannot be retrieved later.
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class PostFormUnpublishJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        PostFormUnpublishJobResponseStatus,
        Field(
            description="The status of the job. The unpublish completes synchronously, so this status does not transition and the job cannot be retrieved later.",
            title="PostFormUnpublishJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the job was created.",
            examples=["2026-07-15T00:00:00Z"],
        ),
    ]


class PromotionalSMSSubscription(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[
        Literal["promotional_sms_subscription"],
        Field(title="PromotionalSMSSubscriptionType"),
    ] = "promotional_sms_subscription"
    properties: None = None


class PropertyFilter(KlaviyoModel):
    property: str
    value: str


class PropertyOption(KlaviyoModel):
    label: str
    value: str


class QuoteStyle(KlaviyoModel):
    font_family: Annotated[
        str | None, Field(examples=["Arial, 'Helvetica Neue', Helvetica, sans-serif"])
    ] = "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    text_color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    character_spacing: int | None = 0
    font_weight: Annotated[int | None, Field(examples=[400])] = 400
    font_style: str | None = None
    text_decoration: str | None = None
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="QuoteStyleAlignment",
        ),
    ] = "center"
    line_height: Annotated[float | None, Field(examples=[1.5])] = 1.5


class RatingStyleShape(OpenStrEnum):
    """
    Enumeration for review shapes.
    """

    circle = "circle"
    heart = "heart"
    star = "star"


class RatingStyle(KlaviyoModel):
    color: Annotated[str | None, Field(examples=["#F8BE00"])] = "#F8BE00"
    empty_color: Annotated[str | None, Field(examples=["#EBEEEF"])] = "#EBEEEF"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    shape: Annotated[
        RatingStyleShape | None,
        Field(
            description="Enumeration for review shapes.",
            examples=["star"],
            title="RatingStyleShape",
        ),
    ] = "star"
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="RatingStyleAlignment",
        ),
    ] = "center"
    character_spacing: float | None = 0


class RedirectProperties(KlaviyoModel):
    list_id: str | None = None
    url: str | None = ""
    new_window: bool | None = False


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResendOptInCode(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Literal[False] | None = False
    type: Annotated[
        Literal["resend_opt_in_code"], Field(title="ResendOptInCodeType")
    ] = "resend_opt_in_code"
    properties: None = None


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class ReviewerNameStyleLayout(OpenStrEnum):
    """
    Enumeration for review name layouts.
    """

    inline = "inline"
    stacked = "stacked"


class ReviewerNameStyle(KlaviyoModel):
    layout: Annotated[
        ReviewerNameStyleLayout | None,
        Field(
            description="Enumeration for review name layouts.",
            examples=["stacked"],
            title="ReviewerNameStyleLayout",
        ),
    ] = "stacked"
    font_family: Annotated[
        str | None, Field(examples=["Arial, 'Helvetica Neue', Helvetica, sans-serif"])
    ] = "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    text_color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    character_spacing: int | None = 0
    font_weight: Annotated[int | None, Field(examples=[400])] = 400
    font_style: str | None = None
    text_decoration: str | None = None
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="ReviewerNameStyleAlignment",
        ),
    ] = "center"
    line_height: Annotated[float | None, Field(examples=[1.5])] = 1.5


class RichTextMargin(KlaviyoModel):
    left: Literal[0] | None = 0
    right: Literal[0] | None = 0
    top: Literal[0] | None = 0
    bottom: int | None = 0


class RichTextStyle(KlaviyoModel):
    font_family: Annotated[
        BackInStockDynamicButtonTextStylesFontFamilyChoice0 | str | None,
        Field(examples=["Arial, 'Helvetica Neue', Helvetica, sans-serif"]),
    ] = "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    font_weight: Annotated[
        FontWeight | None, Field(description="Font weight enumeration.", examples=[400])
    ] = 400
    text_color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    font_style: str | None = None
    text_decoration: str | None = None
    line_spacing: Annotated[float | None, Field(examples=[1])] = 1
    character_spacing: int | None = 0
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["left"],
            title="RichTextStyleAlignment",
        ),
    ] = "left"
    margin: RichTextMargin | None = None


class RichTextStyles(KlaviyoModel):
    body: RichTextStyle | None = None
    link: LinkStyles | None = None
    h1: RichTextStyle | None = None
    h2: RichTextStyle | None = None
    h3: RichTextStyle | None = None
    h4: RichTextStyle | None = None
    h5: RichTextStyle | None = None
    h6: RichTextStyle | None = None


class SMSDisclosureAccountDefault(KlaviyoModel):
    type: Annotated[
        Literal["account_default"], Field(title="SMSDisclosureAccountDefaultType")
    ]
    html: Any | None = None


class SMSDisclosureCustom(KlaviyoModel):
    type: Annotated[Literal["custom"], Field(title="SMSDisclosureCustomType")]
    compliance_company_name: Annotated[
        str | None, Field(examples=["[company name]"])
    ] = "[company name]"
    privacy_policy_url: Annotated[str | None, Field(examples=["[link]"])] = "[link]"
    terms_of_service_url: Annotated[str | None, Field(examples=["[link]"])] = "[link]"
    html: str | None = ""


class SMSDisclosureLinkTextStyle(KlaviyoModel):
    font_family: Annotated[
        BackInStockDynamicButtonTextStylesFontFamilyChoice0 | str | None,
        Field(examples=["Arial, 'Helvetica Neue', Helvetica, sans-serif"]),
    ] = "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    font_weight: Annotated[
        FontWeight | None, Field(description="Font weight enumeration.", examples=[400])
    ] = 400
    character_spacing: int | None = 0
    font_style: str | None = None
    text_decoration: str | None = None
    text_color: Annotated[str | None, Field(examples=["#0066cc"])] = "#0066cc"


class SMSDisclosureTextStyle(KlaviyoModel):
    font_family: Annotated[
        BackInStockDynamicButtonTextStylesFontFamilyChoice0 | str | None,
        Field(examples=["Arial, 'Helvetica Neue', Helvetica, sans-serif"]),
    ] = "Arial, 'Helvetica Neue', Helvetica, sans-serif"
    font_size: Annotated[int | None, Field(examples=[16])] = 16
    font_weight: Annotated[
        FontWeight | None, Field(description="Font weight enumeration.", examples=[400])
    ] = 400
    text_color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    character_spacing: int | None = 0
    font_style: str | None = None
    text_decoration: str | None = None


class ScrollProperties(KlaviyoModel):
    percentage: Annotated[int | None, Field(examples=[30])] = 30


class SideImageSettingsSize(OpenStrEnum):
    """
    Side image size enumeration.
    """

    large = "large"
    medium = "medium"
    small = "small"


class SideImageSettingsAlignment(OpenStrEnum):
    """
    Side image alignment enumeration.
    """

    left = "left"
    right = "right"


class SideImageSettings(KlaviyoModel):
    size: Annotated[
        SideImageSettingsSize | None,
        Field(
            description="Side image size enumeration.",
            examples=["medium"],
            title="SideImageSettingsSize",
        ),
    ] = "medium"
    alignment: Annotated[
        SideImageSettingsAlignment | None,
        Field(
            description="Side image alignment enumeration.",
            examples=["left"],
            title="SideImageSettingsAlignment",
        ),
    ] = "left"
    device_type: list[AgeGateDisplayDevice] | None = None


class SignupCounterPropertiesTimeframe(OpenStrEnum):
    """
    Timeframes for the signup counter lookback.
    """

    timeframe_1_hour = "1_hour"
    timeframe_24_hours = "24_hours"
    timeframe_30_days = "30_days"
    timeframe_7_days = "7_days"


class SignupCounterStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None


class SkipToSuccessProperties(RootModel[dict[str, Any]]):
    root: Annotated[dict[str, Any], Field(max_length=0)]


class SpinToWinSliceConfig(KlaviyoModel):
    label: str
    probability: int
    step_id: str


class SpinToWinSliceStyle(KlaviyoModel):
    background_color: Annotated[str | None, Field(examples=["rgba(0,0,0,1)"])] = (
        "rgba(0,0,0,1)"
    )
    text_color: Annotated[str | None, Field(examples=["rgba(255,255,255,1)"])] = (
        "rgba(255,255,255,1)"
    )


class StaticCouponConfig(KlaviyoModel):
    type: Annotated[Literal["static"], Field(title="StaticCouponConfigType")]
    text: str | None = None


class SubmitBackInStockProperties(CloseProperties):
    pass


class SubmitOptInCode(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[
        Literal["submit_opt_in_code"], Field(title="SubmitOptInCodeType")
    ] = "submit_opt_in_code"
    properties: None = None


class SubscribeViaSMSProperties(KlaviyoModel):
    opt_in_keyword: Annotated[str | None, Field(...)]
    opt_in_message: str
    sending_number: Annotated[str | None, Field(...)]


class SubscribeViaWhatsAppProperties(SubscribeViaSMSProperties):
    pass


class TeaserDisplayOrder(OpenStrEnum):
    """
    Teaser display order enumeration.
    """

    after = "after"
    before = "before"
    before_and_after = "before_and_after"


class TeaserTeaserType(OpenStrEnum):
    """
    Teaser display order enumeration.
    """

    circle = "circle"
    corner = "corner"
    rectangle = "rectangle"


class TeaserLocation(OpenStrEnum):
    """
    Display location enumeration.
    """

    bottom_center = "bottom_center"
    bottom_left = "bottom_left"
    bottom_right = "bottom_right"
    center_left = "center_left"
    center_right = "center_right"
    top_center = "top_center"
    top_left = "top_left"
    top_right = "top_right"


class TeaserSize(OpenStrEnum):
    """
    Teaser size enumeration.
    """

    custom = "custom"
    large = "large"
    medium = "medium"
    small = "small"


class TextStyleOverrides(KlaviyoModel):
    font_family: BackInStockDynamicButtonTextStylesFontFamilyChoice0 | str | None = None
    font_size: int | None = None
    font_weight: Annotated[
        FontWeight | None, Field(description="Font weight enumeration.")
    ] = 400
    character_spacing: int | None = None
    text_color: str | None = None


class TextStyleV0(SMSDisclosureTextStyle):
    pass


class TriggerBaseProperties(RootModel[dict[str, Any]]):
    root: Annotated[dict[str, Any], Field(max_length=0)]


class URLPatternsProperties(ListsAndSegmentsProperties):
    pass


class UnidentifiedProfiles(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    properties: TriggerBaseProperties | None = None
    type: Annotated[
        Literal["unidentified_profiles"], Field(title="UnidentifiedProfilesType")
    ] = "unidentified_profiles"


class UniqueCouponConfigIntegration(OpenStrEnum):
    """
    Coupon integration types for unique coupon blocks.
    """

    api = "api"
    magento_two = "magento_two"
    prestashop = "prestashop"
    shopify = "shopify"
    uploaded = "uploaded"
    woocommerce = "woocommerce"


class UniqueCouponConfig(KlaviyoModel):
    type: Annotated[Literal["unique"], Field(title="UniqueCouponConfigType")] = "unique"
    id: int | None = None
    code: str | None = None
    fallback_coupon_code: str | None = None
    integration: Annotated[
        UniqueCouponConfigIntegration | None,
        Field(
            description="Coupon integration types for unique coupon blocks.",
            examples=["shopify"],
            title="UniqueCouponConfigIntegration",
        ),
    ] = "shopify"


class VariableTimerConfiguration(KlaviyoModel):
    type: Annotated[Literal["variable"], Field(title="VariableTimerConfigurationType")]
    days: int
    hours: int
    minutes: int


class VerifiedBadgeStyleColorAsset(OpenStrEnum):
    """
    Available review verified-badge assets.
    """

    blue = "blue"
    dark = "dark"
    light = "light"


class VerifiedBadgeStyle(KlaviyoModel):
    size: Annotated[int | None, Field(examples=[10])] = 10
    color_asset: Annotated[
        VerifiedBadgeStyleColorAsset | None,
        Field(
            description="Available review verified-badge assets.",
            examples=["blue"],
            title="VerifiedBadgeStyleColorAsset",
        ),
    ] = "blue"


class VersionType(OpenStrEnum):
    """
    Form type enumeration.
    """

    banner = "banner"
    embed = "embed"
    flyout = "flyout"
    full_screen = "full_screen"
    popup = "popup"


class VersionStatus(OpenStrEnum):
    """
    Form status enumeration.
    """

    draft = "draft"
    live = "live"


class VersionChannel(OpenStrEnum):
    """
    Form channel type enumeration.
    """

    in_app = "IN_APP"
    web = "WEB"


class VersionPropertiesRuleBasedTriggerEvaluation(OpenStrEnum):
    """
    Side image alignment enumeration.
    """

    all = "all"
    any = "any"


class VersionProperties(KlaviyoModel):
    side_image_settings: SideImageSettings | None = None
    click_outside_to_close: list[AgeGateDisplayDevice] | None = None
    rule_based_trigger_evaluation: Annotated[
        VersionPropertiesRuleBasedTriggerEvaluation | None,
        Field(
            description="Side image alignment enumeration.",
            examples=["any"],
            title="VersionPropertiesRuleBasedTriggerEvaluation",
        ),
    ] = "any"
    record_utm_params_on_submit: bool | None = False
    show_close_button: Annotated[bool | None, Field(examples=[True])] = True
    accessible_name: str | None = None


class VersionStylesWidth(OpenStrEnum):
    """
    Version width enumeration.
    """

    custom = "custom"
    full = "full"
    large = "large"
    medium = "medium"
    small = "small"


class VisitorCountryCriterionOperator(OpenStrEnum):
    """
    Whether the visitor's country or region must be in the listed codes.
    """

    in_ = "in"
    nin = "nin"


class VisitorCountryCriterion(KlaviyoModel):
    type: Annotated[
        Literal["visitor-country"], Field(title="VisitorCountryCriterionType")
    ]
    operator: Annotated[
        VisitorCountryCriterionOperator,
        Field(
            description="Whether the visitor's country or region must be in the listed codes.",
            title="VisitorCountryCriterionOperator",
        ),
    ]
    codes: list[LocationPropertiesAllowListChoice0 | LocationPropertiesAllowListChoice1]


class AfterCloseTimeout(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["after_close_or_submit_timeout"], Field(title="AfterCloseTimeoutType")
    ] = "after_close_or_submit_timeout"
    properties: AfterCloseTimeoutProperties | None = None


class BackInStock(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["back_in_stock"], Field(title="BackInStockType")] = (
        "back_in_stock"
    )
    properties: BackInStockProperties | None = None


class BackInStockDynamicButtonData(KlaviyoModel):
    label: str | None = ""
    display: Annotated[
        BackInStockDynamicButtonDataDisplay | None,
        Field(
            description="Back In Stock Dynamic Button display type enumeration.",
            examples=["REPLACE"],
            title="BackInStockDynamicButtonDataDisplay",
        ),
    ] = "REPLACE"
    text_styles: BackInStockDynamicButtonTextStyles | None = None
    button_styles: BackInStockDynamicButtonStyles | None = None


class BackgroundImage(KlaviyoModel):
    styles: BackgroundImageStyles | None = None
    properties: ImageAssetProperties


class ButtonStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    width: Annotated[
        ButtonStylesWidth | None,
        Field(
            description="Valid button block widths.",
            examples=["fill"],
            title="ButtonStylesWidth",
        ),
    ] = "fill"
    inner_padding: Padding | None = None
    height: Annotated[int | Literal["auto"] | None, Field(examples=[50])] = 50
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="ButtonStylesAlignment",
        ),
    ] = "center"
    hover_background_color: str | None = None
    hover_text_color: str | None = None
    border_styles: BorderStyle | None = None
    text_styles: TextStyleV0 | None = None
    color: str | None = None
    drop_shadow: ButtonDropShadowStyles | None = None


class CartContentProperties(KlaviyoModel):
    value: CartValueProperties | None = None
    items: CartItemCountProperties | None = None
    product: CartProductProperties | None = None


class CartItemCount(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["cart_item_count"], Field(title="CartItemCountType")] = (
        "cart_item_count"
    )
    properties: CartItemCountProperties | None = None


class CartProduct(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["cart_product"], Field(title="CartProductType")] = (
        "cart_product"
    )
    properties: CartProductProperties | None = None


class CartValue(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["cart_value"], Field(title="CartValueType")] = "cart_value"
    properties: CartValueProperties | None = None


class Channel(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["channel"], Field(title="ChannelType")] = "channel"
    properties: ChannelProperties


class ChannelSettings(KlaviyoModel):
    sms: PhoneNumberConsentChannelSettings | None = None
    whatsapp: PhoneNumberConsentChannelSettings | None = None


class Close(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: bool
    type: Annotated[Literal["close"], Field(title="CloseType")] = "close"
    properties: CloseProperties | None = None


class CloseButtonStyle(KlaviyoModel):
    background_color: Annotated[
        str | None, Field(examples=["rgba(180, 187, 195, 0.65)"])
    ] = "rgba(180, 187, 195, 0.65)"
    outline_color: Annotated[str | None, Field(examples=["#FFFFFF"])] = "#FFFFFF"
    color: Annotated[str | None, Field(examples=["#FFFFFF"])] = "#FFFFFF"
    stroke: Annotated[float | None, Field(examples=[2])] = 2
    size: Annotated[int | None, Field(examples=[20])] = 20
    margin: Margin | None = None
    position: Annotated[
        CloseButtonStylePosition | None,
        Field(
            description="Horizontal position of the close button.",
            title="CloseButtonStylePosition",
        ),
    ] = None


class ColumnStyles(KlaviyoModel):
    background_image: BackgroundImage | None = None
    background_color: str | None = None


class ContinueWithShopStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    border_radius: str | None = None
    x_spacing_base: str | None = None
    font_size: str | None = None
    line_height: str | None = None
    shop_pay_button_border_radius: str | None = None
    shop_pay_button_height: str | None = None
    shop_pay_button_width: str | None = None


class CountdownTimerStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    text_styles: TextStyleV0 | None = None
    card_color: Annotated[str | None, Field(examples=["rgba(100,100,100, 1.0)"])] = (
        "rgba(100,100,100, 1.0)"
    )
    label_font_size: Annotated[int | None, Field(examples=[12])] = 12
    label_font_weight: Annotated[
        FontWeight | None, Field(description="Font weight enumeration.", examples=[400])
    ] = 400


class CouponStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    text_styles: TextStyleV0 | None = None
    border_styles: BorderStyle | None = None
    coupon_background_color: Annotated[str | None, Field(examples=["#EEEEEE"])] = (
        "#EEEEEE"
    )


class CreateTicket(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["create_ticket"], Field(title="CreateTicketType")] = (
        "create_ticket"
    )
    submit: Literal[False] | None = False
    properties: CreateTicketProperties | None = None


class CustomJavascript(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    properties: TriggerBaseProperties | None = None
    type: Annotated[
        Literal["custom_javascript"], Field(title="CustomJavascriptType")
    ] = "custom_javascript"


class Delay(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["delay"], Field(title="DelayType")] = "delay"
    properties: DelayProperties | None = None


class Device(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["device"], Field(title="DeviceType")] = "device"
    properties: DeviceProperties | None = None


class DisplayConditionStanza(KlaviyoModel):
    criteria: list[VisitorCountryCriterion]


class DisplayConditions(KlaviyoModel):
    stanzas: list[DisplayConditionStanza] | None = None


class DropdownProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    property_name: str
    label: str | None = None
    show_label: bool | None = False
    required: bool | None = False
    error_messages: ErrorMessages | None = None
    options: list[PropertyOption]
    placeholder: str | None = None


class DynamicButton(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["BACK_IN_STOCK_OPEN"],
        Field(
            description="Dynamic Button type enumeration.", title="DynamicButtonType"
        ),
    ] = "BACK_IN_STOCK_OPEN"
    data: BackInStockDynamicButtonData


class EmailProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    placeholder: str | None = None
    required: bool | None = False
    error_messages: ErrorMessages | None = None
    property_name: Annotated[
        Literal["$email"],
        Field(examples=["$email"], title="EmailPropertiesPropertyName"),
    ] = "$email"


class ExitIntent(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    properties: TriggerBaseProperties | None = None
    type: Annotated[Literal["exit_intent"], Field(title="ExitIntentType")] = (
        "exit_intent"
    )


class FormEngagement(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["form_engagement"], Field(title="FormEngagementType")] = (
        "form_engagement"
    )
    properties: FormEngagementProperties | None = None


class FormPublishJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["form-publish-job"], Field(title="FormPublishJobEnum")]
    relationships: Annotated[
        FormPublishJobCreateQueryRelationships,
        Field(title="FormPublishJobCreateQueryRelationships"),
    ]


class FormResponseRelationshipsFormVersions(KlaviyoModel):
    data: list[FormVersionResponseResource | FormVersionResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class FormResponseRelationships(KlaviyoModel):
    form_versions: Annotated[
        FormResponseRelationshipsFormVersions | None,
        Field(alias="form-versions", title="FormResponseRelationshipsFormVersions"),
    ] = None


class FormResponseResource(KlaviyoModel):
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    id: Annotated[
        str,
        Field(description="ID of the form. Generated by Klaviyo.", examples=["Y6nRLr"]),
    ]
    attributes: Annotated[FormResponseAttributes, Field(title="FormResponseAttributes")]
    relationships: Annotated[
        FormResponseRelationships | None, Field(title="FormResponseRelationships")
    ] = None
    links: Links


class FormUnpublishJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["form-unpublish-job"], Field(title="FormUnpublishJobEnum")]
    relationships: Annotated[
        FormUnpublishJobCreateQueryRelationships,
        Field(title="FormUnpublishJobCreateQueryRelationships"),
    ]


class FormVersionResponseRelationshipsForm(KlaviyoModel):
    data: Annotated[
        FormResponseResource | FormResourceIdentifier | None,
        Field(title="FormResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class FormVersionResponseRelationships(KlaviyoModel):
    form: Annotated[
        FormVersionResponseRelationshipsForm | None,
        Field(title="FormVersionResponseRelationshipsForm"),
    ] = None


class FormVersionResponseResource(KlaviyoModel):
    type: Annotated[Literal["form-version"], Field(title="FormVersionEnum")] = (
        "form-version"
    )
    id: Annotated[
        str,
        Field(
            description="ID of the form version. Generated by Klaviyo.",
            examples=["1234567"],
        ),
    ]
    attributes: Annotated[
        FormVersionResponseAttributes, Field(title="FormVersionResponseAttributes")
    ]
    relationships: Annotated[
        FormVersionResponseRelationships | None,
        Field(title="FormVersionResponseRelationships"),
    ] = None
    links: Links


class GetFormResponse(KlaviyoModel):
    data: Annotated[FormResponseResource, Field(title="GetFormResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFormResponseCollection(KlaviyoModel):
    data: list[FormResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetFormVersionFormRelationshipResponse(KlaviyoModel):
    data: Annotated[FormResourceIdentifier, Field(title="FormResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFormVersionResponseCollection(KlaviyoModel):
    data: list[FormVersionResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetFormVersionResponse(KlaviyoModel):
    data: FormVersionResponseResource
    included: list[FormResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFormVersionsRelationshipsResponseCollection(KlaviyoModel):
    data: list[FormVersionResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class HTMLTextProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    content: str | None = ""


class HTMLTextStyles(SignupCounterStyles):
    pass


class IafDeeplinkToScreen(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[
        Literal["iaf_deeplink_to_screen"], Field(title="IafDeeplinkToScreenType")
    ] = "iaf_deeplink_to_screen"
    properties: IafDeeplinkToScreenProperties


class IafOpenUrl(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[Literal["iaf_open_url"], Field(title="IafOpenUrlType")] = (
        "iaf_open_url"
    )
    properties: IafOpenUrlProperties


class IdentifiedProfiles(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    properties: TriggerBaseProperties | None = None
    type: Annotated[
        Literal["identified_profiles"], Field(title="IdentifiedProfilesType")
    ] = "identified_profiles"


class ImageProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    image: Annotated[ImageAssetProperties | None, Field(...)]
    additional_fields: list[AdditionalField] | None = None


class ImageStyles(KlaviyoModel):
    horizontal_alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="ImageStylesHorizontalAlignment",
        ),
    ] = "center"
    width: int | None = None
    padding: Padding | None = None
    background_color: str | None = None
    drop_shadow: ImageDropShadowStyles | None = None
    border_radius: ImageBorderRadius | None = None


class InputStyleOverrides(KlaviyoModel):
    enabled: bool | None = False
    input_text_styles: TextStyleOverrides | None = None
    label_text_styles: TextStyleOverrides | None = None
    placeholder_text_styles: TextStyleOverrides | None = None
    background_color: str | None = None
    border_color: str | None = None
    border_focus_color: str | None = None
    focus_outline_color: str | None = None
    corner_radius: int | None = None
    field_height: int | None = None


class InputStyles(KlaviyoModel):
    text_styles: TextStyleV0 | None = None
    label_color: Annotated[str | None, Field(examples=["#303B43"])] = "#303B43"
    text_color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    placeholder_color: Annotated[str | None, Field(examples=["#949596"])] = "#949596"
    background_color: Annotated[str | None, Field(examples=["#FFFFFF"])] = "#FFFFFF"
    border_color: Annotated[str | None, Field(examples=["#949596"])] = "#949596"
    border_focus_color: Annotated[str | None, Field(examples=["#000000"])] = "#000000"
    focus_outline_color: Annotated[str | None, Field(examples=["#1C65AD"])] = "#1C65AD"
    corner_radius: Annotated[int | None, Field(examples=[2])] = 2
    field_height: Annotated[int | None, Field(examples=[38])] = 38


class ListsAndSegments(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["lists_and_segments"], Field(title="ListsAndSegmentsType")
    ] = "lists_and_segments"
    properties: ListsAndSegmentsProperties


class Location(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["location"], Field(title="LocationType")] = "location"
    properties: LocationProperties


class MarketingTrackingConsentCheckboxProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    error_messages: ErrorMessages | None = None
    required: Literal[False] | None = False
    property_name: Annotated[
        Literal["opt_in_marketing_tracking_consent"],
        Field(
            examples=["opt_in_marketing_tracking_consent"],
            title="MarketingTrackingConsentCheckboxPropertiesPropertyName",
        ),
    ] = "opt_in_marketing_tracking_consent"
    placeholder: None = None
    marketing_tracking_consent: MarketingTrackingConsentConfiguration


class MarketingTrackingConsentCheckboxStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    input_styles: InputStyleOverrides | None = None
    horizontal_alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["left"],
            title="MarketingTrackingConsentCheckboxStylesHorizontalAlignment",
        ),
    ] = "left"


class NextStep(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: bool
    type: Annotated[Literal["next_step"], Field(title="NextStepType")] = "next_step"
    properties: NextStepProperties | None = None


class OpenForm(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["open_form"], Field(title="OpenFormType")] = "open_form"
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    properties: OpenFormProperties


class OptInCodeProperties(KlaviyoModel):
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    placeholder: str | None = None
    error_messages: ErrorMessages | None = None
    property_name: Annotated[
        Literal["opt_in_code"],
        Field(examples=["opt_in_code"], title="OptInCodePropertiesPropertyName"),
    ] = "opt_in_code"
    required: Annotated[Literal[True] | None, Field(examples=[True])] = True
    display_device: list[AgeGateDisplayDevice] | None = None


class OptInCodeStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    input_styles: InputStyleOverrides | None = None


class PageVisits(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["page_visits"], Field(title="PageVisitsType")] = (
        "page_visits"
    )
    properties: PageVisitsProperties | None = None


class PhoneNumberProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    placeholder: str | None = None
    required: bool | None = False
    error_messages: ErrorMessages | None = None
    property_name: Annotated[str | None, Field(examples=["$phone_number"])] = (
        "$phone_number"
    )
    sms_consent_type: list[PhoneNumberConsentChannelSettingsConsentType] | None = None
    channel_settings: ChannelSettings | None = None


class PhoneNumberStyles(OptInCodeStyles):
    pass


class PostFormPublishJobResponseRelationshipsForm(FormVersionResponseRelationshipsForm):
    pass


class PostFormPublishJobResponseRelationships(KlaviyoModel):
    form: Annotated[
        PostFormPublishJobResponseRelationshipsForm | None,
        Field(title="PostFormPublishJobResponseRelationshipsForm"),
    ] = None


class PostFormPublishJobResponseData(KlaviyoModel):
    type: Annotated[Literal["form-publish-job"], Field(title="FormPublishJobEnum")] = (
        "form-publish-job"
    )
    id: Annotated[str, Field(description="ID of the publish job.")]
    attributes: Annotated[
        PostFormPublishJobResponseAttributes,
        Field(title="PostFormPublishJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostFormPublishJobResponseRelationships | None,
        Field(title="PostFormPublishJobResponseRelationships"),
    ] = None
    links: Links


class PostFormPublishJobResponse(KlaviyoModel):
    data: Annotated[
        PostFormPublishJobResponseData, Field(title="PostFormPublishJobResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostFormUnpublishJobResponseRelationshipsForm(
    FormVersionResponseRelationshipsForm
):
    pass


class PostFormUnpublishJobResponseRelationships(KlaviyoModel):
    form: Annotated[
        PostFormUnpublishJobResponseRelationshipsForm | None,
        Field(title="PostFormUnpublishJobResponseRelationshipsForm"),
    ] = None


class PostFormUnpublishJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["form-unpublish-job"], Field(title="FormUnpublishJobEnum")
    ] = "form-unpublish-job"
    id: Annotated[str, Field(description="ID of the unpublish job.")]
    attributes: Annotated[
        PostFormUnpublishJobResponseAttributes,
        Field(title="PostFormUnpublishJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostFormUnpublishJobResponseRelationships | None,
        Field(title="PostFormUnpublishJobResponseRelationships"),
    ] = None
    links: Links


class PostFormUnpublishJobResponse(KlaviyoModel):
    data: Annotated[
        PostFormUnpublishJobResponseData,
        Field(title="PostFormUnpublishJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PreviouslySubmitted(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    properties: TriggerBaseProperties | None = None
    type: Annotated[
        Literal["previously_submitted"], Field(title="PreviouslySubmittedType")
    ] = "previously_submitted"


class ProfileEventTrackedProperties(KlaviyoModel):
    metric: str | None = ""
    property_filters: list[PropertyFilter] | None = None
    delay_seconds: int | None = None


class RadioButtonsProperties(DropdownProperties):
    pass


class RadioButtonsStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    input_styles: InputStyleOverrides | None = None
    arrangement: Annotated[
        CheckboxesStylesArrangement | None,
        Field(
            description="Arrangement enumeration.",
            examples=["vertical"],
            title="RadioButtonsStylesArrangement",
        ),
    ] = "vertical"
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["left"],
            title="RadioButtonsStylesAlignment",
        ),
    ] = "left"


class Redirect(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: bool
    type: Annotated[Literal["redirect"], Field(title="RedirectType")] = "redirect"
    properties: RedirectProperties


class ReviewProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    author: str | None = None
    content: str | None = None
    rating: Annotated[int | None, Field(examples=[5])] = 5
    verified: bool | None = False
    review_id: int | None = None
    show_rating: Annotated[bool | None, Field(examples=[True])] = True
    show_author: Annotated[bool | None, Field(examples=[True])] = True
    show_verified: Annotated[bool | None, Field(examples=[True])] = True


class ReviewStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    rating_style: RatingStyle | None = None
    quote_style: QuoteStyle | None = None
    reviewer_name_style: ReviewerNameStyle | None = None
    verified_badge_style: VerifiedBadgeStyle | None = None
    block_background_color: Annotated[
        str | None, Field(examples=["rgba(255, 255, 255, 0)"])
    ] = "rgba(255, 255, 255, 0)"


class SMSConsentCheckboxProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    error_messages: ErrorMessages | None = None
    required: Literal[False] | None = False
    property_name: Annotated[
        Literal["opt_in_promotional_sms"],
        Field(
            examples=["opt_in_promotional_sms"],
            title="SMSConsentCheckboxPropertiesPropertyName",
        ),
    ] = "opt_in_promotional_sms"
    checkbox_text: str
    placeholder: None = None
    channels: list[ContinueWithShopPhoneConsentChannels] | None = None


class SMSConsentCheckboxStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    input_styles: InputStyleOverrides | None = None
    horizontal_alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["left"],
            title="SMSConsentCheckboxStylesHorizontalAlignment",
        ),
    ] = "left"


class SMSDisclosureProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    content: (
        Annotated[
            SMSDisclosureCustom | SMSDisclosureAccountDefault | None,
            Field(discriminator="type"),
        ]
        | Annotated[UnknownVariant, KnownKinds("type", "account_default", "custom")]
    ) = None


class SMSDisclosureStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    link_styles: SMSDisclosureLinkTextStyle | None = None
    text_styles: SMSDisclosureTextStyle | None = None


class ScratchCardProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    revealed_content: str | None = ""
    prompt_text: str | None = None
    reveal_threshold: Annotated[int | None, Field(examples=[50])] = 50


class ScratchCardStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    cover_color: Annotated[str | None, Field(examples=["rgba(201,166,70,1)"])] = (
        "rgba(201,166,70,1)"
    )
    cover_image: BackgroundImage | None = None
    border_styles: BorderStyle | None = None
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["center"],
            title="ScratchCardStylesAlignment",
        ),
    ] = "center"
    full_width: Annotated[bool | None, Field(examples=[True])] = True
    width: Annotated[int | None, Field(examples=[300])] = 300
    height: Annotated[int | None, Field(examples=[210])] = 210
    text_styles: TextStyleV0 | None = None
    prompt_text_styles: TextStyleV0 | None = None


class Scroll(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["scroll_percentage"], Field(title="ScrollType")] = (
        "scroll_percentage"
    )
    properties: ScrollProperties | None = None


class SignupCounterProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    timeframe: Annotated[
        SignupCounterPropertiesTimeframe,
        Field(
            description="Timeframes for the signup counter lookback.",
            title="SignupCounterPropertiesTimeframe",
        ),
    ]
    min_submits: int
    content: str


class SkipToSuccess(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["skip_to_success"], Field(title="SkipToSuccessType")] = (
        "skip_to_success"
    )
    submit: Literal[False] | None = False
    properties: SkipToSuccessProperties


class SpinToWinProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    duplicate_slices: bool | None = False
    slices: list[SpinToWinSliceConfig]


class SpinToWinStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    slice_styles: list[SpinToWinSliceStyle] | None = None
    text_styles: TextStyleV0 | None = None
    center_color: Annotated[str | None, Field(examples=["rgba(255,255,255,1)"])] = (
        "rgba(255,255,255,1)"
    )
    outline_color: Annotated[str | None, Field(examples=["rgba(0,0,0,1)"])] = (
        "rgba(0,0,0,1)"
    )
    outline_thickness: Annotated[int | None, Field(examples=[12])] = 12
    pin_color: Annotated[str | None, Field(examples=["rgba(255,255,255,1)"])] = (
        "rgba(255,255,255,1)"
    )
    wheel_size: Annotated[int | None, Field(examples=[400])] = 400


class SubmitBackInStock(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["submit_back_in_stock"], Field(title="SubmitBackInStockType")
    ] = "submit_back_in_stock"
    properties: SubmitBackInStockProperties | None = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True


class SubscribeViaSMS(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[
        Literal["subscribe_via_sms"], Field(title="SubscribeViaSMSType")
    ] = "subscribe_via_sms"
    properties: SubscribeViaSMSProperties


class SubscribeViaWhatsApp(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    submit: Annotated[Literal[True] | None, Field(examples=[True])] = True
    type: Annotated[
        Literal["subscribe_via_whatsapp"], Field(title="SubscribeViaWhatsAppType")
    ] = "subscribe_via_whatsapp"
    properties: SubscribeViaWhatsAppProperties


class TeaserStyles(KlaviyoModel):
    background_color: Annotated[str | None, Field(examples=["#FFFFFF"])] = "#FFFFFF"
    drop_shadow: DropShadow | None = None
    corner_radius: Annotated[int | None, Field(examples=[4])] = 4
    background_image: BackgroundImage | None = None
    close_button: CloseButtonStyle | None = None
    margin: Margin | None = None


class TextAreaProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    property_name: str
    label: str | None = None
    show_label: bool | None = False
    placeholder: str | None = None
    required: bool | None = False
    error_messages: ErrorMessages | None = None


class TextAreaStyles(OptInCodeStyles):
    pass


class TextProperties(TextAreaProperties):
    pass


class TextStyles(OptInCodeStyles):
    pass


class URLPatterns(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["url_patterns"], Field(title="URLPatternsType")] = (
        "url_patterns"
    )
    properties: URLPatternsProperties | None = None


class VersionStyles(KlaviyoModel):
    wrap_content: Literal[False] | None = False
    border_styles: BorderStyle | None = None
    close_button: CloseButtonStyle | None = None
    margin: Margin | None = None
    padding: Padding | None = None
    minimum_height: Annotated[int | None, Field(examples=[250])] = 250
    width: Annotated[
        VersionStylesWidth | None,
        Field(
            description="Version width enumeration.",
            examples=["medium"],
            title="VersionStylesWidth",
        ),
    ] = "medium"
    custom_width: int | None = None
    background_image: BackgroundImage | None = None
    background_color: Annotated[str | None, Field(examples=["#FFFFFF"])] = "#FFFFFF"
    input_styles: InputStyles | None = None
    drop_shadow: DropShadow | None = None
    overlay_color: Annotated[str | None, Field(examples=["rgba(20,20,20,0.6)"])] = (
        "rgba(20,20,20,0.6)"
    )
    rich_text_styles: RichTextStyles | None = None
    mobile_overlay: MobileOverlay | None = None
    banner_styles: BannerStyles | None = None
    custom_css: CustomCss | None = None


class AgeGateProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    placeholder: str | None = None
    error_messages: ErrorMessages | None = None
    property_name: Annotated[
        Literal["$age_gated_date_of_birth"],
        Field(
            examples=["$age_gated_date_of_birth"], title="AgeGatePropertiesPropertyName"
        ),
    ] = "$age_gated_date_of_birth"
    date_format: Annotated[str | None, Field(examples=["MM/DD/YYYY"])] = "MM/DD/YYYY"
    sms_country_code: Annotated[
        AgeGatePropertiesSmsCountryCode | None,
        Field(
            description="SMS County Code Enum.",
            examples=["US"],
            title="AgeGatePropertiesSmsCountryCode",
        ),
    ] = "US"
    required: Annotated[Literal[True] | None, Field(examples=[True])] = True


class AgeGateStyles(OptInCodeStyles):
    pass


class BackInStockEmailConsentCheckboxProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str | None = None
    show_label: bool | None = False
    error_messages: ErrorMessages | None = None
    required: Literal[False] | None = False
    property_name: Annotated[
        Literal["opt_in_promotional_email"],
        Field(
            examples=["opt_in_promotional_email"],
            title="BackInStockEmailConsentCheckboxPropertiesPropertyName",
        ),
    ] = "opt_in_promotional_email"
    checkbox_text: str
    placeholder: None = None


class BackInStockEmailConsentCheckboxStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    input_styles: InputStyleOverrides | None = None
    horizontal_alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["left"],
            title="BackInStockEmailConsentCheckboxStylesHorizontalAlignment",
        ),
    ] = "left"


class ButtonProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    label: str
    additional_fields: list[AdditionalField] | None = None


class CartContent(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["cart_content"], Field(title="CartContentType")] = (
        "cart_content"
    )
    properties: CartContentProperties | None = None


class CheckboxesProperties(DropdownProperties):
    pass


class CheckboxesStyles(KlaviyoModel):
    padding: Padding | None = None
    background_color: str | None = None
    input_styles: InputStyleOverrides | None = None
    arrangement: Annotated[
        CheckboxesStylesArrangement | None,
        Field(
            description="Arrangement enumeration.",
            examples=["vertical"],
            title="CheckboxesStylesArrangement",
        ),
    ] = "vertical"
    alignment: Annotated[
        BackInStockDynamicButtonStylesAlignment | None,
        Field(
            description="Horizontal alignment enumeration.",
            examples=["left"],
            title="CheckboxesStylesAlignment",
        ),
    ] = "left"


class ContinueWithShopProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    layout: Annotated[
        ContinueWithShopPropertiesLayout | None,
        Field(
            description="Shop login button layouts.",
            examples=["standalone"],
            title="ContinueWithShopPropertiesLayout",
        ),
    ] = "standalone"
    button_type: Annotated[
        ContinueWithShopPropertiesButtonType | None,
        Field(
            description="Shop login button types supported by Continue with Shop.",
            examples=["continue"],
            title="ContinueWithShopPropertiesButtonType",
        ),
    ] = "continue"
    autofill: ContinueWithShopAutofill | None = None
    phone_consent: ContinueWithShopPhoneConsent | None = None


class CountdownTimerProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    clock_face: Annotated[
        CountdownTimerPropertiesClockFace | None,
        Field(
            description="Options for displaying a timer.",
            examples=["simple"],
            title="CountdownTimerPropertiesClockFace",
        ),
    ] = "simple"
    animation: Annotated[
        CountdownTimerPropertiesAnimation | None,
        Field(
            description="Options for timer completion animations.",
            examples=["heartbeat"],
            title="CountdownTimerPropertiesAnimation",
        ),
    ] = "heartbeat"
    label_format: Annotated[
        CountdownTimerPropertiesLabelFormat | None,
        Field(
            description="Label lengths for countdown timer units.",
            title="CountdownTimerPropertiesLabelFormat",
        ),
    ] = None
    configuration: (
        Annotated[
            FixedTimerConfiguration | VariableTimerConfiguration,
            Field(discriminator="type"),
        ]
        | Annotated[UnknownVariant, KnownKinds("type", "fixed", "variable")]
    )


class CouponProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    coupon: (
        Annotated[UniqueCouponConfig | StaticCouponConfig, Field(discriminator="type")]
        | Annotated[UnknownVariant, KnownKinds("type", "static", "unique")]
    )
    success_message: str | None = None


class CustomHTMLProperties(HTMLTextProperties):
    pass


class DateProperties(KlaviyoModel):
    display_device: list[AgeGateDisplayDevice] | None = None
    classname: str | None = None
    block_animation: Animation | None = None
    display_conditions: DisplayConditions | None = None
    property_name: str
    label: str | None = None
    show_label: bool | None = False
    placeholder: str | None = None
    required: bool | None = False
    error_messages: ErrorMessages | None = None
    date_format: Annotated[str | None, Field(examples=["MM/DD"])] = "MM/DD"


class DateStyles(OptInCodeStyles):
    pass


class DropdownStyles(OptInCodeStyles):
    pass


class EmailStyles(OptInCodeStyles):
    pass


class FormPublishJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FormPublishJobCreateQueryResource


class FormUnpublishJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FormUnpublishJobCreateQueryResource


class HTMLText(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["html_text"], Field(title="HTMLTextType")] = "html_text"
    styles: HTMLTextStyles | None = None
    properties: HTMLTextProperties | None = None


class Image(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["image"], Field(title="ImageType")] = "image"
    styles: ImageStyles | None = None
    properties: ImageProperties
    action: (
        Annotated[
            Close
            | NextStep
            | OpenForm
            | PromotionalSMSSubscription
            | Redirect
            | ResendOptInCode
            | SubmitOptInCode
            | SubscribeViaSMS
            | SubscribeViaWhatsApp
            | GoToInbox
            | SubmitBackInStock
            | SkipToSuccess
            | IafDeeplinkToScreen
            | IafOpenUrl
            | CreateTicket
            | None,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "close",
                "create_ticket",
                "go_to_inbox",
                "iaf_deeplink_to_screen",
                "iaf_open_url",
                "next_step",
                "open_form",
                "promotional_sms_subscription",
                "redirect",
                "resend_opt_in_code",
                "skip_to_success",
                "submit_back_in_stock",
                "submit_opt_in_code",
                "subscribe_via_sms",
                "subscribe_via_whatsapp",
            ),
        ]
    ) = None


class MarketingTrackingConsentCheckbox(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["marketing_tracking_consent_checkbox"],
        Field(title="MarketingTrackingConsentCheckboxType"),
    ] = "marketing_tracking_consent_checkbox"
    styles: MarketingTrackingConsentCheckboxStyles | None = None
    properties: MarketingTrackingConsentCheckboxProperties


class OptInCode(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["opt_in_code"], Field(title="OptInCodeType")] = (
        "opt_in_code"
    )
    styles: OptInCodeStyles | None = None
    properties: OptInCodeProperties


class PhoneNumber(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["phone_number"], Field(title="PhoneNumberType")] = (
        "phone_number"
    )
    styles: PhoneNumberStyles | None = None
    properties: PhoneNumberProperties


class ProfileEventTracked(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["profile_event_tracked"], Field(title="ProfileEventTrackedType")
    ] = "profile_event_tracked"
    properties: ProfileEventTrackedProperties


class RadioButtons(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["radio_buttons"], Field(title="RadioButtonsType")] = (
        "radio_buttons"
    )
    styles: RadioButtonsStyles | None = None
    properties: RadioButtonsProperties


class Review(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["review"], Field(title="ReviewType")] = "review"
    styles: ReviewStyles | None = None
    properties: ReviewProperties


class SMSConsentCheckbox(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["promotional_sms_checkbox"], Field(title="SMSConsentCheckboxType")
    ] = "promotional_sms_checkbox"
    styles: SMSConsentCheckboxStyles | None = None
    properties: SMSConsentCheckboxProperties


class SMSDisclosure(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["sms_disclosure"], Field(title="SMSDisclosureType")] = (
        "sms_disclosure"
    )
    styles: SMSDisclosureStyles | None = None
    properties: SMSDisclosureProperties | None = None


class ScratchCard(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["scratch_card"], Field(title="ScratchCardType")] = (
        "scratch_card"
    )
    styles: ScratchCardStyles | None = None
    properties: ScratchCardProperties | None = None
    action: (
        Annotated[
            Close
            | NextStep
            | OpenForm
            | PromotionalSMSSubscription
            | Redirect
            | ResendOptInCode
            | SubmitOptInCode
            | SubscribeViaSMS
            | SubscribeViaWhatsApp
            | GoToInbox
            | SubmitBackInStock
            | SkipToSuccess
            | IafDeeplinkToScreen
            | IafOpenUrl
            | CreateTicket
            | None,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "close",
                "create_ticket",
                "go_to_inbox",
                "iaf_deeplink_to_screen",
                "iaf_open_url",
                "next_step",
                "open_form",
                "promotional_sms_subscription",
                "redirect",
                "resend_opt_in_code",
                "skip_to_success",
                "submit_back_in_stock",
                "submit_opt_in_code",
                "subscribe_via_sms",
                "subscribe_via_whatsapp",
            ),
        ]
    ) = None


class SignupCounter(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["signup_counter"], Field(title="SignupCounterType")] = (
        "signup_counter"
    )
    styles: SignupCounterStyles | None = None
    properties: SignupCounterProperties


class SpinToWin(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    properties: SpinToWinProperties
    type: Annotated[Literal["spin_to_win"], Field(title="SpinToWinType")] = (
        "spin_to_win"
    )
    styles: SpinToWinStyles | None = None


class Teaser(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    content: str
    display_order: Annotated[
        TeaserDisplayOrder | None,
        Field(
            description="Teaser display order enumeration.",
            examples=["after"],
            title="TeaserDisplayOrder",
        ),
    ] = "after"
    teaser_type: Annotated[
        TeaserTeaserType | None,
        Field(
            description="Teaser display order enumeration.",
            examples=["rectangle"],
            title="TeaserTeaserType",
        ),
    ] = "rectangle"
    location: Annotated[
        TeaserLocation | None,
        Field(
            description="Display location enumeration.",
            examples=["bottom_left"],
            title="TeaserLocation",
        ),
    ] = "bottom_left"
    size: Annotated[
        TeaserSize | None,
        Field(
            description="Teaser size enumeration.",
            examples=["small"],
            title="TeaserSize",
        ),
    ] = "small"
    custom_size: int | None = None
    styles: TeaserStyles | None = None
    close_button: Annotated[bool | None, Field(examples=[True])] = True
    device_type: Annotated[
        AgeGateDisplayDevice | None,
        Field(
            description="Enumeration for mobile and desktop.",
            examples=["both"],
            title="TeaserDeviceType",
        ),
    ] = "both"


class Text(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["text"], Field(title="TextType")] = "text"
    styles: TextStyles | None = None
    properties: TextProperties


class TextArea(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["text_area"], Field(title="TextAreaType")] = "text_area"
    styles: TextAreaStyles | None = None
    properties: TextAreaProperties


class AgeGate(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["age_gate"], Field(title="AgeGateType")] = "age_gate"
    styles: AgeGateStyles | None = None
    properties: AgeGateProperties
    display_device: list[AgeGateDisplayDevice] | None = None


class BackInStockEmailConsentCheckbox(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["bis_promotional_email_checkbox"],
        Field(title="BackInStockEmailConsentCheckboxType"),
    ] = "bis_promotional_email_checkbox"
    styles: BackInStockEmailConsentCheckboxStyles | None = None
    properties: BackInStockEmailConsentCheckboxProperties


class Button(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["button"], Field(title="ButtonType")] = "button"
    styles: ButtonStyles | None = None
    properties: ButtonProperties
    action: (
        Annotated[
            Close
            | NextStep
            | OpenForm
            | PromotionalSMSSubscription
            | Redirect
            | ResendOptInCode
            | SubmitOptInCode
            | SubscribeViaSMS
            | SubscribeViaWhatsApp
            | GoToInbox
            | SubmitBackInStock
            | SkipToSuccess
            | IafDeeplinkToScreen
            | IafOpenUrl
            | CreateTicket
            | None,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "close",
                "create_ticket",
                "go_to_inbox",
                "iaf_deeplink_to_screen",
                "iaf_open_url",
                "next_step",
                "open_form",
                "promotional_sms_subscription",
                "redirect",
                "resend_opt_in_code",
                "skip_to_success",
                "submit_back_in_stock",
                "submit_opt_in_code",
                "subscribe_via_sms",
                "subscribe_via_whatsapp",
            ),
        ]
    ) = None


class Checkboxes(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["checkboxes"], Field(title="CheckboxesType")] = "checkboxes"
    styles: CheckboxesStyles | None = None
    properties: CheckboxesProperties


class ContinueWithShop(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[
        Literal["continue_with_shop"], Field(title="ContinueWithShopType")
    ] = "continue_with_shop"
    styles: ContinueWithShopStyles | None = None
    properties: ContinueWithShopProperties | None = None


class CountdownTimer(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["countdown_timer"], Field(title="CountdownTimerType")] = (
        "countdown_timer"
    )
    styles: CountdownTimerStyles | None = None
    properties: CountdownTimerProperties


class Coupon(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["coupon"], Field(title="CouponType")] = "coupon"
    styles: CouponStyles | None = None
    properties: CouponProperties


class CustomHTML(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["custom_html"], Field(title="CustomHTMLType")] = (
        "custom_html"
    )
    styles: CustomHTMLStyles | None = None
    properties: CustomHTMLProperties | None = None


class Date(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["date"], Field(title="DateType")] = "date"
    styles: DateStyles | None = None
    properties: DateProperties


class Dropdown(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["dropdown"], Field(title="DropdownType")] = "dropdown"
    styles: DropdownStyles | None = None
    properties: DropdownProperties


class Email(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    type: Annotated[Literal["email"], Field(title="EmailType")] = "email"
    styles: EmailStyles | None = None
    properties: EmailProperties


class RowV0(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    blocks: list[
        Annotated[
            Button
            | AgeGate
            | Coupon
            | Date
            | Email
            | HTMLText
            | OptInCode
            | PhoneNumber
            | SMSConsentCheckbox
            | Text
            | TextArea
            | Checkboxes
            | RadioButtons
            | Dropdown
            | Image
            | CountdownTimer
            | SignupCounter
            | SpinToWin
            | SMSDisclosure
            | BackInStockEmailConsentCheckbox
            | Review
            | CustomHTML
            | ContinueWithShop
            | MarketingTrackingConsentCheckbox
            | ScratchCard,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "age_gate",
                "bis_promotional_email_checkbox",
                "button",
                "checkboxes",
                "continue_with_shop",
                "countdown_timer",
                "coupon",
                "custom_html",
                "date",
                "dropdown",
                "email",
                "html_text",
                "image",
                "marketing_tracking_consent_checkbox",
                "opt_in_code",
                "phone_number",
                "promotional_sms_checkbox",
                "radio_buttons",
                "review",
                "scratch_card",
                "signup_counter",
                "sms_disclosure",
                "spin_to_win",
                "text",
                "text_area",
            ),
        ]
    ]


class ColumnV0(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    rows: list[RowV0] | None = None
    styles: ColumnStyles | None = None


class Step(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation, so that spin to win slices can reference this step through their step_id. Existing steps should use the id field. Not allowed on update.",
            examples=["step-1"],
        ),
    ] = None
    columns: list[ColumnV0]
    name: str | None = None
    steps: list[Step] | None = None


class Version(KlaviyoModel):
    id: Annotated[int | None, Field(description="Not allowed on create.")] = None
    steps: list[Step]
    triggers: (
        list[
            Annotated[
                AfterCloseTimeout
                | CartContent
                | CartItemCount
                | CartProduct
                | CartValue
                | Channel
                | CustomJavascript
                | Delay
                | Device
                | ExitIntent
                | FormEngagement
                | IdentifiedProfiles
                | ListsAndSegments
                | Location
                | PageVisits
                | PreviouslySubmitted
                | ProfileEventTracked
                | Scroll
                | UnidentifiedProfiles
                | URLPatterns
                | BackInStock,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type",
                    "after_close_or_submit_timeout",
                    "back_in_stock",
                    "cart_content",
                    "cart_item_count",
                    "cart_product",
                    "cart_value",
                    "channel",
                    "custom_javascript",
                    "delay",
                    "device",
                    "exit_intent",
                    "form_engagement",
                    "identified_profiles",
                    "lists_and_segments",
                    "location",
                    "page_visits",
                    "previously_submitted",
                    "profile_event_tracked",
                    "scroll_percentage",
                    "unidentified_profiles",
                    "url_patterns",
                ),
            ]
        ]
        | None
    ) = None
    teasers: list[Teaser] | None = None
    dynamic_button: DynamicButton | None = None
    name: str | None = None
    styles: VersionStyles | None = None
    properties: VersionProperties | None = None
    type: Annotated[
        VersionType | None,
        Field(
            description="Form type enumeration.",
            examples=["popup"],
            title="VersionType",
        ),
    ] = "popup"
    location: Annotated[
        TeaserLocation | None,
        Field(description="Display location enumeration.", title="VersionLocation"),
    ] = None
    status: Annotated[
        VersionStatus | None,
        Field(
            description="Form status enumeration.",
            examples=["draft"],
            title="VersionStatus",
        ),
    ] = "draft"
    ab_test: bool | None = False
    specialties: list[Literal["BACK_IN_STOCK"]] | None = None
    channel: Annotated[
        VersionChannel | None,
        Field(
            description="Form channel type enumeration.",
            examples=["WEB"],
            title="VersionChannel",
        ),
    ] = "WEB"
    message_priority: Annotated[int | None, Field(examples=[50])] = 50


class FormDefinition(KlaviyoModel):
    versions: list[Version]


class FormPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        FormDefinition | None,
        Field(
            description="The complete encoded form definition, which replaces the stored definition. This field cannot be null."
        ),
    ] = None
    name: Annotated[
        str | None,
        Field(
            description="The name of the form. This field cannot be null.",
            examples=["Cyber Monday Deals"],
        ),
    ] = None


class FormPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    id: Annotated[
        str | None, Field(description="The ID of the form.", examples=["Y6nRLr"])
    ] = None
    attributes: Annotated[
        FormPartialUpdateQueryAttributes,
        Field(title="FormPartialUpdateQueryAttributes"),
    ]


class PatchEncodedFormResponseAttributes(KlaviyoModel):
    status: Annotated[
        EncodedFormResponseStatus,
        Field(
            description="The status of the form.",
            examples=["draft"],
            title="PatchEncodedFormResponseStatus",
        ),
    ]
    ab_test: Annotated[
        bool, Field(description="Whether the form has an A/B test configured.")
    ]
    name: Annotated[
        str, Field(description="The name of the form.", examples=["Cyber Monday Deals"])
    ]
    definition: Annotated[
        FormDefinition, Field(description="The encoded form definition.")
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The ISO8601 timestamp when the form was created.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="The ISO8601 timestamp when the form was last updated.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]


class PatchEncodedFormResponseData(KlaviyoModel):
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    id: Annotated[str, Field(description="The ID of the form", examples=["Y6nRLr"])]
    attributes: Annotated[
        PatchEncodedFormResponseAttributes,
        Field(title="PatchEncodedFormResponseAttributes"),
    ]
    links: Links


class PatchEncodedFormResponse(KlaviyoModel):
    data: Annotated[
        PatchEncodedFormResponseData, Field(title="PatchEncodedFormResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostEncodedFormResponseAttributes(KlaviyoModel):
    status: Annotated[
        EncodedFormResponseStatus,
        Field(
            description="The status of the form.",
            examples=["draft"],
            title="PostEncodedFormResponseStatus",
        ),
    ]
    ab_test: Annotated[
        bool, Field(description="Whether the form has an A/B test configured.")
    ]
    name: Annotated[
        str, Field(description="The name of the form.", examples=["Cyber Monday Deals"])
    ]
    definition: Annotated[
        FormDefinition, Field(description="The encoded form definition.")
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The ISO8601 timestamp when the form was created.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="The ISO8601 timestamp when the form was last updated.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]


class PostEncodedFormResponseData(KlaviyoModel):
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    id: Annotated[str, Field(description="The ID of the form", examples=["Y6nRLr"])]
    attributes: Annotated[
        PostEncodedFormResponseAttributes,
        Field(title="PostEncodedFormResponseAttributes"),
    ]
    links: Links


class PostEncodedFormResponse(KlaviyoModel):
    data: Annotated[
        PostEncodedFormResponseData, Field(title="PostEncodedFormResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class EncodedFormResponseAttributes(KlaviyoModel):
    status: Annotated[
        EncodedFormResponseStatus,
        Field(
            description="The status of the form.",
            examples=["draft"],
            title="EncodedFormResponseStatus",
        ),
    ]
    ab_test: Annotated[
        bool, Field(description="Whether the form has an A/B test configured.")
    ]
    name: Annotated[
        str, Field(description="The name of the form.", examples=["Cyber Monday Deals"])
    ]
    definition: Annotated[
        FormDefinition, Field(description="The encoded form definition.")
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The ISO8601 timestamp when the form was created.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="The ISO8601 timestamp when the form was last updated.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ]


class EncodedFormResponseResource(KlaviyoModel):
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    id: Annotated[str, Field(description="The ID of the form", examples=["Y6nRLr"])]
    attributes: Annotated[
        EncodedFormResponseAttributes, Field(title="EncodedFormResponseAttributes")
    ]
    links: Links


class FormCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        FormDefinition, Field(description="The encoded form definition.")
    ]
    status: Annotated[
        Literal["draft"],
        Field(
            description="The status of the form.",
            examples=["draft"],
            title="FormCreateQueryStatus",
        ),
    ]
    ab_test: Annotated[
        bool, Field(description="Whether the form has an A/B test configured.")
    ]
    name: Annotated[
        str, Field(description="The name of the form.", examples=["Cyber Monday Deals"])
    ]


class FormCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["form"], Field(title="FormEnum")] = "form"
    attributes: Annotated[
        FormCreateQueryAttributes, Field(title="FormCreateQueryAttributes")
    ]


class FormPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FormPartialUpdateQueryResource


class GetEncodedFormResponse(KlaviyoModel):
    data: EncodedFormResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class FormCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FormCreateQueryResource


Step.model_rebuild()
