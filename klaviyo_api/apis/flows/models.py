from __future__ import annotations
from datetime import date as date_aliased
from datetime import time
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class AbTestActionDataStatus(OpenStrEnum):
    """
    Flow action status.
    """

    disabled = "disabled"
    draft = "draft"
    live = "live"
    manual = "manual"


class AbTestActionDataExperimentStatus(OpenStrEnum):
    """
    Not allowed on create.
    """

    completed = "completed"
    draft = "draft"
    live = "live"


class AbTestActionDataCurrentExperimentWinnerMetric(OpenStrEnum):
    """
    The metric to use to determine the winner of the A/B test action.

    Note that this is different from the metrics used as a flow trigger.
    """

    submission = "submission"
    unique_clicks = "unique-clicks"
    unique_opens = "unique-opens"
    unique_placed_orders = "unique-placed-orders"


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


class AlltimeDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="AlltimeDateFilterType")]
    operator: Annotated[
        Literal["alltime"],
        Field(
            description="Operators for alltime date filters.",
            title="AlltimeDateFilterOperator",
        ),
    ]


class AnniversaryDateFilterOperator(OpenStrEnum):
    """
    Operators for anniversary date filters.
    """

    anniversary = "anniversary"
    anniversary_month = "anniversary-month"


class AnniversaryDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="AnniversaryDateFilterType")]
    operator: Annotated[
        AnniversaryDateFilterOperator,
        Field(
            description="Operators for anniversary date filters.",
            title="AnniversaryDateFilterOperator",
        ),
    ]


class AutomaticWinnerSelectionSettings(KlaviyoModel):
    enabled: bool
    automatic_end_date: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    automatic_end_statistical_certainty: bool


class BackInStockMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="BackInStockMethodFilterField")]
    method: Annotated[
        Literal["back_in_stock"], Field(title="BackInStockMethodFilterMethod")
    ]


class BooleanBranchLinks(KlaviyoModel):
    next_if_true: str | None = None
    next_if_false: str | None = None


class BooleanFilter(KlaviyoModel):
    type: Annotated[Literal["boolean"], Field(title="BooleanFilterType")]
    operator: Annotated[
        Literal["equals"],
        Field(
            description="Operators for boolean filters.", title="BooleanFilterOperator"
        ),
    ]
    value: bool


class BulkRemoveMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="BulkRemoveMethodFilterField")]
    method: Annotated[
        Literal["bulk_remove"], Field(title="BulkRemoveMethodFilterMethod")
    ]


class CalendarDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="CalendarDateFilterType")]
    operator: Annotated[
        Literal["calendar-month"],
        Field(
            description="Operators for calendar date filters.",
            title="CalendarDateFilterOperator",
        ),
    ]
    value: int


class CarrierDeactivationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="CarrierDeactivationMethodFilterField")
    ]
    method: Annotated[
        Literal["carrier_deactivation"],
        Field(title="CarrierDeactivationMethodFilterMethod"),
    ]


class CheckoutMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="CheckoutMethodFilterField")]
    method: Annotated[Literal["checkout"], Field(title="CheckoutMethodFilterMethod")]


class CodeActionData(KlaviyoModel):
    name: str | None = None
    code_function_id: str | None = None
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(description="Flow action status.", title="CodeActionDataStatus"),
    ] = None


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class ConditionalBranchActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["conditional-split"], Field(title="ConditionalBranchActionLinkOnlyType")
    ]
    links: BooleanBranchLinks


class ConstantContactIntegrationFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="ConstantContactIntegrationFilterType")
    ]
    operator: Annotated[
        Literal["in"], Field(title="ConstantContactIntegrationFilterOperator")
    ]
    value: list[Literal["constant_contact"]]


class ConstantContactIntegrationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ConstantContactIntegrationMethodFilterField")
    ]
    method: Annotated[
        Literal["integration"],
        Field(title="ConstantContactIntegrationMethodFilterMethod"),
    ]
    filter: ConstantContactIntegrationFilter


class ContentExperimentActionDataCurrentExperimentWinnerMetric(OpenStrEnum):
    """
    The metric to use to determine the winner of the content experiment
        action.
    """

    click_rate = "click-rate"
    open_rate = "open-rate"


class CountdownDelayActionDataUnit(OpenStrEnum):
    """
    Defined as FlowDateTrigger attributes in app.
    """

    days = "days"
    months = "months"
    weeks = "weeks"


class CountdownDelayActionDataTimezone(OpenStrEnum):
    africa_abidjan = "Africa/Abidjan"
    africa_accra = "Africa/Accra"
    africa_addis_ababa = "Africa/Addis_Ababa"
    africa_algiers = "Africa/Algiers"
    africa_asmara = "Africa/Asmara"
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
    africa_porto_novo = "Africa/Porto-Novo"
    africa_sao_tome = "Africa/Sao_Tome"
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
    america_bahia = "America/Bahia"
    america_bahia_banderas = "America/Bahia_Banderas"
    america_barbados = "America/Barbados"
    america_belem = "America/Belem"
    america_belize = "America/Belize"
    america_blanc_sablon = "America/Blanc-Sablon"
    america_boa_vista = "America/Boa_Vista"
    america_bogota = "America/Bogota"
    america_boise = "America/Boise"
    america_cambridge_bay = "America/Cambridge_Bay"
    america_campo_grande = "America/Campo_Grande"
    america_cancun = "America/Cancun"
    america_caracas = "America/Caracas"
    america_cayenne = "America/Cayenne"
    america_cayman = "America/Cayman"
    america_chicago = "America/Chicago"
    america_chihuahua = "America/Chihuahua"
    america_ciudad_juarez = "America/Ciudad_Juarez"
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
    america_fort_nelson = "America/Fort_Nelson"
    america_fortaleza = "America/Fortaleza"
    america_glace_bay = "America/Glace_Bay"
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
    america_inuvik = "America/Inuvik"
    america_iqaluit = "America/Iqaluit"
    america_jamaica = "America/Jamaica"
    america_juneau = "America/Juneau"
    america_kentucky_louisville = "America/Kentucky/Louisville"
    america_kentucky_monticello = "America/Kentucky/Monticello"
    america_kralendijk = "America/Kralendijk"
    america_la_paz = "America/La_Paz"
    america_lima = "America/Lima"
    america_los_angeles = "America/Los_Angeles"
    america_lower_princes = "America/Lower_Princes"
    america_maceio = "America/Maceio"
    america_managua = "America/Managua"
    america_manaus = "America/Manaus"
    america_marigot = "America/Marigot"
    america_martinique = "America/Martinique"
    america_matamoros = "America/Matamoros"
    america_mazatlan = "America/Mazatlan"
    america_menominee = "America/Menominee"
    america_merida = "America/Merida"
    america_metlakatla = "America/Metlakatla"
    america_mexico_city = "America/Mexico_City"
    america_miquelon = "America/Miquelon"
    america_moncton = "America/Moncton"
    america_monterrey = "America/Monterrey"
    america_montevideo = "America/Montevideo"
    america_montserrat = "America/Montserrat"
    america_nassau = "America/Nassau"
    america_new_york = "America/New_York"
    america_nome = "America/Nome"
    america_noronha = "America/Noronha"
    america_north_dakota_beulah = "America/North_Dakota/Beulah"
    america_north_dakota_center = "America/North_Dakota/Center"
    america_north_dakota_new_salem = "America/North_Dakota/New_Salem"
    america_nuuk = "America/Nuuk"
    america_ojinaga = "America/Ojinaga"
    america_panama = "America/Panama"
    america_paramaribo = "America/Paramaribo"
    america_phoenix = "America/Phoenix"
    america_port_au_prince = "America/Port-au-Prince"
    america_port_of_spain = "America/Port_of_Spain"
    america_porto_velho = "America/Porto_Velho"
    america_puerto_rico = "America/Puerto_Rico"
    america_punta_arenas = "America/Punta_Arenas"
    america_rankin_inlet = "America/Rankin_Inlet"
    america_recife = "America/Recife"
    america_regina = "America/Regina"
    america_resolute = "America/Resolute"
    america_rio_branco = "America/Rio_Branco"
    america_santarem = "America/Santarem"
    america_santiago = "America/Santiago"
    america_santo_domingo = "America/Santo_Domingo"
    america_sao_paulo = "America/Sao_Paulo"
    america_scoresbysund = "America/Scoresbysund"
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
    america_tijuana = "America/Tijuana"
    america_toronto = "America/Toronto"
    america_tortola = "America/Tortola"
    america_vancouver = "America/Vancouver"
    america_whitehorse = "America/Whitehorse"
    america_winnipeg = "America/Winnipeg"
    america_yakutat = "America/Yakutat"
    antarctica_casey = "Antarctica/Casey"
    antarctica_davis = "Antarctica/Davis"
    antarctica_dumontdurville = "Antarctica/DumontDUrville"
    antarctica_macquarie = "Antarctica/Macquarie"
    antarctica_mawson = "Antarctica/Mawson"
    antarctica_mcmurdo = "Antarctica/McMurdo"
    antarctica_palmer = "Antarctica/Palmer"
    antarctica_rothera = "Antarctica/Rothera"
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
    asia_atyrau = "Asia/Atyrau"
    asia_baghdad = "Asia/Baghdad"
    asia_bahrain = "Asia/Bahrain"
    asia_baku = "Asia/Baku"
    asia_bangkok = "Asia/Bangkok"
    asia_barnaul = "Asia/Barnaul"
    asia_beirut = "Asia/Beirut"
    asia_bishkek = "Asia/Bishkek"
    asia_brunei = "Asia/Brunei"
    asia_chita = "Asia/Chita"
    asia_colombo = "Asia/Colombo"
    asia_damascus = "Asia/Damascus"
    asia_dhaka = "Asia/Dhaka"
    asia_dili = "Asia/Dili"
    asia_dubai = "Asia/Dubai"
    asia_dushanbe = "Asia/Dushanbe"
    asia_famagusta = "Asia/Famagusta"
    asia_gaza = "Asia/Gaza"
    asia_hebron = "Asia/Hebron"
    asia_ho_chi_minh = "Asia/Ho_Chi_Minh"
    asia_hong_kong = "Asia/Hong_Kong"
    asia_hovd = "Asia/Hovd"
    asia_irkutsk = "Asia/Irkutsk"
    asia_jakarta = "Asia/Jakarta"
    asia_jayapura = "Asia/Jayapura"
    asia_jerusalem = "Asia/Jerusalem"
    asia_kabul = "Asia/Kabul"
    asia_kamchatka = "Asia/Kamchatka"
    asia_karachi = "Asia/Karachi"
    asia_kathmandu = "Asia/Kathmandu"
    asia_khandyga = "Asia/Khandyga"
    asia_kolkata = "Asia/Kolkata"
    asia_krasnoyarsk = "Asia/Krasnoyarsk"
    asia_kuala_lumpur = "Asia/Kuala_Lumpur"
    asia_kuching = "Asia/Kuching"
    asia_kuwait = "Asia/Kuwait"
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
    asia_riyadh = "Asia/Riyadh"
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
    asia_thimphu = "Asia/Thimphu"
    asia_tokyo = "Asia/Tokyo"
    asia_tomsk = "Asia/Tomsk"
    asia_ulaanbaatar = "Asia/Ulaanbaatar"
    asia_urumqi = "Asia/Urumqi"
    asia_ust_nera = "Asia/Ust-Nera"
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
    atlantic_faroe = "Atlantic/Faroe"
    atlantic_madeira = "Atlantic/Madeira"
    atlantic_reykjavik = "Atlantic/Reykjavik"
    atlantic_south_georgia = "Atlantic/South_Georgia"
    atlantic_st_helena = "Atlantic/St_Helena"
    atlantic_stanley = "Atlantic/Stanley"
    australia_adelaide = "Australia/Adelaide"
    australia_brisbane = "Australia/Brisbane"
    australia_broken_hill = "Australia/Broken_Hill"
    australia_darwin = "Australia/Darwin"
    australia_eucla = "Australia/Eucla"
    australia_hobart = "Australia/Hobart"
    australia_lindeman = "Australia/Lindeman"
    australia_lord_howe = "Australia/Lord_Howe"
    australia_melbourne = "Australia/Melbourne"
    australia_perth = "Australia/Perth"
    australia_sydney = "Australia/Sydney"
    canada_atlantic = "Canada/Atlantic"
    canada_central = "Canada/Central"
    canada_eastern = "Canada/Eastern"
    canada_mountain = "Canada/Mountain"
    canada_newfoundland = "Canada/Newfoundland"
    canada_pacific = "Canada/Pacific"
    europe_amsterdam = "Europe/Amsterdam"
    europe_andorra = "Europe/Andorra"
    europe_astrakhan = "Europe/Astrakhan"
    europe_athens = "Europe/Athens"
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
    europe_ulyanovsk = "Europe/Ulyanovsk"
    europe_vaduz = "Europe/Vaduz"
    europe_vatican = "Europe/Vatican"
    europe_vienna = "Europe/Vienna"
    europe_vilnius = "Europe/Vilnius"
    europe_volgograd = "Europe/Volgograd"
    europe_warsaw = "Europe/Warsaw"
    europe_zagreb = "Europe/Zagreb"
    europe_zurich = "Europe/Zurich"
    gmt = "GMT"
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
    pacific_apia = "Pacific/Apia"
    pacific_auckland = "Pacific/Auckland"
    pacific_bougainville = "Pacific/Bougainville"
    pacific_chatham = "Pacific/Chatham"
    pacific_chuuk = "Pacific/Chuuk"
    pacific_easter = "Pacific/Easter"
    pacific_efate = "Pacific/Efate"
    pacific_fakaofo = "Pacific/Fakaofo"
    pacific_fiji = "Pacific/Fiji"
    pacific_funafuti = "Pacific/Funafuti"
    pacific_galapagos = "Pacific/Galapagos"
    pacific_gambier = "Pacific/Gambier"
    pacific_guadalcanal = "Pacific/Guadalcanal"
    pacific_guam = "Pacific/Guam"
    pacific_honolulu = "Pacific/Honolulu"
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
    pacific_port_moresby = "Pacific/Port_Moresby"
    pacific_rarotonga = "Pacific/Rarotonga"
    pacific_saipan = "Pacific/Saipan"
    pacific_tahiti = "Pacific/Tahiti"
    pacific_tarawa = "Pacific/Tarawa"
    pacific_tongatapu = "Pacific/Tongatapu"
    pacific_wake = "Pacific/Wake"
    pacific_wallis = "Pacific/Wallis"
    us_alaska = "US/Alaska"
    us_arizona = "US/Arizona"
    us_central = "US/Central"
    us_eastern = "US/Eastern"
    us_hawaii = "US/Hawaii"
    us_mountain = "US/Mountain"
    us_pacific = "US/Pacific"
    utc = "UTC"
    profile = "profile"


class CountdownDelayActionDataDelayUntilWeekdays(OpenStrEnum):
    """
    Days of the week.
    """

    friday = "friday"
    monday = "monday"
    saturday = "saturday"
    sunday = "sunday"
    thursday = "thursday"
    tuesday = "tuesday"
    wednesday = "wednesday"


class CountdownDelayActionData(KlaviyoModel):
    unit: Annotated[
        CountdownDelayActionDataUnit | None,
        Field(
            description="Defined as FlowDateTrigger attributes in app.",
            examples=["days"],
            title="CountdownDelayActionDataUnit",
        ),
    ] = "days"
    value: int | None = 0
    timezone: Annotated[
        CountdownDelayActionDataTimezone | None,
        Field(examples=["profile"], title="CountdownDelayActionDataTimezone"),
    ] = "profile"
    delay_until_time: time | None = None
    delay_until_weekdays: list[CountdownDelayActionDataDelayUntilWeekdays] | None = None


class CustomDateTriggerTimedeltaUnitBeforeDate(OpenStrEnum):
    """
    See FlowDateTrigger.UNIT_CHOICES in app and CountdownUnit in fender.
    """

    days = "days"
    months = "months"
    weeks = "weeks"


class CustomDateTriggerRecurrenceFrequency(OpenStrEnum):
    """
    aka RepeatTypes in app and RepeatType in fender.
    """

    annually = "annually"
    monthly = "monthly"
    never = "never"
    weekly = "weekly"


class DataWarehouseImportMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="DataWarehouseImportMethodFilterField")
    ]
    method: Annotated[
        Literal["data_warehouse_import"],
        Field(title="DataWarehouseImportMethodFilterMethod"),
    ]


class DoubleOptinFilter(KlaviyoModel):
    field: Annotated[Literal["is_double_opt_in"], Field(title="DoubleOptinFilterField")]
    filter: BooleanFilter


class DynamicSMSImage(KlaviyoModel):
    dynamic: Annotated[Literal[True] | None, Field(examples=[True])] = True
    dynamic_image_template: Annotated[
        str,
        Field(description="Dynamic image template URL (e.g., {{product.image_url}})."),
    ]


class EqualsStringFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="EqualsStringFilterType")]
    operator: Annotated[Literal["equals"], Field(title="EqualsStringFilterOperator")]
    value: Annotated[str | None, Field(...)]


class ExistenceOperatorExistenceFilterOperator(OpenStrEnum):
    """
    Operators for existence filters.
    """

    is_set = "is-set"
    not_set = "not-set"


class ExistenceOperatorExistenceFilter(KlaviyoModel):
    type: Annotated[
        Literal["existence"], Field(title="ExistenceOperatorExistenceFilterType")
    ]
    operator: Annotated[
        ExistenceOperatorExistenceFilterOperator,
        Field(
            description="Operators for existence filters.",
            title="ExistenceOperatorExistenceFilterOperator",
        ),
    ]


class FailedAgeGateMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="FailedAgeGateMethodFilterField")]
    method: Annotated[
        Literal["failed_age_gate"], Field(title="FailedAgeGateMethodFilterMethod")
    ]


class FlowActionEnum(RootModel[Literal["flow-action"]]):
    root: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")]


class FlowActionResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    id: str


class FlowActionUpdateQueryRelationshipsWinningVariation(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        FlowActionResourceIdentifier, Field(title="FlowActionResourceIdentifier")
    ]


class FlowActionUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    winning_variation: Annotated[
        FlowActionUpdateQueryRelationshipsWinningVariation | None,
        Field(
            alias="winning-variation",
            title="FlowActionUpdateQueryRelationshipsWinningVariation",
        ),
    ] = None


class FlowEnum(RootModel[Literal["flow"]]):
    root: Annotated[Literal["flow"], Field(title="FlowEnum")]


class FlowInternalAlert(KlaviyoModel):
    from_email: Annotated[str | None, Field(...)]
    from_label: Annotated[str | None, Field(...)]
    to_emails: list[str]
    subject_line: Annotated[str | None, Field(...)]
    template_id: str | None = None
    name: str | None = None
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None


class FlowMessageEnum(RootModel[Literal["flow-message"]]):
    root: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")]


class FlowPushNotificationOnOpen(OpenStrEnum):
    """
    See PushLinkAction in app.

    This is not a flow action, but the literal action that should be
        taken when the push notification is tapped.
    """

    home = "home"
    link = "link"
    open_url = "open_url"


class FlowPushNotificationPushType(OpenStrEnum):
    """
    The type of push notification to send.
    """

    silent = "silent"
    standard = "standard"


class FlowResponseTriggerType(OpenStrEnum):
    """
    Corresponds to the object which triggered the flow.
    """

    added_to_list = "Added to List"
    date_based = "Date Based"
    low_inventory = "Low Inventory"
    metric = "Metric"
    price_drop = "Price Drop"
    unconfigured = "Unconfigured"


class FlowResponseAttributes(KlaviyoModel):
    name: str | None = None
    status: str | None = None
    archived: bool | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    trigger_type: Annotated[
        FlowResponseTriggerType | None,
        Field(
            description="Corresponds to the object which triggered the flow.",
            title="FlowResponseTriggerType",
        ),
    ] = None


class FlowUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    status: Annotated[
        str,
        Field(
            description="Status you want to update the flow to. ['draft', 'manual', or 'live']"
        ),
    ]


class FlowUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: Annotated[
        str | None, Field(description="ID of the Flow to update. Ex: XVTP5Q")
    ] = None
    attributes: Annotated[
        FlowUpdateQueryAttributes, Field(title="FlowUpdateQueryAttributes")
    ]


class FlowV2ResponseAttributes(KlaviyoModel):
    name: str | None = None
    status: str | None = None
    archived: bool | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    trigger_type: Annotated[
        FlowResponseTriggerType | None,
        Field(
            description="Corresponds to the object which triggered the flow.",
            title="FlowV2ResponseTriggerType",
        ),
    ] = None


class FlowWebhook(KlaviyoModel):
    url: Annotated[str | None, Field(...)]
    headers: Annotated[dict[str, Any] | None, Field(title="FlowWebhookHeaders")] = None
    body: str | None = None
    name: str | None = None
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None


class FlowsProfileMetricConditionMeasurement(OpenStrEnum):
    """
    Measurements for profile metrics.
    """

    count = "count"
    sum = "sum"


class FlowMessageResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")]
    id: str


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str


class GreaterThanPositiveNumericFilter(KlaviyoModel):
    type: Annotated[
        Literal["numeric"], Field(title="GreaterThanPositiveNumericFilterType")
    ]
    operator: Annotated[
        Literal["greater-than"], Field(title="GreaterThanPositiveNumericFilterOperator")
    ]
    value: int | float


class HasEmailMarketing(KlaviyoModel):
    subscription: Annotated[
        Literal["any"], Field(title="HasEmailMarketingSubscription")
    ]
    filters: Any | None = None


class HasEmailMarketingNeverSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["never_subscribed"],
        Field(title="HasEmailMarketingNeverSubscribedSubscription"),
    ]
    filters: Any | None = None


class ImageAssetFormat(OpenStrEnum):
    """
    The image file format.
    """

    gif = "gif"
    jpeg = "jpeg"
    jpg = "jpg"
    png = "png"
    webp = "webp"


class ImageAssetOrigin(OpenStrEnum):
    """
    The origin/source of the image (e.g., UI, API, AI, etc.).
    """

    adoption_sms_form_from_email_form = "ADOPTION_SMS_FORM_FROM_EMAIL_FORM"
    adoption_sms_multi_step_form_from_email_form = (
        "ADOPTION_SMS_MULTI_STEP_FORM_FROM_EMAIL_FORM"
    )
    ai = "AI"
    api = "API"
    application = "APPLICATION"
    cloned = "CLONED"
    composer = "COMPOSER"
    composer_ai_edited = "COMPOSER_AI_EDITED"
    composer_ai_generated = "COMPOSER_AI_GENERATED"
    composer_used_in_klaviyo_object = "COMPOSER_USED_IN_KLAVIYO_OBJECT"
    composer_user_uploaded = "COMPOSER_USER_UPLOADED"
    composer_web_scraped = "COMPOSER_WEB_SCRAPED"
    helpdesk_attachment = "HELPDESK_ATTACHMENT"
    integration = "INTEGRATION"
    klaviyo = "KLAVIYO"
    kvyo_grow = "KVYO_GROW"
    library = "LIBRARY"
    marketing_agent = "MARKETING_AGENT"
    sandbox = "SANDBOX"
    social_instagram = "SOCIAL_INSTAGRAM"
    social_instagram_overlaid = "SOCIAL_INSTAGRAM_OVERLAID"
    ui = "UI"
    web_scrape = "WEB_SCRAPE"


class ImageAssetImageType(OpenStrEnum):
    """
    The type of image (static or dynamic).
    """

    dynamic = "dynamic"
    static = "static"


class ImageAsset(KlaviyoModel):
    id: Annotated[
        int,
        Field(
            description="The unique identifier for this image asset. Not allowed on update."
        ),
    ]
    file_path: Annotated[
        str,
        Field(
            description="The file path of the image in Klaviyo's storage.",
            examples=["images/aa1ee5c1-039e-4d20-9e98-345755214556.jpeg"],
        ),
    ]
    name: Annotated[
        str,
        Field(
            description="The human-readable name of the image.",
            examples=["product-image"],
        ),
    ]
    format: Annotated[
        ImageAssetFormat,
        Field(description="The image file format.", title="ImageAssetFormat"),
    ]
    file_size: Annotated[int, Field(description="The size of the image file in bytes.")]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="Timestamp when the image was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    origin: Annotated[
        ImageAssetOrigin | None,
        Field(
            description="The origin/source of the image (e.g., UI, API, AI, etc.).",
            title="ImageAssetOrigin",
        ),
    ] = None
    url: Annotated[
        str,
        Field(
            description="The full URL to access the image.",
            examples=[
                "https://d3k81ch9hvuctc.cloudfront.net/company/RyGRiN/images/aa1ee5c1-039e-4d20-9e98-345755214556.jpeg"
            ],
        ),
    ]
    image_type: Annotated[
        ImageAssetImageType,
        Field(
            description="The type of image (static or dynamic).",
            title="ImageAssetImageType",
        ),
    ]
    l10n_key: Annotated[
        str | None,
        Field(
            description="Localization key for this image asset, if applicable.",
            examples=["sms::01KAPBZTQBAJFD5RG9NYXBWHMR::mms_static_image_asset_id"],
        ),
    ] = None


class ImplicitlyOrExplicitlyReachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_or_explicitly_reachable"],
        Field(title="ImplicitlyOrExplicitlyReachableReachableStatus"),
    ]


class ImplicitlyOrExplicitlyUnreachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_or_explicitly_unreachable"],
        Field(title="ImplicitlyOrExplicitlyUnreachableReachableStatus"),
    ]


class ImplicitlyReachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_reachable"],
        Field(title="ImplicitlyReachableReachableStatus"),
    ]


class ImplicitlyUnreachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["implicitly_unreachable"],
        Field(title="ImplicitlyUnreachableReachableStatus"),
    ]


class InStringArrayFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="InStringArrayFilterType")]
    operator: Annotated[Literal["in"], Field(title="InStringArrayFilterOperator")]
    value: list[str]


class InTheLastBaseRelativeDateFilterUnit(OpenStrEnum):
    """
    Units for relative date filters.
    """

    day = "day"
    hour = "hour"
    week = "week"


class InTheLastBaseRelativeDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="InTheLastBaseRelativeDateFilterType")]
    operator: Annotated[
        Literal["in-the-last"], Field(title="InTheLastBaseRelativeDateFilterOperator")
    ]
    unit: Annotated[
        InTheLastBaseRelativeDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="InTheLastBaseRelativeDateFilterUnit",
        ),
    ]
    quantity: int


class InboundMessageMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="InboundMessageMethodFilterField")]
    method: Annotated[
        Literal["inbound_message"], Field(title="InboundMessageMethodFilterMethod")
    ]


class Increment(KlaviyoModel):
    badge_config: Annotated[
        Literal["increment_one"], Field(title="IncrementBadgeConfig")
    ]


class IntegerFilterOperator(OpenStrEnum):
    """
    Operators for numeric filters.
    """

    equals = "equals"
    greater_than = "greater-than"
    greater_than_or_equal = "greater-than-or-equal"
    less_than = "less-than"
    less_than_or_equal = "less-than-or-equal"
    not_equals = "not-equals"


class IntegerFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="IntegerFilterType")]
    operator: Annotated[
        IntegerFilterOperator,
        Field(
            description="Operators for numeric filters.", title="IntegerFilterOperator"
        ),
    ]
    value: int


class InternalScheduledReportBuilderReportData(KlaviyoModel):
    service_method_type: Annotated[
        Literal["schedule-report-builder-report"],
        Field(title="InternalScheduledReportBuilderReportDataServiceMethodType"),
    ]
    report_id: str


class InternalScheduledReportData(KlaviyoModel):
    service_method_type: Annotated[
        Literal["schedule-report"],
        Field(title="InternalScheduledReportDataServiceMethodType"),
    ]
    report_id: str


class InternalTrackEventData(KlaviyoModel):
    service_method_type: Annotated[
        Literal["track-event"], Field(title="InternalTrackEventDataServiceMethodType")
    ]
    event_key: str | None = None
    event_payload: Annotated[
        dict[str, Any] | None, Field(title="InternalTrackEventDataEventPayload")
    ] = None
    tracking_company_id: str | None = None


class InternalUnknownServiceData(KlaviyoModel):
    service_method_type: Annotated[
        Literal["unknown"], Field(title="InternalUnknownServiceDataServiceMethodType")
    ]


class IsSetExistenceFilter(KlaviyoModel):
    type: Annotated[Literal["existence"], Field(title="IsSetExistenceFilterType")]
    operator: Annotated[Literal["is-set"], Field(title="IsSetExistenceFilterOperator")]


class LessThanPositiveNumericFilter(KlaviyoModel):
    type: Annotated[
        Literal["numeric"], Field(title="LessThanPositiveNumericFilterType")
    ]
    operator: Annotated[
        Literal["less-than"], Field(title="LessThanPositiveNumericFilterOperator")
    ]
    value: int | float


class Link(KlaviyoModel):
    next: str | None = None


class ListContainsOperatorListContainsFilterOperator(OpenStrEnum):
    """
    Operators for list contains filters.
    """

    contains = "contains"
    not_contains = "not-contains"


class ListContainsOperatorListContainsFilter(KlaviyoModel):
    type: Annotated[
        Literal["list"], Field(title="ListContainsOperatorListContainsFilterType")
    ]
    operator: Annotated[
        ListContainsOperatorListContainsFilterOperator,
        Field(
            description="Operators for list contains filters.",
            title="ListContainsOperatorListContainsFilterOperator",
        ),
    ]
    value: Annotated[int | str | None, Field(...)]


class ListLengthFilterOperator(OpenStrEnum):
    """
    Operators for list length filters.
    """

    length_equals = "length-equals"
    length_greater_than = "length-greater-than"
    length_greater_than_or_equal = "length-greater-than-or-equal"
    length_less_than = "length-less-than"
    length_less_than_or_equal = "length-less-than-or-equal"


class ListLengthFilter(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListLengthFilterType")]
    operator: Annotated[
        ListLengthFilterOperator,
        Field(
            description="Operators for list length filters.",
            title="ListLengthFilterOperator",
        ),
    ]
    value: int


class ListSetFilterOperator(OpenStrEnum):
    """
    Operators for list contains set filters.
    """

    contains_all = "contains-all"
    contains_any = "contains-any"
    not_contains_all = "not-contains-all"
    not_contains_any = "not-contains-any"


class ListSetFilter(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListSetFilterType")]
    operator: Annotated[
        ListSetFilterOperator,
        Field(
            description="Operators for list contains set filters.",
            title="ListSetFilterOperator",
        ),
    ]
    value: list[str]


class ListSubstringFilterOperator(OpenStrEnum):
    """
    Operators for list substring filters.
    """

    contains_substring = "contains-substring"
    not_contains_substring = "not-contains-substring"


class ListSubstringFilter(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListSubstringFilterType")]
    operator: Annotated[
        ListSubstringFilterOperator,
        Field(
            description="Operators for list substring filters.",
            title="ListSubstringFilterOperator",
        ),
    ]
    value: Annotated[str | None, Field(...)]


class ListTrigger(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListTriggerType")] = "list"
    id: str | None = None


class OnExecution(Enum):
    """
    The enum for whether the action will add/remove from the list in the
        List Update Action.
    """

    boolean_False = False
    boolean_True = True


class ListUpdateActionData(KlaviyoModel):
    name: str
    on_execution: Annotated[
        OnExecution | None,
        Field(
            description="The enum for whether the action will add/remove from the list in the\n    List Update Action."
        ),
    ]
    list_id: Annotated[str | None, Field(...)]
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="ListUpdateActionDataStatus",
        ),
    ] = "draft"


class ListUpdateActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["list-update"], Field(title="ListUpdateActionLinkOnlyType")]
    links: Link


class LowInventoryTriggerProductLevel(OpenStrEnum):
    """
    Low inventory product level.
    """

    product = "product"
    variant = "variant"


class LowInventoryTriggerAudience(OpenStrEnum):
    """
    The profiles which the low inventory trigger applies to.

    We check profiles to see if they have these kinds of events. If they
        do have them, then they are considered for the audience.
    """

    added_to_cart = "added-to-cart"
    checkout_started = "checkout-started"
    viewed = "viewed"


class MailboxProviderMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="MailboxProviderMethodFilterField")]
    method: Annotated[
        Literal["mailbox_provider"], Field(title="MailboxProviderMethodFilterMethod")
    ]


class ManualAddManualMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ManualAddManualMethodFilterField")]
    method: Annotated[
        Literal["manual_add"], Field(title="ManualAddManualMethodFilterMethod")
    ]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(
            description="Optional filter on a specific list of user email addresses who initiated the manual action"
        ),
    ] = None


class ManualImportManualMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ManualImportManualMethodFilterField")
    ]
    method: Annotated[
        Literal["manual_import"], Field(title="ManualImportManualMethodFilterMethod")
    ]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(
            description="Optional filter on a specific list of user email addresses who initiated the manual action"
        ),
    ] = None


class ManualImportMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ManualImportMethodFilterField")]
    method: Annotated[
        Literal["manual_import"], Field(title="ManualImportMethodFilterMethod")
    ]


class ManualRemoveMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ManualRemoveMethodFilterField")]
    method: Annotated[
        Literal["manual_remove"], Field(title="ManualRemoveMethodFilterMethod")
    ]


class MediaAsset(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this media asset. Not allowed on update."
        ),
    ]
    company_id: Annotated[
        str,
        Field(description="The company ID that owns this media.", examples=["RyGRiN"]),
    ]
    url: Annotated[
        str,
        Field(
            description="The full URL to access the media.",
            examples=[
                "https://d3k81ch9hvuctc.cloudfront.net/company/RyGRiN/videos/01KG5BPQBSY8F12ZWTGYHPPRXC.mp4"
            ],
        ),
    ]
    media_type: Annotated[
        str | None,
        Field(
            description="The media type (e.g., 'video' for video assets).",
            examples=["video"],
        ),
    ] = "video"
    name: Annotated[
        str,
        Field(
            description="The human-readable name of the media.",
            examples=["demo video.1"],
        ),
    ]
    file_size: Annotated[int, Field(description="The size of the media file in bytes.")]
    thumbnail_url: Annotated[
        str | None,
        Field(description="Optional thumbnail URL for video previews in RCS cards."),
    ] = None
    l10n_key: Annotated[
        str | None,
        Field(description="Localization key for this media asset, if applicable."),
    ] = None


class MessageBlockedMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="MessageBlockedMethodFilterField")]
    method: Annotated[
        Literal["message_blocked"], Field(title="MessageBlockedMethodFilterMethod")
    ]


class MethodFilterMethod(OpenStrEnum):
    """
    Method for subscribing / unsubscribing.
    """

    api = "api"
    back_in_stock = "back_in_stock"
    bigcommerce = "bigcommerce"
    bulk_remove = "bulk_remove"
    campaign_monitor = "campaign_monitor"
    carrier_deactivation = "carrier_deactivation"
    checkout = "checkout"
    constant_contact = "constant_contact"
    exact_target = "exact_target"
    facebook = "facebook"
    failed_age_gate = "failed_age_gate"
    inbound_message = "inbound_message"
    integration = "integration"
    mad_mimi = "mad_mimi"
    magento_two = "magento_two"
    mailbox_provider = "mailbox_provider"
    manual_add = "manual_add"
    manual_import = "manual_import"
    manual_remove = "manual_remove"
    message_blocked = "message_blocked"
    netsuite = "netsuite"
    preference_page = "preference_page"
    provided_landline = "provided_landline"
    provided_no_age = "provided_no_age"
    sftp = "sftp"
    shopify = "shopify"
    social_instagram_message = "social_instagram_message"
    spam_complaint = "spam_complaint"
    square = "square"
    wix = "wix"
    woocommerce = "woocommerce"


class MethodFilter(KlaviyoModel):
    field: Annotated[Literal["subscribe_method"], Field(title="MethodFilterField")]
    method: Annotated[
        MethodFilterMethod,
        Field(
            description="Method for subscribing / unsubscribing.",
            title="MethodFilterMethod",
        ),
    ]


class MultiBranchSplitBranchLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    branch_id: str
    links: Link


class NoPushMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="NoPushMarketingSubscription")]


class NoPushMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["push"], Field(title="NoPushMarketingConsentChannel")]
    can_receive_marketing: Literal[False]
    consent_status: NoPushMarketing


class NoSMSMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="NoSMSMarketingSubscription")]


class NoSMSMarketingNeverSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["never_subscribed"],
        Field(title="NoSMSMarketingNeverSubscribedSubscription"),
    ]


class NumericOperatorNumericFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="NumericOperatorNumericFilterType")]
    operator: Annotated[
        IntegerFilterOperator,
        Field(
            description="Operators for numeric filters.",
            title="NumericOperatorNumericFilterOperator",
        ),
    ]
    value: int | float


class NumericRangeFilter(KlaviyoModel):
    type: Annotated[Literal["numeric"], Field(title="NumericRangeFilterType")]
    operator: Annotated[
        Literal["between"],
        Field(
            description="Operators for numeric range filters.",
            title="NumericRangeFilterOperator",
        ),
    ]
    start: int | float
    end: int | float


class Links(KlaviyoModel):
    self: str


class OneClickUnsubscribeMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="OneClickUnsubscribeMethodFilterField")
    ]
    method: Annotated[
        Literal["one_click_unsubscribe"],
        Field(title="OneClickUnsubscribeMethodFilterMethod"),
    ]


class PatchFlowResponseAttributes(KlaviyoModel):
    name: str | None = None
    status: str | None = None
    archived: bool | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    trigger_type: Annotated[
        FlowResponseTriggerType | None,
        Field(
            description="Corresponds to the object which triggered the flow.",
            title="PatchFlowResponseTriggerType",
        ),
    ] = None


class PreferencePageFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="PreferencePageFilterField")]
    method: Annotated[
        Literal["preference_page"], Field(title="PreferencePageFilterMethod")
    ]
    filter: Annotated[
        EqualsStringFilter | None,
        Field(description="Optional filter on a specific subscribe page url"),
    ] = None


class PreferencePageMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="PreferencePageMethodFilterField")]
    method: Annotated[
        Literal["preference_page"], Field(title="PreferencePageMethodFilterMethod")
    ]


class PriceDropTriggerPriceDropAmountUnit(OpenStrEnum):
    """
    Price Drop amount type.
    """

    currency = "currency"
    percent = "percent"


class PriceDropTriggerAudience(OpenStrEnum):
    """
    The profiles which the price drop trigger applies to.
    """

    checkout_started = "checkout-started"
    viewed = "viewed"


class ProfileHasNotReceivedEmailMessageCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-not-sent-email"],
        Field(title="ProfileHasNotReceivedEmailMessageConditionType"),
    ]
    timeframe_filter: (
        AlltimeDateFilter
        | InTheLastBaseRelativeDateFilter
        | Annotated[UnknownVariant, KnownKinds("operator", "alltime", "in-the-last")]
    )


class ProfileHasNotReceivedPushMessageCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-not-sent-push"],
        Field(title="ProfileHasNotReceivedPushMessageConditionType"),
    ]
    timeframe_filter: (
        AlltimeDateFilter
        | InTheLastBaseRelativeDateFilter
        | Annotated[UnknownVariant, KnownKinds("operator", "alltime", "in-the-last")]
    )


class ProfileHasNotReceivedSmsMessageCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-not-sent-sms"],
        Field(title="ProfileHasNotReceivedSmsMessageConditionType"),
    ]
    timeframe_filter: (
        AlltimeDateFilter
        | InTheLastBaseRelativeDateFilter
        | Annotated[UnknownVariant, KnownKinds("operator", "alltime", "in-the-last")]
    )


class ProfileModificationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ProfileModificationMethodFilterField")
    ]
    method: Annotated[
        Literal["profile_modification"],
        Field(title="ProfileModificationMethodFilterMethod"),
    ]


class ProfileNoGroupMembershipCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-group-membership"],
        Field(title="ProfileNoGroupMembershipConditionType"),
    ]
    is_member: Literal[False]
    group_ids: list[str]


class ProfileNotInFlowCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-not-in-flow"], Field(title="ProfileNotInFlowConditionType")
    ]
    timeframe_filter: (
        AlltimeDateFilter
        | InTheLastBaseRelativeDateFilter
        | Annotated[UnknownVariant, KnownKinds("operator", "alltime", "in-the-last")]
    )


class ProfileOperationDelete(KlaviyoModel):
    operator: Annotated[
        Literal["delete"],
        Field(
            description="The type of operation to perform on a profile property.",
            title="ProfileOperationDeleteOperator",
        ),
    ]
    property_key: str


class ProfileOperationUpdateOrCreateBooleanOperator(OpenStrEnum):
    """
    The type of operation to perform on a profile property.
    """

    create = "create"
    update = "update"


class ProfileOperationUpdateOrCreateBoolean(KlaviyoModel):
    operator: Annotated[
        ProfileOperationUpdateOrCreateBooleanOperator,
        Field(
            description="The type of operation to perform on a profile property.",
            title="ProfileOperationUpdateOrCreateBooleanOperator",
        ),
    ]
    property_type: Annotated[
        Literal["boolean"],
        Field(title="ProfileOperationUpdateOrCreateBooleanPropertyType"),
    ]
    property_key: str
    property_value: bool


class ProfileOperationUpdateOrCreateDate(KlaviyoModel):
    operator: Annotated[
        ProfileOperationUpdateOrCreateBooleanOperator,
        Field(
            description="The type of operation to perform on a profile property.",
            title="ProfileOperationUpdateOrCreateDateOperator",
        ),
    ]
    property_type: Annotated[
        Literal["date"], Field(title="ProfileOperationUpdateOrCreateDatePropertyType")
    ]
    property_key: str
    property_value: date_aliased | Literal["today"]


class ProfileOperationUpdateOrCreateListPropertyOperation(OpenStrEnum):
    """
    The type of operation to perform on a list property.
    """

    add = "add"
    remove = "remove"


class ProfileOperationUpdateOrCreateList(KlaviyoModel):
    operator: Annotated[
        ProfileOperationUpdateOrCreateBooleanOperator,
        Field(
            description="The type of operation to perform on a profile property.",
            title="ProfileOperationUpdateOrCreateListOperator",
        ),
    ]
    property_type: Annotated[
        Literal["list"], Field(title="ProfileOperationUpdateOrCreateListPropertyType")
    ]
    property_operation: Annotated[
        ProfileOperationUpdateOrCreateListPropertyOperation | None,
        Field(
            description="The type of operation to perform on a list property.",
            title="ProfileOperationUpdateOrCreateListPropertyOperation",
        ),
    ] = None
    property_key: str
    property_value: str


class ProfileOperationUpdateOrCreateNumeric(KlaviyoModel):
    operator: Annotated[
        ProfileOperationUpdateOrCreateBooleanOperator,
        Field(
            description="The type of operation to perform on a profile property.",
            title="ProfileOperationUpdateOrCreateNumericOperator",
        ),
    ]
    property_type: Annotated[
        Literal["numeric"],
        Field(title="ProfileOperationUpdateOrCreateNumericPropertyType"),
    ]
    property_key: str
    property_value: int | float


class ProfileOperationUpdateOrCreateString(KlaviyoModel):
    operator: Annotated[
        ProfileOperationUpdateOrCreateBooleanOperator,
        Field(
            description="The type of operation to perform on a profile property.",
            title="ProfileOperationUpdateOrCreateStringOperator",
        ),
    ]
    property_type: Annotated[
        Literal["string"],
        Field(title="ProfileOperationUpdateOrCreateStringPropertyType"),
    ]
    property_key: str
    property_value: str


class ProfilePermissionsConditionChannel(OpenStrEnum):
    """
    Possible channels for profile permissions criterion.
    """

    email_click_tracking = "email_click_tracking"
    email_open_tracking = "email_open_tracking"
    whatsapp_marketing = "whatsapp_marketing"
    whatsapp_transactional = "whatsapp_transactional"


class ProfilePostalCodeDistanceConditionUnit(OpenStrEnum):
    """
    Units for profile postal code distance conditions.
    """

    kilometers = "kilometers"
    miles = "miles"


class ProfilePostalCodeDistanceCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-postal-code-distance"],
        Field(title="ProfilePostalCodeDistanceConditionType"),
    ]
    country_code: str
    postal_code: str
    unit: Annotated[
        ProfilePostalCodeDistanceConditionUnit,
        Field(
            description="Units for profile postal code distance conditions.",
            title="ProfilePostalCodeDistanceConditionUnit",
        ),
    ]
    filter: (
        GreaterThanPositiveNumericFilter
        | LessThanPositiveNumericFilter
        | Annotated[UnknownVariant, KnownKinds("operator", "greater-than", "less-than")]
    )


class ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel(
    OpenStrEnum
):
    """
    Possible channels in a channel affinity definition.
    """

    email = "email"
    push = "push"
    sms = "sms"
    whatsapp = "whatsapp"


class ProfilePredictiveAnalyticsChannelAffinityPriorityFilter(KlaviyoModel):
    type: Annotated[
        Literal["numeric"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityPriorityFilterType"),
    ]
    operator: Annotated[
        Literal["equals"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityPriorityFilterOperator"),
    ]
    value: int


class ProfilePredictiveAnalyticsChannelAffinityRankFilterValue(OpenStrEnum):
    """
    Possible rank values in a channel affinity definition.
    """

    high = "high"
    low = "low"
    medium = "medium"


class ProfilePredictiveAnalyticsChannelAffinityRankFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityRankFilterType"),
    ]
    operator: Literal["equals"] | Literal["not-equals"]
    value: Annotated[
        ProfilePredictiveAnalyticsChannelAffinityRankFilterValue,
        Field(
            description="Possible rank values in a channel affinity definition.",
            title="ProfilePredictiveAnalyticsChannelAffinityRankFilterValue",
        ),
    ]


class ProfilePredictiveAnalyticsNumericConditionDimension(OpenStrEnum):
    """
    Dimensions for numeric profile predictive analytics conditions.
    """

    average_days_between_orders = "average_days_between_orders"
    average_order_value = "average_order_value"
    churn_probability = "churn_probability"
    historic_clv = "historic_clv"
    historic_number_of_orders = "historic_number_of_orders"
    predicted_clv = "predicted_clv"
    predicted_number_of_orders = "predicted_number_of_orders"
    total_clv = "total_clv"


class ProfilePredictiveAnalyticsNumericCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsNumericConditionType"),
    ]
    dimension: Annotated[
        ProfilePredictiveAnalyticsNumericConditionDimension,
        Field(
            description="Dimensions for numeric profile predictive analytics conditions.",
            title="ProfilePredictiveAnalyticsNumericConditionDimension",
        ),
    ]
    filter: NumericOperatorNumericFilter


class ProfilePredictiveAnalyticsStringFilterValue(OpenStrEnum):
    """
    Values for profile predictive analytics gender conditions.
    """

    likely_female = "likely_female"
    likely_male = "likely_male"
    uncertain = "uncertain"


class ProfilePredictiveAnalyticsStringFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="ProfilePredictiveAnalyticsStringFilterType")
    ]
    operator: Literal["equals"] | Literal["not-equals"]
    value: Annotated[
        ProfilePredictiveAnalyticsStringFilterValue,
        Field(
            description="Values for profile predictive analytics gender conditions.",
            title="ProfilePredictiveAnalyticsStringFilterValue",
        ),
    ]


class ProfilePropertyDateTrigger(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="ProfilePropertyDateTriggerType")]
    date_field_type: Annotated[
        Literal["profile-property"],
        Field(title="ProfilePropertyDateTriggerDateFieldType"),
    ]
    date_profile_property: str
    timedelta_unit_before_date: Annotated[
        CustomDateTriggerTimedeltaUnitBeforeDate | None,
        Field(
            description="See FlowDateTrigger.UNIT_CHOICES in app and CountdownUnit in fender.",
            examples=["weeks"],
            title="ProfilePropertyDateTriggerTimedeltaUnitBeforeDate",
        ),
    ] = "weeks"
    timedelta_value_before_date: int
    recurrence_frequency: Annotated[
        CustomDateTriggerRecurrenceFrequency | None,
        Field(
            description="aka RepeatTypes in app and RepeatType in fender.",
            examples=["monthly"],
            title="ProfilePropertyDateTriggerRecurrenceFrequency",
        ),
    ] = "monthly"
    timezone: Annotated[
        CountdownDelayActionDataTimezone | None,
        Field(examples=["profile"], title="ProfilePropertyDateTriggerTimezone"),
    ] = "profile"
    trigger_time: time
    trigger_days: list[CountdownDelayActionDataDelayUntilWeekdays] | None = None


class ProfileRandomSampleCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-sample"], Field(title="ProfileRandomSampleConditionType")
    ]
    percentage: int


class ProfileRegionConditionRegion(OpenStrEnum):
    """
    Regions for profile region conditions.
    """

    european_union = "european_union"
    united_states = "united_states"


class ProfileRegionCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-region"], Field(title="ProfileRegionConditionType")
    ]
    in_region: bool
    region: Annotated[
        ProfileRegionConditionRegion,
        Field(
            description="Regions for profile region conditions.",
            title="ProfileRegionConditionRegion",
        ),
    ]


class Property(KlaviyoModel):
    badge_config: Annotated[Literal["set_property"], Field(title="PropertyBadgeConfig")]
    set_from_property: str


class ProvidedLandlineMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ProvidedLandlineMethodFilterField")
    ]
    method: Annotated[
        Literal["provided_landline"], Field(title="ProvidedLandlineMethodFilterMethod")
    ]


class ProvidedNoAgeMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="ProvidedNoAgeMethodFilterField")]
    method: Annotated[
        Literal["provided_no_age"], Field(title="ProvidedNoAgeMethodFilterMethod")
    ]


class PushActionButtonV2ActionType(OpenStrEnum):
    """
    The action type for a push notification action button.
    """

    deep_link = "deep_link"
    dismiss = "dismiss"
    open_app = "open_app"
    open_url = "open_url"


class PushActionButtonV2(KlaviyoModel):
    label: str
    action_type: Annotated[
        PushActionButtonV2ActionType,
        Field(
            description="The action type for a push notification action button.",
            title="PushActionButtonV2ActionType",
        ),
    ]
    position: int | None = None
    url: str | None = None
    icon: str | None = None
    custom_action_id: str | None = None
    ios_deep_link: str | None = None
    android_deep_link: str | None = None


class PushCarouselCardV2(KlaviyoModel):
    image_asset_id: str
    action_type: Annotated[
        PushActionButtonV2ActionType,
        Field(
            description="The action type for a push notification action button.",
            title="PushCarouselCardV2ActionType",
        ),
    ]
    title: str | None = None
    description: str | None = None
    url: str | None = None
    ios_deep_link: str | None = None
    android_deep_link: str | None = None


class RCSSuggestionType(OpenStrEnum):
    """
    The type of action this suggestion performs.
    """

    open_url = "OPEN_URL"
    reply = "REPLY"


class RCSSuggestionOpenMode(OpenStrEnum):
    """
    How the URL opens on the device for OPEN_URL suggestions (browser vs webview size). Emitted to Infobip as openIn. Absent means browser.
    """

    browser = "BROWSER"
    webview_full = "WEBVIEW_FULL"
    webview_half = "WEBVIEW_HALF"
    webview_tall = "WEBVIEW_TALL"


class RCSSuggestion(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="Unique identifier for this suggestion/button.",
            examples=["quick-action-1767105662671"],
        ),
    ]
    text: Annotated[
        str,
        Field(
            description="The display text for the suggestion button. 25 characters is the rendered-length budget; the stored value may be longer because it is template-evaluated before it reaches the carrier.",
            examples=["Shop Now"],
        ),
    ]
    type: Annotated[
        RCSSuggestionType,
        Field(
            description="The type of action this suggestion performs.",
            title="RCSSuggestionType",
        ),
    ]
    url: Annotated[
        str | None,
        Field(
            description="The URL to open (required for OPEN_URL type).",
            examples=["https://www.example.com/shop"],
        ),
    ] = None
    open_mode: Annotated[
        RCSSuggestionOpenMode | None,
        Field(
            description="How the URL opens on the device for OPEN_URL suggestions (browser vs webview size). Emitted to Infobip as openIn. Absent means browser.",
            examples=["WEBVIEW_FULL"],
            title="RCSSuggestionOpenMode",
        ),
    ] = None


class ReentryCriteria(KlaviyoModel):
    duration: int
    unit: InTheLastBaseRelativeDateFilterUnit | Literal["alltime"]


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class RelativeAnniversaryDateFilterOperator(OpenStrEnum):
    """
    Operators for relative anniversary date filters.

    e.g. "anniversary in the last 10 days". For date property filters
        only, not for metric or list/segment membership timeframes.
    """

    anniversary_last = "anniversary-last"
    anniversary_next = "anniversary-next"


class RelativeAnniversaryDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="RelativeAnniversaryDateFilterType")]
    operator: Annotated[
        RelativeAnniversaryDateFilterOperator,
        Field(
            description='Operators for relative anniversary date filters.\n\ne.g. "anniversary in the last 10 days". For date property filters\n    only, not for metric or list/segment membership timeframes.',
            title="RelativeAnniversaryDateFilterOperator",
        ),
    ]
    unit: Annotated[
        InTheLastBaseRelativeDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="RelativeAnniversaryDateFilterUnit",
        ),
    ]
    quantity: int


class RelativeDateOperatorBaseRelativeDateFilterOperator(OpenStrEnum):
    """
    Operators for relative date filters.

    e.g. "in the last 10 days"
    """

    at_least = "at-least"
    in_the_last = "in-the-last"
    in_the_next = "in-the-next"


class RelativeDateOperatorBaseRelativeDateFilter(KlaviyoModel):
    type: Annotated[
        Literal["date"], Field(title="RelativeDateOperatorBaseRelativeDateFilterType")
    ]
    operator: Annotated[
        RelativeDateOperatorBaseRelativeDateFilterOperator,
        Field(
            description='Operators for relative date filters.\n\ne.g. "in the last 10 days"',
            title="RelativeDateOperatorBaseRelativeDateFilterOperator",
        ),
    ]
    unit: Annotated[
        InTheLastBaseRelativeDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="RelativeDateOperatorBaseRelativeDateFilterUnit",
        ),
    ]
    quantity: int


class RelativeDateRangeFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="RelativeDateRangeFilterType")]
    operator: Annotated[
        Literal["between"],
        Field(
            description='Operators for relative date range filters.\n\ne.g. "between 10 and 20 days ago"',
            title="RelativeDateRangeFilterOperator",
        ),
    ]
    start: int
    end: int
    unit: Annotated[
        InTheLastBaseRelativeDateFilterUnit,
        Field(
            description="Units for relative date filters.",
            title="RelativeDateRangeFilterUnit",
        ),
    ]


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class SegmentTrigger(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentTriggerType")] = "segment"
    id: str | None = None


class SendEmailActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["send-email"], Field(title="SendEmailActionLinkOnlyType")]
    links: Link


class SendInternalAlertActionData(KlaviyoModel):
    message: FlowInternalAlert
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="SendInternalAlertActionDataStatus",
        ),
    ] = "draft"


class SendInternalAlertActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["send-internal-alert"],
        Field(title="SendInternalAlertActionLinkOnlyType"),
    ]
    links: Link


class SendPushNotificationActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["send-mobile-push"],
        Field(title="SendPushNotificationActionLinkOnlyType"),
    ]
    links: Link


class SendSmsActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["send-sms"], Field(title="SendSmsActionLinkOnlyType")]
    links: Link


class SendWebhookActionData(KlaviyoModel):
    message: FlowWebhook
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="SendWebhookActionDataStatus",
        ),
    ] = "draft"


class SendWebhookActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["send-webhook"], Field(title="SendWebhookActionLinkOnlyType")
    ]
    links: Link


class SendWhatsAppActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["send-whatsapp"], Field(title="SendWhatsAppActionLinkOnlyType")
    ]
    links: Link


class SftpMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="SftpMethodFilterField")]
    method: Annotated[Literal["sftp"], Field(title="SftpMethodFilterMethod")]


class ShopifyIntegrationFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="ShopifyIntegrationFilterType")]
    operator: Annotated[Literal["in"], Field(title="ShopifyIntegrationFilterOperator")]
    value: list[Literal["shopify"]]


class ShopifyIntegrationMethodFilter(KlaviyoModel):
    field: Annotated[
        Literal["method"], Field(title="ShopifyIntegrationMethodFilterField")
    ]
    method: Annotated[
        Literal["integration"], Field(title="ShopifyIntegrationMethodFilterMethod")
    ]
    filter: ShopifyIntegrationFilter


class SinceFlowStartDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="SinceFlowStartDateFilterType")]
    operator: Annotated[
        Literal["flow-start"],
        Field(
            description="Possible operators for since flow start date.",
            title="SinceFlowStartDateFilterOperator",
        ),
    ]


class SlimImageReference(KlaviyoModel):
    static_image_asset_id: Annotated[
        int | None,
        Field(
            description="ID of the static image asset when the card uses a library image."
        ),
    ] = None
    dynamic_image_template: Annotated[
        str | None,
        Field(
            description="Dynamic image template (e.g. Django tags) for the card image."
        ),
    ] = None
    rendered_asset_url: Annotated[
        str | None, Field(description="Pre-rendered image URL when available.")
    ] = None


class SpamComplaintMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="SpamComplaintMethodFilterField")]
    method: Annotated[
        Literal["spam_complaint"], Field(title="SpamComplaintMethodFilterMethod")
    ]


class StaticCount(KlaviyoModel):
    badge_config: Annotated[Literal["set_count"], Field(title="StaticCountBadgeConfig")]
    value: str


class StaticDateFilterOperator(OpenStrEnum):
    """
    Operators for static date filters.

    E.g. "before 2023-01-01"
    """

    after = "after"
    before = "before"


class StaticDateFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="StaticDateFilterType")]
    operator: Annotated[
        StaticDateFilterOperator,
        Field(
            description='Operators for static date filters.\n\nE.g. "before 2023-01-01"',
            title="StaticDateFilterOperator",
        ),
    ]
    date: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]


class StaticDateRangeFilter(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="StaticDateRangeFilterType")]
    operator: Annotated[
        Literal["between-static"],
        Field(
            description='Operators for static date range filters.\n\nE.g. "between 2023-01-01 and 2023-02-01"',
            title="StaticDateRangeFilterOperator",
        ),
    ]
    start: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]
    end: Annotated[AwareDatetime, Field(examples=["2022-11-08T00:00:00+00:00"])]


class StaticSMSImage(KlaviyoModel):
    dynamic: Literal[False] | None = False
    static_image_asset_id: Annotated[
        int, Field(description="The ID of the static image asset to include.")
    ]


class StatusDateFilter(KlaviyoModel):
    field: Annotated[Literal["status_date"], Field(title="StatusDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )


class StringArrayOperatorStringArrayFilterOperator(OpenStrEnum):
    """
    Operators for string-in-array filters.
    """

    in_ = "in"
    not_in = "not-in"


class StringArrayOperatorStringArrayFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="StringArrayOperatorStringArrayFilterType")
    ]
    operator: Annotated[
        StringArrayOperatorStringArrayFilterOperator,
        Field(
            description="Operators for string-in-array filters.",
            title="StringArrayOperatorStringArrayFilterOperator",
        ),
    ]
    value: list[str]


class StringOperatorStringFilterOperator(OpenStrEnum):
    """
    Operators for string filters.
    """

    contains = "contains"
    ends_with = "ends-with"
    equals = "equals"
    not_contains = "not-contains"
    not_ends_with = "not-ends-with"
    not_equals = "not-equals"
    not_starts_with = "not-starts-with"
    nregex = "nregex"
    regex = "regex"
    starts_with = "starts-with"


class StringOperatorStringFilter(KlaviyoModel):
    type: Annotated[Literal["string"], Field(title="StringOperatorStringFilterType")]
    operator: Annotated[
        StringOperatorStringFilterOperator,
        Field(
            description="Operators for string filters.",
            title="StringOperatorStringFilterOperator",
        ),
    ]
    value: Annotated[str | None, Field(...)]


class StringPhoneOperatorStringArrayFilterOperator(OpenStrEnum):
    """
    Operators for phone string array filters.

    Example condition using this filter:
            {
                "type": "profile-property",
                "field": "phone",
                "filter": {
                    "type": "string",
                    "operator": "phone-country-code-in",
                    "value": ["US", "GB"]
                }
            }
    """

    phone_country_code_in = "phone-country-code-in"
    phone_country_code_not_in = "phone-country-code-not-in"


class StringPhoneOperatorStringArrayFilter(KlaviyoModel):
    type: Annotated[
        Literal["string"], Field(title="StringPhoneOperatorStringArrayFilterType")
    ]
    operator: Annotated[
        StringPhoneOperatorStringArrayFilterOperator,
        Field(
            description='Operators for phone string array filters.\n\nExample condition using this filter:\n        {\n            "type": "profile-property",\n            "field": "phone",\n            "filter": {\n                "type": "string",\n                "operator": "phone-country-code-in",\n                "value": ["US", "GB"]\n            }\n        }',
            title="StringPhoneOperatorStringArrayFilterOperator",
        ),
    ]
    value: list[str]


class SubscribedSMSIsRcsCapableFilter(KlaviyoModel):
    field: Annotated[
        Literal["is_rcs_capable"], Field(title="SubscribedSMSIsRcsCapableFilterField")
    ]
    filter: BooleanFilter


class TagEnum(RootModel[Literal["tag"]]):
    root: Annotated[Literal["tag"], Field(title="TagEnum")]


class TagResponseAttributes(KlaviyoModel):
    name: Annotated[str, Field(description="The Tag name", examples=["My Tag"])]


class TagGroupResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")]
    id: str


class TagResponseRelationshipsTagGroup(KlaviyoModel):
    data: Annotated[
        TagGroupResourceIdentifier | None, Field(title="TagGroupResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")]
    id: str


class TagResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")]
    id: str


class TagResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class CampaignResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")]
    id: str


class TagResponseRelationshipsCampaigns(KlaviyoModel):
    data: list[CampaignResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsFlows(KlaviyoModel):
    data: list[FlowResponseResource | FlowResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationships(KlaviyoModel):
    tag_group: Annotated[
        TagResponseRelationshipsTagGroup | None,
        Field(alias="tag-group", title="TagResponseRelationshipsTagGroup"),
    ] = None
    lists: Annotated[
        TagResponseRelationshipsLists | None,
        Field(title="TagResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        TagResponseRelationshipsSegments | None,
        Field(title="TagResponseRelationshipsSegments"),
    ] = None
    campaigns: Annotated[
        TagResponseRelationshipsCampaigns | None,
        Field(title="TagResponseRelationshipsCampaigns"),
    ] = None
    flows: Annotated[
        TagResponseRelationshipsFlows | None,
        Field(title="TagResponseRelationshipsFlows"),
    ] = None


class TagResponseResource(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    id: Annotated[
        str,
        Field(
            description="The Tag ID", examples=["abcd1234-ef56-gh78-ij90-abcdef123456"]
        ),
    ]
    attributes: Annotated[TagResponseAttributes, Field(title="TagResponseAttributes")]
    relationships: Annotated[
        TagResponseRelationships | None, Field(title="TagResponseRelationships")
    ] = None
    links: Links


class TargetDateActionData(KlaviyoModel):
    timezone: Annotated[
        CountdownDelayActionDataTimezone | None,
        Field(examples=["profile"], title="TargetDateActionDataTimezone"),
    ] = "profile"
    target_time: time | None = None
    target_days: list[CountdownDelayActionDataDelayUntilWeekdays] | None = None


class TargetDateActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["target-date"], Field(title="TargetDateActionLinkOnlyType")]
    links: Link


class TemplateEnum(RootModel[Literal["template"]]):
    root: Annotated[Literal["template"], Field(title="TemplateEnum")]


class TemplateResponseAttributes(KlaviyoModel):
    name: Annotated[str, Field(description="The name of the template")]
    editor_type: Annotated[
        str,
        Field(
            description="`editor_type` has a fixed set of values:\n* SYSTEM_DRAGGABLE: indicates a drag-and-drop editor template\n* SIMPLE: A rich text editor template\n* CODE: A custom HTML template\n* USER_DRAGGABLE: A hybrid template, using custom HTML in the drag-and-drop editor"
        ),
    ]
    html: Annotated[str, Field(description="The rendered HTML of the template")]
    text: Annotated[str | None, Field(description="The template plain_text")] = None
    amp: Annotated[
        str | None,
        Field(
            description="The AMP version of the template. Requires AMP Email to be enabled to access in-app. Refer to the AMP Email setup guide at https://developers.klaviyo.com/en/docs/send_amp_emails_in_klaviyo"
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="The date the template was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="The date the template was updated in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    screenshot_url: Annotated[
        str | None,
        Field(
            description="A presigned URL to an image of the rendered template, valid for 24 hours. `null` when no screenshot is currently available for the template."
        ),
    ] = None


class TemplateResponseResource(KlaviyoModel):
    type: Annotated[Literal["template"], Field(title="TemplateEnum")] = "template"
    id: Annotated[str, Field(description="The ID of template")]
    attributes: Annotated[
        TemplateResponseAttributes, Field(title="TemplateResponseAttributes")
    ]
    links: Links


class TimeDelayActionDataUnit(OpenStrEnum):
    """
    aka delay_units in app.
    """

    days = "days"
    hours = "hours"
    minutes = "minutes"


class TimeDelayActionData(KlaviyoModel):
    unit: Annotated[
        TimeDelayActionDataUnit | None,
        Field(
            description="aka delay_units in app.",
            examples=["days"],
            title="TimeDelayActionDataUnit",
        ),
    ] = "days"
    value: int
    secondary_value: int | None = None
    timezone: Annotated[
        CountdownDelayActionDataTimezone | None,
        Field(examples=["profile"], title="TimeDelayActionDataTimezone"),
    ] = "profile"
    delay_until_time: time | None = None
    delay_until_weekdays: list[CountdownDelayActionDataDelayUntilWeekdays] | None = None


class TimeDelayActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["time-delay"], Field(title="TimeDelayActionLinkOnlyType")]
    links: Link


class TriggerBranchActionDataTriggerType(OpenStrEnum):
    """
    Trigger type.
    """

    date = "date"
    list = "list"
    low_inventory = "low-inventory"
    metric = "metric"
    price_drop = "price-drop"
    scheduled = "scheduled"
    segment = "segment"


class TriggerBranchActionDataTriggerSubtype(OpenStrEnum):
    """
    Date trigger type.
    """

    custom_object = "custom-object"
    legacy_custom_object = "legacy-custom-object"
    profile_property = "profile-property"
    profile_trait = "profile-trait"


class TriggerBranchActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["trigger-split"], Field(title="TriggerBranchActionLinkOnlyType")
    ]
    links: BooleanBranchLinks


class UpdateProfileActionData(KlaviyoModel):
    profile_operations: list[
        ProfileOperationUpdateOrCreateString
        | ProfileOperationUpdateOrCreateBoolean
        | ProfileOperationUpdateOrCreateNumeric
        | ProfileOperationUpdateOrCreateDate
        | ProfileOperationUpdateOrCreateList
        | ProfileOperationDelete
        | UnknownVariant
    ]
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="UpdateProfileActionDataStatus",
        ),
    ] = "draft"


class UpdateProfileActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["update-profile"], Field(title="UpdateProfileActionLinkOnlyType")
    ]
    links: Link


class UtmParam(KlaviyoModel):
    param: str
    value: str


class APIMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="APIMethodFilterField")]
    method: Annotated[Literal["api"], Field(title="APIMethodFilterMethod")]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(
            description="Optional filter on a specific list of API keys (using last 4 digits of the key)"
        ),
    ] = None


class AbTestActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["ab-test"], Field(title="AbTestActionLinkOnlyType")]
    links: Link


class ActionOutputCondition(KlaviyoModel):
    type: Annotated[Literal["action-output"], Field(title="ActionOutputConditionType")]
    output_config_id: int
    field: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class ActionOutputSplitActionDataActionOutputFilterConditionGroups(KlaviyoModel):
    conditions: list[ActionOutputCondition]


class ActionOutputSplitActionDataActionOutputFilter(KlaviyoModel):
    condition_groups: list[ActionOutputSplitActionDataActionOutputFilterConditionGroups]


class ActionOutputSplitActionData(KlaviyoModel):
    action_output_filter: Annotated[
        ActionOutputSplitActionDataActionOutputFilter | None,
        Field(title="ActionOutputSplitActionDataActionOutputFilter"),
    ]


class ActionOutputSplitActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["action-output-split"],
        Field(title="ActionOutputSplitActionLinkOnlyType"),
    ]
    links: BooleanBranchLinks


class BackInStockDelayAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["back-in-stock-delay"], Field(title="BackInStockDelayActionType")
    ] = "back-in-stock-delay"
    links: Link | None = None


class BackInStockDelayActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["back-in-stock-delay"],
        Field(title="BackInStockDelayActionLinkOnlyType"),
    ]
    links: Link


class BounceDateFilter(KlaviyoModel):
    field: Annotated[Literal["bounce_date"], Field(title="BounceDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | IsSetExistenceFilter
        | UnknownVariant
    )


class CodeAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["code"], Field(title="CodeActionType")] = "code"
    links: Link | None = None
    data: CodeActionData | None = None


class CodeActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["code"], Field(title="CodeActionLinkOnlyType")]
    links: Link


class ContentExperimentActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["content-experiment"],
        Field(title="ContentExperimentActionLinkOnlyType"),
    ]
    links: Link


class CountdownDelayAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["countdown-delay"], Field(title="CountdownDelayActionType")
    ] = "countdown-delay"
    links: Link | None = None
    data: CountdownDelayActionData


class CountdownDelayActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["countdown-delay"], Field(title="CountdownDelayActionLinkOnlyType")
    ]
    links: Link


class CustomPropertyCondition(KlaviyoModel):
    type: Annotated[
        Literal["custom-object-property"], Field(title="CustomPropertyConditionType")
    ]
    custom_object_label: str
    field: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class CustomTriggerCondition(KlaviyoModel):
    type: Annotated[
        Literal["custom-object-trigger-property"],
        Field(title="CustomTriggerConditionType"),
    ]
    property_id: int
    filter: (
        StringOperatorStringFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeDateRangeFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class CustomSourceFilter(KlaviyoModel):
    field: Annotated[Literal["custom_source"], Field(title="CustomSourceFilterField")]
    filter: EqualsStringFilter


class CustomerHubBlockActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["enroll-customer-hub-block"],
        Field(title="CustomerHubBlockActionLinkOnlyType"),
    ]
    links: Link


class EffectiveDateFilter(KlaviyoModel):
    field: Annotated[Literal["effective_date"], Field(title="EffectiveDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )


class EnrollFormActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["enroll-form"], Field(title="EnrollFormActionLinkOnlyType")]
    links: Link


class FlowActionEncodedResponseRelationshipsFlow(KlaviyoModel):
    data: Annotated[
        FlowResponseResource | FlowResourceIdentifier | None,
        Field(title="FlowResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class FlowActionEncodedResponseRelationshipsFlowMessages(KlaviyoModel):
    data: (
        list[FlowMessageEncodedResponseResource | FlowMessageResourceIdentifier] | None
    ) = None
    links: RelationshipLinks | None = None


class FlowActionEncodedResponseRelationships(KlaviyoModel):
    flow: Annotated[
        FlowActionEncodedResponseRelationshipsFlow | None,
        Field(title="FlowActionEncodedResponseRelationshipsFlow"),
    ] = None
    flow_messages: Annotated[
        FlowActionEncodedResponseRelationshipsFlowMessages | None,
        Field(
            alias="flow-messages",
            title="FlowActionEncodedResponseRelationshipsFlowMessages",
        ),
    ] = None


class FlowActionInsertQueryRelationshipsFlow(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[FlowResourceIdentifier, Field(title="FlowResourceIdentifier")]


class FlowActionInsertQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    flow: Annotated[
        FlowActionInsertQueryRelationshipsFlow | None,
        Field(title="FlowActionInsertQueryRelationshipsFlow"),
    ] = None


class FlowMessageEncodedResponseRelationshipsFlowAction(KlaviyoModel):
    data: Annotated[
        FlowActionEncodedResponseResource | FlowActionResourceIdentifier | None,
        Field(title="FlowActionResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TemplateResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["template"], Field(title="TemplateEnum")]
    id: str


class FlowMessageEncodedResponseRelationshipsTemplate(KlaviyoModel):
    data: Annotated[
        TemplateResponseResource | TemplateResourceIdentifier | None,
        Field(title="TemplateResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class FlowMessageEncodedResponseRelationships(KlaviyoModel):
    flow_action: Annotated[
        FlowMessageEncodedResponseRelationshipsFlowAction | None,
        Field(
            alias="flow-action",
            title="FlowMessageEncodedResponseRelationshipsFlowAction",
        ),
    ] = None
    template: Annotated[
        FlowMessageEncodedResponseRelationshipsTemplate | None,
        Field(title="FlowMessageEncodedResponseRelationshipsTemplate"),
    ] = None


class FlowResponseRelationshipsFlowActions(KlaviyoModel):
    data: (
        list[FlowActionEncodedResponseResource | FlowActionResourceIdentifier] | None
    ) = None
    links: RelationshipLinks | None = None


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")]
    id: str


class FlowResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResponseResource | TagResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class FlowResponseRelationships(KlaviyoModel):
    flow_actions: Annotated[
        FlowResponseRelationshipsFlowActions | None,
        Field(alias="flow-actions", title="FlowResponseRelationshipsFlowActions"),
    ] = None
    tags: Annotated[
        FlowResponseRelationshipsTags | None,
        Field(title="FlowResponseRelationshipsTags"),
    ] = None


class FlowResponseResource(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str
    attributes: Annotated[FlowResponseAttributes, Field(title="FlowResponseAttributes")]
    relationships: Annotated[
        FlowResponseRelationships | None, Field(title="FlowResponseRelationships")
    ] = None
    links: Links


class FlowUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FlowUpdateQueryResource


class FlowV2ResponseRelationshipsFlowActions(FlowResponseRelationshipsFlowActions):
    pass


class FlowV2ResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class FlowV2ResponseRelationships(KlaviyoModel):
    flow_actions: Annotated[
        FlowV2ResponseRelationshipsFlowActions | None,
        Field(alias="flow-actions", title="FlowV2ResponseRelationshipsFlowActions"),
    ] = None
    tags: Annotated[
        FlowV2ResponseRelationshipsTags | None,
        Field(title="FlowV2ResponseRelationshipsTags"),
    ] = None


class FlowV2ResponseResource(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str
    attributes: Annotated[
        FlowV2ResponseAttributes, Field(title="FlowV2ResponseAttributes")
    ]
    relationships: Annotated[
        FlowV2ResponseRelationships | None, Field(title="FlowV2ResponseRelationships")
    ] = None
    links: Links


class FormMethodFilter(KlaviyoModel):
    field: Annotated[Literal["method"], Field(title="FormMethodFilterField")]
    method: Annotated[Literal["form"], Field(title="FormMethodFilterMethod")]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(description="Optional filter on a specific list of form ids"),
    ] = None


class FormSubscribeFilter(KlaviyoModel):
    field: Annotated[
        Literal["subscribe_method"], Field(title="FormSubscribeFilterField")
    ]
    method: Annotated[Literal["form"], Field(title="FormSubscribeFilterMethod")]
    filter: Annotated[
        InStringArrayFilter | None,
        Field(description="Optional filter on a specific list of form IDs"),
    ] = None


class GetFlowActionFlowMessageRelationshipResponseCollection(KlaviyoModel):
    data: list[FlowMessageResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetFlowActionFlowRelationshipResponse(KlaviyoModel):
    data: Annotated[FlowResourceIdentifier, Field(title="FlowResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFlowFlowActionRelationshipListResponseCollection(KlaviyoModel):
    data: list[FlowActionResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetFlowMessageActionRelationshipResponse(KlaviyoModel):
    data: Annotated[
        FlowActionResourceIdentifier, Field(title="FlowActionResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFlowMessageTemplateRelationshipResponse(KlaviyoModel):
    data: Annotated[
        TemplateResourceIdentifier, Field(title="TemplateResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFlowResponse(KlaviyoModel):
    data: Annotated[FlowResponseResource, Field(title="GetFlowResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFlowTagsRelationshipsResponseCollection(KlaviyoModel):
    data: list[TagResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagResponseCollection(KlaviyoModel):
    data: list[TagResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTemplateResponse(KlaviyoModel):
    data: Annotated[TemplateResponseResource, Field(title="GetTemplateResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class HasEmailMarketingSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["subscribed"], Field(title="HasEmailMarketingSubscribedSubscription")
    ]
    filters: (
        list[
            DoubleOptinFilter
            | StatusDateFilter
            | CustomSourceFilter
            | FormMethodFilter
            | PreferencePageFilter
            | APIMethodFilter
            | InboundMessageMethodFilter
            | BackInStockMethodFilter
            | SftpMethodFilter
            | ManualImportManualMethodFilter
            | ManualAddManualMethodFilter
            | ShopifyIntegrationMethodFilter
            | UnknownVariant
        ]
        | None
    ) = None


class HasPushMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="HasPushMarketingSubscription")]
    filters: list[StatusDateFilter] | None = None


class HasPushMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["push"], Field(title="HasPushMarketingConsentChannel")]
    can_receive_marketing: Literal[True]
    consent_status: HasPushMarketing


class HasSMSMarketingSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["subscribed"], Field(title="HasSMSMarketingSubscribedSubscription")
    ]
    filters: (
        list[
            StatusDateFilter
            | FormMethodFilter
            | ManualImportManualMethodFilter
            | ManualAddManualMethodFilter
            | CheckoutMethodFilter
            | InboundMessageMethodFilter
            | PreferencePageMethodFilter
            | SftpMethodFilter
            | ShopifyIntegrationMethodFilter
            | SubscribedSMSIsRcsCapableFilter
            | UnknownVariant
        ]
        | None
    ) = None


class InternalServiceActionData(KlaviyoModel):
    service_configuration: (
        InternalScheduledReportData
        | InternalTrackEventData
        | InternalScheduledReportBuilderReportData
        | InternalUnknownServiceData
        | None
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "service_method_type",
                "schedule-report",
                "schedule-report-builder-report",
                "track-event",
                "unknown",
            ),
        ]
    ) = None
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="InternalServiceActionDataStatus",
        ),
    ] = "draft"


class InternalServiceActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["internal-service"], Field(title="InternalServiceActionLinkOnlyType")
    ]
    links: Link


class InvalidEmailDateFilter(KlaviyoModel):
    field: Annotated[
        Literal["invalid_email_date"], Field(title="InvalidEmailDateFilterField")
    ]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | IsSetExistenceFilter
        | UnknownVariant
    )


class ListUpdateAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    data: ListUpdateActionData
    type: Annotated[Literal["list-update"], Field(title="ListUpdateActionType")] = (
        "list-update"
    )
    links: Link | None = None


class LowInventoryCondition(KlaviyoModel):
    type: Annotated[
        Literal["low-inventory-property"], Field(title="LowInventoryConditionType")
    ]
    metric_id: Annotated[str | None, Field(...)]
    field: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class LowInventoryTriggerTriggerFilterConditionGroups(KlaviyoModel):
    conditions: list[LowInventoryCondition]


class LowInventoryTriggerTriggerFilter(KlaviyoModel):
    condition_groups: list[LowInventoryTriggerTriggerFilterConditionGroups]


class LowInventoryTrigger(KlaviyoModel):
    type: Annotated[Literal["low-inventory"], Field(title="LowInventoryTriggerType")]
    product_level: Annotated[
        LowInventoryTriggerProductLevel,
        Field(
            description="Low inventory product level.",
            title="LowInventoryTriggerProductLevel",
        ),
    ]
    trigger_filter: Annotated[
        LowInventoryTriggerTriggerFilter | None,
        Field(title="LowInventoryTriggerTriggerFilter"),
    ]
    inventory_count: int
    audience: list[LowInventoryTriggerAudience]
    timeframe_days: Annotated[int | None, Field(examples=[30])] = 30


class ManualSuppressionDateFilter(KlaviyoModel):
    field: Annotated[
        Literal["manual_suppression_date"],
        Field(title="ManualSuppressionDateFilterField"),
    ]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | IsSetExistenceFilter
        | UnknownVariant
    )


class MediaAssetReference(KlaviyoModel):
    static_asset_id: Annotated[
        str | None, Field(description="Reference to a static media asset.")
    ] = None
    dynamic_template: Annotated[
        str | None,
        Field(
            description="Dynamic template (e.g. Django tags) resolving to the media URL."
        ),
    ] = None
    thumbnail: Annotated[
        SlimImageReference | None,
        Field(description="Optional thumbnail image reference for video media."),
    ] = None


class MessageHierarchySmsItem(KlaviyoModel):
    message: Annotated[
        str,
        Field(
            description="The plain text SMS message content.",
            examples=["Check out our latest deals: https://example.com"],
        ),
    ]
    message_format: Annotated[
        Literal["SMS"],
        Field(
            description="The format of this message (always 'SMS' for SMS entries).",
            examples=["SMS"],
            title="MessageHierarchySmsItemMessageFormat",
        ),
    ] = "SMS"
    extra: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for SMS messages (e.g., should_use_same_content flag).",
            title="MessageHierarchySmsItemExtra",
        ),
    ] = None
    image: Annotated[
        StaticSMSImage | DynamicSMSImage | None | UnknownVariant,
        Field(
            description="Image reference for MMS messages. Mutually exclusive with media."
        ),
    ] = None
    media: Annotated[
        MediaAsset | MediaAssetReference | None | UnknownVariant,
        Field(
            description="Video media for MMS messages as either a hydrated MediaAsset or a reference-style payload. Mutually exclusive with image."
        ),
    ] = None


class MetricPropertyCondition(KlaviyoModel):
    type: Annotated[
        Literal["metric-property"], Field(title="MetricPropertyConditionType")
    ]
    metric_id: str
    field: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class MetricTriggerTriggerFilterConditionGroups(KlaviyoModel):
    conditions: list[MetricPropertyCondition]


class MetricTriggerTriggerFilter(KlaviyoModel):
    condition_groups: list[MetricTriggerTriggerFilterConditionGroups]


class MetricTrigger(KlaviyoModel):
    type: Annotated[Literal["metric"], Field(title="MetricTriggerType")] = "metric"
    id: str | None = None
    trigger_filter: Annotated[
        MetricTriggerTriggerFilter | None, Field(title="MetricTriggerTriggerFilter")
    ] = None


class MultiBranchSplitActionLinkOnlyData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    branches: list[MultiBranchSplitBranchLinkOnly]


class NoEmailMarketing(KlaviyoModel):
    subscription: Annotated[Literal["any"], Field(title="NoEmailMarketingSubscription")]
    filters: (
        list[
            BounceDateFilter
            | ManualSuppressionDateFilter
            | InvalidEmailDateFilter
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "field",
                    "bounce_date",
                    "invalid_email_date",
                    "manual_suppression_date",
                ),
            ]
        ]
        | None
    ) = None


class NoEmailMarketingNeverSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["never_subscribed"],
        Field(title="NoEmailMarketingNeverSubscribedSubscription"),
    ]
    filters: list[
        BounceDateFilter
        | ManualSuppressionDateFilter
        | InvalidEmailDateFilter
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "field", "bounce_date", "invalid_email_date", "manual_suppression_date"
            ),
        ]
    ]


class NoEmailMarketingSubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["subscribed"], Field(title="NoEmailMarketingSubscribedSubscription")
    ]
    filters: list[
        BounceDateFilter
        | ManualSuppressionDateFilter
        | InvalidEmailDateFilter
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "field", "bounce_date", "invalid_email_date", "manual_suppression_date"
            ),
        ]
    ]


class NoEmailMarketingUnsubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["unsubscribed"], Field(title="NoEmailMarketingUnsubscribedSubscription")
    ]
    filters: (
        list[
            StatusDateFilter
            | APIMethodFilter
            | InboundMessageMethodFilter
            | PreferencePageMethodFilter
            | ManualRemoveMethodFilter
            | SpamComplaintMethodFilter
            | MailboxProviderMethodFilter
            | OneClickUnsubscribeMethodFilter
            | ManualImportMethodFilter
            | SftpMethodFilter
            | DataWarehouseImportMethodFilter
            | ProfileModificationMethodFilter
            | ConstantContactIntegrationMethodFilter
            | UnknownVariant
        ]
        | list[
            BounceDateFilter
            | ManualSuppressionDateFilter
            | InvalidEmailDateFilter
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "field",
                    "bounce_date",
                    "invalid_email_date",
                    "manual_suppression_date",
                ),
            ]
        ]
        | None
    ) = None


class NoSMSMarketingUnsubscribed(KlaviyoModel):
    subscription: Annotated[
        Literal["unsubscribed"], Field(title="NoSMSMarketingUnsubscribedSubscription")
    ]
    filters: (
        list[
            StatusDateFilter
            | FormMethodFilter
            | ManualImportManualMethodFilter
            | ManualAddManualMethodFilter
            | ManualRemoveMethodFilter
            | BulkRemoveMethodFilter
            | CheckoutMethodFilter
            | InboundMessageMethodFilter
            | PreferencePageMethodFilter
            | SftpMethodFilter
            | CarrierDeactivationMethodFilter
            | ProvidedLandlineMethodFilter
            | MessageBlockedMethodFilter
            | ProvidedNoAgeMethodFilter
            | FailedAgeGateMethodFilter
            | ShopifyIntegrationMethodFilter
            | UnknownVariant
        ]
        | None
    ) = None


class PatchFlowActionEncodedResponseRelationshipsFlow(
    FlowActionEncodedResponseRelationshipsFlow
):
    pass


class PatchFlowActionEncodedResponseRelationshipsFlowMessages(
    FlowActionEncodedResponseRelationshipsFlowMessages
):
    pass


class PatchFlowActionEncodedResponseRelationships(KlaviyoModel):
    flow: Annotated[
        PatchFlowActionEncodedResponseRelationshipsFlow | None,
        Field(title="PatchFlowActionEncodedResponseRelationshipsFlow"),
    ] = None
    flow_messages: Annotated[
        PatchFlowActionEncodedResponseRelationshipsFlowMessages | None,
        Field(
            alias="flow-messages",
            title="PatchFlowActionEncodedResponseRelationshipsFlowMessages",
        ),
    ] = None


class PatchFlowResponseRelationshipsFlowActions(FlowResponseRelationshipsFlowActions):
    pass


class PatchFlowResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class PatchFlowResponseRelationships(KlaviyoModel):
    flow_actions: Annotated[
        PatchFlowResponseRelationshipsFlowActions | None,
        Field(alias="flow-actions", title="PatchFlowResponseRelationshipsFlowActions"),
    ] = None
    tags: Annotated[
        PatchFlowResponseRelationshipsTags | None,
        Field(title="PatchFlowResponseRelationshipsTags"),
    ] = None


class PatchFlowResponseData(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str
    attributes: Annotated[
        PatchFlowResponseAttributes, Field(title="PatchFlowResponseAttributes")
    ]
    relationships: Annotated[
        PatchFlowResponseRelationships | None,
        Field(title="PatchFlowResponseRelationships"),
    ] = None
    links: Links


class PatchFlowResponse(KlaviyoModel):
    data: Annotated[PatchFlowResponseData, Field(title="PatchFlowResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostFlowActionEncodedResponseRelationshipsFlow(
    FlowActionEncodedResponseRelationshipsFlow
):
    pass


class PostFlowActionEncodedResponseRelationshipsFlowMessages(
    FlowActionEncodedResponseRelationshipsFlowMessages
):
    pass


class PostFlowActionEncodedResponseRelationships(KlaviyoModel):
    flow: Annotated[
        PostFlowActionEncodedResponseRelationshipsFlow | None,
        Field(title="PostFlowActionEncodedResponseRelationshipsFlow"),
    ] = None
    flow_messages: Annotated[
        PostFlowActionEncodedResponseRelationshipsFlowMessages | None,
        Field(
            alias="flow-messages",
            title="PostFlowActionEncodedResponseRelationshipsFlowMessages",
        ),
    ] = None


class PostFlowV2ResponseRelationshipsFlowActions(FlowResponseRelationshipsFlowActions):
    pass


class PostFlowV2ResponseRelationshipsTags(FlowResponseRelationshipsTags):
    pass


class PostFlowV2ResponseRelationships(KlaviyoModel):
    flow_actions: Annotated[
        PostFlowV2ResponseRelationshipsFlowActions | None,
        Field(alias="flow-actions", title="PostFlowV2ResponseRelationshipsFlowActions"),
    ] = None
    tags: Annotated[
        PostFlowV2ResponseRelationshipsTags | None,
        Field(title="PostFlowV2ResponseRelationshipsTags"),
    ] = None


class PriceDropCondition(KlaviyoModel):
    type: Annotated[
        Literal["price-drop-property"], Field(title="PriceDropConditionType")
    ]
    metric_id: Annotated[str | None, Field(...)]
    field: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class PriceDropTriggerTriggerFilterConditionGroups(KlaviyoModel):
    conditions: list[PriceDropCondition]


class PriceDropTriggerTriggerFilter(KlaviyoModel):
    condition_groups: list[PriceDropTriggerTriggerFilterConditionGroups]


class PriceDropTrigger(KlaviyoModel):
    type: Annotated[Literal["price-drop"], Field(title="PriceDropTriggerType")]
    trigger_filter: Annotated[
        PriceDropTriggerTriggerFilter | None,
        Field(title="PriceDropTriggerTriggerFilter"),
    ]
    price_drop_amount_value: int | float
    price_drop_amount_unit: Annotated[
        PriceDropTriggerPriceDropAmountUnit | None,
        Field(
            description="Price Drop amount type.",
            examples=["currency"],
            title="PriceDropTriggerPriceDropAmountUnit",
        ),
    ] = "currency"
    audience: list[PriceDropTriggerAudience]
    timeframe_days: Annotated[int | None, Field(examples=[30])] = 30
    currency_type: Annotated[
        Literal["usd"],
        Field(
            description="Currency type.",
            examples=["usd"],
            title="PriceDropTriggerCurrencyType",
        ),
    ] = "usd"


class ProfileHasCustomFilter(KlaviyoModel):
    property_id: int
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | NumericRangeFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class ProfileHasGroupMembershipCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-group-membership"],
        Field(title="ProfileHasGroupMembershipConditionType"),
    ]
    is_member: Literal[True]
    group_ids: list[str]
    timeframe_filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeDateRangeFilter
        | None
        | UnknownVariant
    ) = None


class ProfileMetricPropertyFilter(KlaviyoModel):
    property: str
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | ExistenceOperatorExistenceFilter
        | ListSetFilter
        | ListLengthFilter
        | ListSubstringFilter
        | BooleanFilter
        | NumericOperatorNumericFilter
        | UnknownVariant
    )


class ProfilePredictiveAnalyticsChannelAffinityPriorityCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionType"),
    ]
    dimension: Annotated[
        Literal["channel_affinity"],
        Field(
            description="Possible dimension for channel affinity criterion.",
            title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionDimension",
        ),
    ]
    measurement: Annotated[
        Literal["priority"],
        Field(
            title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionMeasurement"
        ),
    ]
    predicted_channel: Annotated[
        ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel,
        Field(
            description="Possible channels in a channel affinity definition.",
            title="ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel",
        ),
    ]
    filter: ProfilePredictiveAnalyticsChannelAffinityPriorityFilter


class ProfilePredictiveAnalyticsChannelAffinityRankCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsChannelAffinityRankConditionType"),
    ]
    dimension: Annotated[
        Literal["channel_affinity"],
        Field(
            description="Possible dimension for channel affinity criterion.",
            title="ProfilePredictiveAnalyticsChannelAffinityRankConditionDimension",
        ),
    ]
    measurement: Annotated[
        Literal["rank"],
        Field(
            title="ProfilePredictiveAnalyticsChannelAffinityRankConditionMeasurement"
        ),
    ]
    predicted_channel: Annotated[
        ProfilePredictiveAnalyticsChannelAffinityPriorityConditionPredictedChannel,
        Field(
            description="Possible channels in a channel affinity definition.",
            title="ProfilePredictiveAnalyticsChannelAffinityRankConditionPredictedChannel",
        ),
    ]
    filter: ProfilePredictiveAnalyticsChannelAffinityRankFilter


class ProfilePredictiveAnalyticsDateCondition(KlaviyoModel):
    dimension: Annotated[
        Literal["expected_date_of_next_purchase"],
        Field(
            description="Dimension for date profile predictive analytics conditions.",
            title="ProfilePredictiveAnalyticsDateConditionDimension",
        ),
    ]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsDateConditionType"),
    ]


class ProfilePredictiveAnalyticsStringCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-predictive-analytics"],
        Field(title="ProfilePredictiveAnalyticsStringConditionType"),
    ]
    dimension: Annotated[
        Literal["predicted_gender"],
        Field(
            description="Dimension for string profile predictive analytics conditions.",
            title="ProfilePredictiveAnalyticsStringConditionDimension",
        ),
    ]
    filter: ProfilePredictiveAnalyticsStringFilter


class ProfilePropertyCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-property"], Field(title="ProfilePropertyConditionType")
    ]
    property: Annotated[
        str,
        Field(
            description="The profile property to check. Use one of the well-known property names (e.g. `email`, `first_name`) or, for custom profile properties, the form `properties['property name']`.",
            examples=["properties['Favorite Color']"],
        ),
    ]
    filter: (
        StringOperatorStringFilter
        | StringArrayOperatorStringArrayFilter
        | StringPhoneOperatorStringArrayFilter
        | NumericOperatorNumericFilter
        | BooleanFilter
        | StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | ListContainsOperatorListContainsFilter
        | ListLengthFilter
        | ExistenceOperatorExistenceFilter
        | UnknownVariant
    )


class RCSCard(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="Unique identifier for this card.",
            examples=["44214e8f-a2fb-43b1-a8e1-1170715ffcfa"],
        ),
    ]
    title: Annotated[
        str | None,
        Field(
            description="Optional title for the card. 200 characters is the rendered-length budget; the stored value may be longer because it is template-evaluated before it reaches the carrier.",
            examples=["Special Offer"],
        ),
    ] = None
    text: Annotated[
        str | None,
        Field(
            description="The text content/description of the card. 2000 characters is the rendered-length budget; the stored value may be longer because it is template-evaluated before it reaches the carrier.",
            examples=["Check out our new collection!"],
        ),
    ] = None
    extra: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional card-specific metadata (e.g., product info). Optional.",
            title="RCSCardExtra",
        ),
    ] = None
    image: Annotated[
        ImageAsset | SlimImageReference | None | UnknownVariant,
        Field(description="Optional image for this card."),
    ] = None
    video: Annotated[
        MediaAsset | MediaAssetReference | None | UnknownVariant,
        Field(
            description="Optional video for this card. May be a hydrated MediaAsset or a reference-style payload (e.g. static_asset_id), matching MMS ``MessageHierarchySmsItem.media`` behavior."
        ),
    ] = None
    buttons: Annotated[
        list[RCSSuggestion] | None,
        Field(description="Optional action buttons for this card. At most 4."),
    ] = None


class RCSRichContent(KlaviyoModel):
    cards: Annotated[
        list[RCSCard] | None,
        Field(description="List of cards in this rich content. At most 10."),
    ] = None
    suggestions: Annotated[
        list[RCSSuggestion] | None,
        Field(
            description="List of suggestion buttons for user interaction. At most 11."
        ),
    ] = None
    file: Annotated[
        MediaAssetReference | None,
        Field(description="Standalone media file for RCS messages without cards."),
    ] = None


class RecordedDateFilter(KlaviyoModel):
    field: Annotated[Literal["recorded_date"], Field(title="RecordedDateFilterField")]
    filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | CalendarDateFilter
        | AnniversaryDateFilter
        | UnknownVariant
    )


class SendInternalAlertAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["send-internal-alert"], Field(title="SendInternalAlertActionType")
    ] = "send-internal-alert"
    links: Link | None = None
    data: SendInternalAlertActionData | None = None


class SendWebhookAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["send-webhook"], Field(title="SendWebhookActionType")] = (
        "send-webhook"
    )
    links: Link | None = None
    data: SendWebhookActionData | None = None


class TargetDateAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["target-date"], Field(title="TargetDateActionType")] = (
        "target-date"
    )
    links: Link | None = None
    data: TargetDateActionData


class TimeDelayAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["time-delay"], Field(title="TimeDelayActionType")] = (
        "time-delay"
    )
    links: Link | None = None
    data: TimeDelayActionData


class TriggerBranchActionDataTriggerFilterConditionGroups(KlaviyoModel):
    conditions: list[
        Annotated[
            MetricPropertyCondition
            | CustomTriggerCondition
            | CustomPropertyCondition
            | PriceDropCondition
            | LowInventoryCondition,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "custom-object-property",
                "custom-object-trigger-property",
                "low-inventory-property",
                "metric-property",
                "price-drop-property",
            ),
        ]
    ]


class TriggerBranchActionDataTriggerFilter(KlaviyoModel):
    condition_groups: list[TriggerBranchActionDataTriggerFilterConditionGroups]


class TriggerBranchActionData(KlaviyoModel):
    trigger_filter: Annotated[
        TriggerBranchActionDataTriggerFilter | None,
        Field(title="TriggerBranchActionDataTriggerFilter"),
    ]
    trigger_id: str
    trigger_type: Annotated[
        TriggerBranchActionDataTriggerType,
        Field(description="Trigger type.", title="TriggerBranchActionDataTriggerType"),
    ]
    trigger_subtype: Annotated[
        TriggerBranchActionDataTriggerSubtype | None,
        Field(
            description="Date trigger type.",
            title="TriggerBranchActionDataTriggerSubtype",
        ),
    ] = None


class UpdateProfileAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["update-profile"], Field(title="UpdateProfileActionType")
    ] = "update-profile"
    links: Link | None = None
    data: Annotated[
        UpdateProfileActionData | None,
        Field(description="The maximum allowed sum of profile strings is 100KB."),
    ] = None


class ActionOutputSplitAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["action-output-split"], Field(title="ActionOutputSplitActionType")
    ] = "action-output-split"
    links: BooleanBranchLinks | None = None
    data: ActionOutputSplitActionData | None = None


class CustomDateTriggerTriggerFilterConditionGroups(KlaviyoModel):
    conditions: list[CustomTriggerCondition]


class CustomDateTriggerTriggerFilter(KlaviyoModel):
    condition_groups: list[CustomDateTriggerTriggerFilterConditionGroups]


class CustomDateTrigger(KlaviyoModel):
    type: Annotated[Literal["date"], Field(title="CustomDateTriggerType")]
    date_field_type: Annotated[
        Literal["custom-object"], Field(title="CustomDateTriggerDateFieldType")
    ]
    custom_object_label: str
    custom_object_property_id: int
    object_type_id: str
    object_type_relationship_id: str
    trigger_filter: Annotated[
        CustomDateTriggerTriggerFilter | None,
        Field(title="CustomDateTriggerTriggerFilter"),
    ] = None
    timedelta_unit_before_date: Annotated[
        CustomDateTriggerTimedeltaUnitBeforeDate | None,
        Field(
            description="See FlowDateTrigger.UNIT_CHOICES in app and CountdownUnit in fender.",
            examples=["weeks"],
            title="CustomDateTriggerTimedeltaUnitBeforeDate",
        ),
    ] = "weeks"
    timedelta_value_before_date: int
    recurrence_frequency: Annotated[
        CustomDateTriggerRecurrenceFrequency | None,
        Field(
            description="aka RepeatTypes in app and RepeatType in fender.",
            examples=["monthly"],
            title="CustomDateTriggerRecurrenceFrequency",
        ),
    ] = "monthly"
    timezone: Annotated[
        CountdownDelayActionDataTimezone | None,
        Field(examples=["profile"], title="CustomDateTriggerTimezone"),
    ] = "profile"
    trigger_time: time
    trigger_days: list[CountdownDelayActionDataDelayUntilWeekdays] | None = None


class ExplicitlyReachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["explicitly_reachable"],
        Field(title="ExplicitlyReachableReachableStatus"),
    ]
    filters: list[
        EffectiveDateFilter
        | RecordedDateFilter
        | MethodFilter
        | FormSubscribeFilter
        | UnknownVariant
    ]


class ExplicitlyUnreachable(KlaviyoModel):
    reachable_status: Annotated[
        Literal["explicitly_unreachable"],
        Field(title="ExplicitlyUnreachableReachableStatus"),
    ]
    filters: list[
        EffectiveDateFilter
        | RecordedDateFilter
        | MethodFilter
        | FormSubscribeFilter
        | UnknownVariant
    ]


class FlowsProfileMetricCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-metric"], Field(title="FlowsProfileMetricConditionType")
    ]
    metric_id: str
    measurement: Annotated[
        FlowsProfileMetricConditionMeasurement,
        Field(
            description="Measurements for profile metrics.",
            title="FlowsProfileMetricConditionMeasurement",
        ),
    ]
    measurement_filter: NumericOperatorNumericFilter
    timeframe_filter: (
        StaticDateFilter
        | StaticDateRangeFilter
        | RelativeDateOperatorBaseRelativeDateFilter
        | RelativeAnniversaryDateFilter
        | RelativeDateRangeFilter
        | AlltimeDateFilter
        | SinceFlowStartDateFilter
        | UnknownVariant
    )
    metric_filters: list[ProfileMetricPropertyFilter] | None = None


class HasEmailMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["email"], Field(title="HasEmailMarketingConsentChannel")]
    can_receive_marketing: Literal[True]
    consent_status: (
        HasEmailMarketing
        | HasEmailMarketingSubscribed
        | HasEmailMarketingNeverSubscribed
        | Annotated[
            UnknownVariant,
            KnownKinds("subscription", "any", "never_subscribed", "subscribed"),
        ]
    )


class HasSMSMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["sms"], Field(title="HasSMSMarketingConsentChannel")]
    can_receive_marketing: Literal[True]
    consent_status: HasSMSMarketingSubscribed


class InternalServiceAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["internal-service"], Field(title="InternalServiceActionType")
    ] = "internal-service"
    links: Link | None = None
    data: InternalServiceActionData | None = None


class MessageHierarchyRcsItem(KlaviyoModel):
    message: Annotated[
        str | None,
        Field(
            description="The plain text message content. Often empty for RCS when rich_content is used."
        ),
    ] = ""
    message_format: Annotated[
        Literal["RCS"],
        Field(
            description="The format of this message (always 'RCS' for RCS entries).",
            examples=["RCS"],
            title="MessageHierarchyRcsItemMessageFormat",
        ),
    ] = "RCS"
    rich_content: Annotated[
        RCSRichContent | None,
        Field(description="Rich content for RCS messages (cards, suggestions, etc.)."),
    ] = None
    extra: Annotated[
        dict[str, Any] | None,
        Field(
            description="Additional metadata for RCS messages. Legacy placement. This is typically used in rich_content.cards.extra.",
            title="MessageHierarchyRcsItemExtra",
        ),
    ] = None
    image: Annotated[
        SlimImageReference | None,
        Field(
            description="Legacy top-level image reference on the RCS hierarchy row (MySQL-backed). Prefer rich_content for RCS media going forward."
        ),
    ] = None


class MultiBranchSplitActionLinkOnly(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["multi-branch-split"], Field(title="MultiBranchSplitActionLinkOnlyType")
    ]
    data: MultiBranchSplitActionLinkOnlyData


class NoEmailMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["email"], Field(title="NoEmailMarketingConsentChannel")]
    can_receive_marketing: Literal[False]
    consent_status: (
        NoEmailMarketing
        | NoEmailMarketingUnsubscribed
        | NoEmailMarketingNeverSubscribed
        | NoEmailMarketingSubscribed
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "subscription", "any", "never_subscribed", "subscribed", "unsubscribed"
            ),
        ]
    )


class NoSMSMarketingConsent(KlaviyoModel):
    channel: Annotated[Literal["sms"], Field(title="NoSMSMarketingConsentChannel")]
    can_receive_marketing: Literal[False]
    consent_status: (
        NoSMSMarketing
        | NoSMSMarketingUnsubscribed
        | NoSMSMarketingNeverSubscribed
        | Annotated[
            UnknownVariant,
            KnownKinds("subscription", "any", "never_subscribed", "unsubscribed"),
        ]
    )


class ProfileHasCustomCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-has-custom-object"],
        Field(title="ProfileHasCustomConditionType"),
    ]
    object_type_id: str
    object_type_relationship_id: str
    filter: IntegerFilter
    filters: list[ProfileHasCustomFilter]


class ProfileMarketingConsentCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-marketing-consent"],
        Field(title="ProfileMarketingConsentConditionType"),
    ]
    consent: (
        HasEmailMarketingConsent
        | NoEmailMarketingConsent
        | HasSMSMarketingConsent
        | NoSMSMarketingConsent
        | HasPushMarketingConsent
        | NoPushMarketingConsent
        | UnknownVariant
    )


class ProfilePermissionsCondition(KlaviyoModel):
    type: Annotated[
        Literal["profile-permissions"], Field(title="ProfilePermissionsConditionType")
    ]
    permission: (
        ExplicitlyReachable
        | ImplicitlyReachable
        | ImplicitlyOrExplicitlyReachable
        | ExplicitlyUnreachable
        | ImplicitlyUnreachable
        | ImplicitlyOrExplicitlyUnreachable
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "reachable_status",
                "explicitly_reachable",
                "explicitly_unreachable",
                "implicitly_or_explicitly_reachable",
                "implicitly_or_explicitly_unreachable",
                "implicitly_reachable",
                "implicitly_unreachable",
            ),
        ]
    )
    channel: Annotated[
        ProfilePermissionsConditionChannel,
        Field(
            description="Possible channels for profile permissions criterion.",
            title="ProfilePermissionsConditionChannel",
        ),
    ]


class TriggerBranchAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["trigger-split"], Field(title="TriggerBranchActionType")
    ] = "trigger-split"
    links: BooleanBranchLinks | None = None
    data: TriggerBranchActionData | None = None


class ConditionalBranchActionDataProfileFilterConditionGroups(KlaviyoModel):
    conditions: list[
        ProfilePropertyCondition
        | ProfileHasGroupMembershipCondition
        | ProfileNoGroupMembershipCondition
        | ProfileRegionCondition
        | ProfilePostalCodeDistanceCondition
        | ProfilePredictiveAnalyticsDateCondition
        | ProfilePredictiveAnalyticsStringCondition
        | ProfilePredictiveAnalyticsNumericCondition
        | ProfilePredictiveAnalyticsChannelAffinityPriorityCondition
        | ProfilePredictiveAnalyticsChannelAffinityRankCondition
        | ProfileMarketingConsentCondition
        | FlowsProfileMetricCondition
        | ProfileRandomSampleCondition
        | ProfileHasCustomCondition
        | ProfilePermissionsCondition
        | ProfileHasNotReceivedEmailMessageCondition
        | ProfileHasNotReceivedSmsMessageCondition
        | ProfileHasNotReceivedPushMessageCondition
        | UnknownVariant
    ]


class ConditionalBranchActionDataProfileFilter(KlaviyoModel):
    condition_groups: list[ConditionalBranchActionDataProfileFilterConditionGroups]


class ConditionalBranchActionData(KlaviyoModel):
    profile_filter: Annotated[
        ConditionalBranchActionDataProfileFilter | None,
        Field(title="ConditionalBranchActionDataProfileFilter"),
    ]


class FlowActionAnchorQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        ActionOutputSplitActionLinkOnly
        | BackInStockDelayActionLinkOnly
        | ConditionalBranchActionLinkOnly
        | ContentExperimentActionLinkOnly
        | SendEmailActionLinkOnly
        | SendPushNotificationActionLinkOnly
        | SendSmsActionLinkOnly
        | SendWebhookActionLinkOnly
        | SendInternalAlertActionLinkOnly
        | SendWhatsAppActionLinkOnly
        | TimeDelayActionLinkOnly
        | TriggerBranchActionLinkOnly
        | UpdateProfileActionLinkOnly
        | TargetDateActionLinkOnly
        | CountdownDelayActionLinkOnly
        | AbTestActionLinkOnly
        | InternalServiceActionLinkOnly
        | CodeActionLinkOnly
        | MultiBranchSplitActionLinkOnly
        | ListUpdateActionLinkOnly
        | EnrollFormActionLinkOnly
        | CustomerHubBlockActionLinkOnly,
        Field(
            description="The anchor action type and the single outgoing link where the new action will be inserted. The selected link must point to the new action's `temporary_id`.",
            discriminator="type",
        ),
    ]


class FlowActionAnchorQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the existing action used as the placement anchor.",
            examples=["114171580"],
        ),
    ]
    attributes: Annotated[
        FlowActionAnchorQueryAttributes, Field(title="FlowActionAnchorQueryAttributes")
    ]


class FlowActionInsertQueryAnchorAction(KlaviyoModel):
    """
    The existing action and outgoing link used as the placement anchor.
    """

    model_config = ConfigDict(extra="forbid")
    data: FlowActionAnchorQueryResource


class FlowDefinitionProfileFilterConditionGroups(KlaviyoModel):
    conditions: list[
        ProfilePropertyCondition
        | ProfileHasGroupMembershipCondition
        | ProfileNoGroupMembershipCondition
        | ProfileRegionCondition
        | ProfilePostalCodeDistanceCondition
        | ProfilePredictiveAnalyticsDateCondition
        | ProfilePredictiveAnalyticsStringCondition
        | ProfilePredictiveAnalyticsNumericCondition
        | ProfilePredictiveAnalyticsChannelAffinityPriorityCondition
        | ProfilePredictiveAnalyticsChannelAffinityRankCondition
        | ProfileMarketingConsentCondition
        | FlowsProfileMetricCondition
        | ProfileRandomSampleCondition
        | ProfileHasCustomCondition
        | ProfilePermissionsCondition
        | ProfileHasNotReceivedEmailMessageCondition
        | ProfileHasNotReceivedSmsMessageCondition
        | ProfileHasNotReceivedPushMessageCondition
        | ProfileNotInFlowCondition
        | UnknownVariant
    ]


class FlowDefinitionProfileFilter(KlaviyoModel):
    """
    Filters for users entering the flow. These filters are used on every action in the flow.
    """

    condition_groups: list[FlowDefinitionProfileFilterConditionGroups]


class FlowEmailAdditionalFiltersConditionGroups(
    ConditionalBranchActionDataProfileFilterConditionGroups
):
    pass


class FlowEmailAdditionalFilters(KlaviyoModel):
    condition_groups: list[FlowEmailAdditionalFiltersConditionGroups]


class FlowEmail(KlaviyoModel):
    from_email: str | None = None
    from_label: str | None = None
    reply_to_email: str | None = None
    cc_email: str | None = None
    bcc_email: str | None = None
    subject_line: str | None = None
    preview_text: str | None = None
    template_id: str | None = None
    smart_sending_enabled: Annotated[bool | None, Field(examples=[True])] = True
    transactional: bool | None = False
    add_tracking_params: bool | None = False
    custom_tracking_params: list[UtmParam] | None = None
    additional_filters: Annotated[
        FlowEmailAdditionalFilters | None, Field(title="FlowEmailAdditionalFilters")
    ] = None
    name: str | None = None
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None


class FlowPushNotificationAdditionalFiltersConditionGroups(
    ConditionalBranchActionDataProfileFilterConditionGroups
):
    pass


class FlowPushNotificationAdditionalFilters(KlaviyoModel):
    condition_groups: list[FlowPushNotificationAdditionalFiltersConditionGroups]


class FlowPushNotification(KlaviyoModel):
    title: str | None = None
    body: str
    sound: bool | None = False
    badge: bool | None = False
    badge_options: (
        Increment
        | StaticCount
        | Property
        | None
        | Annotated[
            UnknownVariant,
            KnownKinds("badge_config", "increment_one", "set_count", "set_property"),
        ]
    ) = None
    image_id: Annotated[
        str | None,
        Field(
            description="The id of an ImageAsset. If provided, this will take precedence over a dynamic_image.",
            examples=["123"],
        ),
    ] = None
    dynamic_image: Annotated[
        str | None,
        Field(
            description="A dynamic image asset to include in the push notification.",
            examples=["{{ event.items.0.url }}"],
        ),
    ] = None
    video_asset_id: Annotated[
        str | None,
        Field(
            description="The ULID of a video asset. If provided, videos and images are mutually exclusive.",
            examples=["01ARZ3NDEKTSV4RRFFQ69G5FAV"],
        ),
    ] = None
    on_open: Annotated[
        FlowPushNotificationOnOpen | None,
        Field(
            description="See PushLinkAction in app.\n\nThis is not a flow action, but the literal action that should be\n    taken when the push notification is tapped.",
            examples=["home"],
            title="FlowPushNotificationOnOpen",
        ),
    ] = "home"
    ios_link: str | None = None
    android_link: str | None = None
    web_url: str | None = None
    push_type: Annotated[
        FlowPushNotificationPushType | None,
        Field(
            description="The type of push notification to send.",
            title="FlowPushNotificationPushType",
        ),
    ] = None
    content_available: Annotated[
        bool | None,
        Field(
            description="If true, the notification is sent with the iOS content-available flag so the app can wake in the background."
        ),
    ] = False
    send_to_inbox: Annotated[
        bool | None,
        Field(
            description="If true, the push notification is also delivered to the in-app Mobile Inbox.",
            examples=[True],
        ),
    ] = False
    inbox_ttl_seconds: Annotated[
        int | None,
        Field(
            description="How long, in seconds, the message stays in the Mobile Inbox. Must be between 1 and 7776000 (90 days). If not set, the account's default Mobile Inbox expiration is used.",
            examples=[86400],
        ),
    ] = None
    mutable_content: Annotated[
        bool | None,
        Field(
            description="If true, the notification is sent with the iOS mutable-content flag so a notification service extension can modify it."
        ),
    ] = False
    push_platform_target: Annotated[
        int | None,
        Field(
            description="Which device platform to send to: 0 for all, 1 for iOS, 2 for Android."
        ),
    ] = 0
    send_to_primary: Annotated[
        bool | None,
        Field(
            description="If true, the notification is sent only to the profile's primary device."
        ),
    ] = False
    add_tracking_params: Annotated[
        bool | None,
        Field(
            description="If true, tracking parameters are added to links in the notification."
        ),
    ] = False
    kv_pairs: Annotated[
        dict[str, Any] | None, Field(title="FlowPushNotificationKvPairs")
    ] = None
    conversion_metric_id: str | None = None
    smart_sending_enabled: Annotated[bool | None, Field(examples=[True])] = True
    additional_filters: Annotated[
        FlowPushNotificationAdditionalFilters | None,
        Field(title="FlowPushNotificationAdditionalFilters"),
    ] = None
    action_buttons: list[PushActionButtonV2] | None = None
    carousel_cards: list[PushCarouselCardV2] | None = None
    fallback_title: str | None = None
    fallback_body: str | None = None
    name: str | None = None
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None


class FlowSmsAdditionalFiltersConditionGroups(
    ConditionalBranchActionDataProfileFilterConditionGroups
):
    pass


class FlowSmsAdditionalFilters(KlaviyoModel):
    condition_groups: list[FlowSmsAdditionalFiltersConditionGroups]


class FlowSms(KlaviyoModel):
    body: str
    image_id: Annotated[
        str | None,
        Field(
            description="The id of an ImageAsset. If provided, this will take precedence over a dynamic_image.",
            examples=["123"],
        ),
    ] = None
    dynamic_image: Annotated[
        str | None,
        Field(
            description="A dynamic image asset to include in the SMS message.",
            examples=["{{ person|lookup:'image_url' }}"],
        ),
    ] = None
    message_hierarchy: Annotated[
        list[
            MessageHierarchyRcsItem
            | MessageHierarchySmsItem
            | Annotated[UnknownVariant, KnownKinds("message_format", "RCS", "SMS")]
        ]
        | None,
        Field(
            description="The message hierarchy (fallback chain): exactly one RCS entry followed by one SMS entry, in priority order. Rendering selects the first entry whose format the recipient supports."
        ),
    ] = None
    shorten_links: Annotated[bool | None, Field(examples=[True])] = True
    include_contact_card: bool | None = False
    add_org_prefix: Annotated[bool | None, Field(examples=[True])] = True
    add_info_link: Annotated[bool | None, Field(examples=[True])] = True
    add_opt_out_language: bool | None = False
    smart_sending_enabled: Annotated[bool | None, Field(examples=[True])] = True
    sms_quiet_hours_enabled: Annotated[bool | None, Field(examples=[True])] = True
    transactional: bool | None = False
    add_tracking_params: bool | None = False
    custom_tracking_params: list[UtmParam] | None = None
    template_id: str | None = None
    additional_filters: Annotated[
        FlowSmsAdditionalFilters | None, Field(title="FlowSmsAdditionalFilters")
    ] = None
    automation_id: str | None = None
    expiry_hours: int | None = None
    name: str | None = None
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None


class FlowWhatsAppAdditionalFiltersConditionGroups(
    ConditionalBranchActionDataProfileFilterConditionGroups
):
    pass


class FlowWhatsAppAdditionalFilters(KlaviyoModel):
    condition_groups: list[FlowWhatsAppAdditionalFiltersConditionGroups]


class FlowWhatsApp(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    name: str | None = None
    vendor_id: str | None = None
    smart_sending_enabled: Annotated[bool | None, Field(examples=[True])] = True
    transactional: bool | None = False
    add_tracking_params: bool | None = False
    additional_filters: Annotated[
        FlowWhatsAppAdditionalFilters | None,
        Field(title="FlowWhatsAppAdditionalFilters"),
    ] = None
    automation_id: str | None = None
    expiry_hours: int | None = None


class MultiBranchSplitBranchBranchFilterConditionGroups(KlaviyoModel):
    conditions: list[
        ProfilePropertyCondition
        | ProfileHasGroupMembershipCondition
        | ProfileNoGroupMembershipCondition
        | ProfileRegionCondition
        | ProfilePostalCodeDistanceCondition
        | ProfilePredictiveAnalyticsDateCondition
        | ProfilePredictiveAnalyticsStringCondition
        | ProfilePredictiveAnalyticsNumericCondition
        | ProfilePredictiveAnalyticsChannelAffinityPriorityCondition
        | ProfilePredictiveAnalyticsChannelAffinityRankCondition
        | ProfileMarketingConsentCondition
        | FlowsProfileMetricCondition
        | ProfileRandomSampleCondition
        | ProfileHasCustomCondition
        | ProfilePermissionsCondition
        | ProfileHasNotReceivedEmailMessageCondition
        | ProfileHasNotReceivedSmsMessageCondition
        | ProfileHasNotReceivedPushMessageCondition
        | ProfileNotInFlowCondition
        | MetricPropertyCondition
        | CustomTriggerCondition
        | CustomPropertyCondition
        | PriceDropCondition
        | LowInventoryCondition
        | UnknownVariant
    ]


class MultiBranchSplitBranchBranchFilter(KlaviyoModel):
    condition_groups: list[MultiBranchSplitBranchBranchFilterConditionGroups]


class MultiBranchSplitBranch(KlaviyoModel):
    branch_id: str
    order: int | None = None
    is_else: bool | None = False
    branch_filter: Annotated[
        MultiBranchSplitBranchBranchFilter | None,
        Field(title="MultiBranchSplitBranchBranchFilter"),
    ] = None
    links: Link | None = None
    name: str | None = None


class SendEmailActionData(KlaviyoModel):
    message: FlowEmail | None = None
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="SendEmailActionDataStatus",
        ),
    ] = "draft"


class SendPushNotificationActionData(KlaviyoModel):
    message: FlowPushNotification | None = None
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="SendPushNotificationActionDataStatus",
        ),
    ] = "draft"


class SendSmsActionData(KlaviyoModel):
    message: FlowSms | None = None
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="SendSmsActionDataStatus",
        ),
    ] = "draft"


class SendWhatsAppActionData(KlaviyoModel):
    message: FlowWhatsApp | None = None
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="SendWhatsAppActionDataStatus",
        ),
    ] = "draft"


class ConditionalBranchAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["conditional-split"], Field(title="ConditionalBranchActionType")
    ] = "conditional-split"
    links: BooleanBranchLinks | None = None
    data: ConditionalBranchActionData | None = None


class FlowMessageEncodedResponseAttributes(KlaviyoModel):
    channel: str | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    definition: Annotated[
        FlowEmail
        | FlowInternalAlert
        | FlowPushNotification
        | FlowSms
        | FlowWebhook
        | FlowWhatsApp
        | None
        | UnknownVariant,
        Field(description="The encoded flow message definition."),
    ] = None


class FlowMessageEncodedResponseResource(KlaviyoModel):
    type: Annotated[Literal["flow-message"], Field(title="FlowMessageEnum")] = (
        "flow-message"
    )
    id: str
    attributes: Annotated[
        FlowMessageEncodedResponseAttributes,
        Field(title="FlowMessageEncodedResponseAttributes"),
    ]
    relationships: Annotated[
        FlowMessageEncodedResponseRelationships | None,
        Field(title="FlowMessageEncodedResponseRelationships"),
    ] = None
    links: Links


class GetFlowMessageEncodedResponseCollection(KlaviyoModel):
    data: list[FlowMessageEncodedResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class MultiBranchSplitActionData(KlaviyoModel):
    branches: list[MultiBranchSplitBranch]
    name: str


class SendEmailAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["send-email"], Field(title="SendEmailActionType")] = (
        "send-email"
    )
    links: Link | None = None
    data: SendEmailActionData | None = None


class SendPushNotificationAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["send-mobile-push"], Field(title="SendPushNotificationActionType")
    ] = "send-mobile-push"
    links: Link | None = None
    data: SendPushNotificationActionData | None = None


class SendSmsAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["send-sms"], Field(title="SendSmsActionType")] = "send-sms"
    links: Link | None = None
    data: SendSmsActionData | None = None


class SendWhatsAppAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["send-whatsapp"], Field(title="SendWhatsAppActionType")] = (
        "send-whatsapp"
    )
    links: Link | None = None
    data: SendWhatsAppActionData | None = None


class AbTestActionDataCurrentExperiment(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    name: str | None = None
    variations: list[
        Annotated[SendEmailAction | SendSmsAction, Field(discriminator="type")]
        | Annotated[UnknownVariant, KnownKinds("type", "send-email", "send-sms")]
    ]
    allocations: Annotated[
        dict[str, Any] | None,
        Field(title="AbTestActionDataCurrentExperimentAllocations"),
    ] = None
    started: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    winner_metric: Annotated[
        AbTestActionDataCurrentExperimentWinnerMetric | None,
        Field(
            description="The metric to use to determine the winner of the A/B test action.\n\nNote that this is different from the metrics used as a flow trigger.",
            title="AbTestActionDataCurrentExperimentWinnerMetric",
        ),
    ] = None
    automatic_winner_selection_settings: AutomaticWinnerSelectionSettings | None = None


class AbTestActionData(KlaviyoModel):
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="AbTestActionDataStatus",
        ),
    ] = "draft"
    experiment_status: Annotated[
        AbTestActionDataExperimentStatus | None,
        Field(
            description="Not allowed on create.",
            examples=["draft"],
            title="AbTestActionDataExperimentStatus",
        ),
    ] = "draft"
    main_action: (
        Annotated[SendEmailAction | SendSmsAction, Field(discriminator="type")]
        | Annotated[UnknownVariant, KnownKinds("type", "send-email", "send-sms")]
    )
    current_experiment: Annotated[
        AbTestActionDataCurrentExperiment | None,
        Field(title="AbTestActionDataCurrentExperiment"),
    ] = None
    concluded_experiment_id: str | None = None
    winning_variation_id: str | None = None


class AbTestAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[Literal["ab-test"], Field(title="AbTestActionType")] = "ab-test"
    links: Link | None = None
    data: Annotated[AbTestActionData, Field(title="AbTestActionData")]


class ContentExperimentActionDataCurrentExperiment(KlaviyoModel):
    id: Annotated[str | None, Field(description="Not allowed on create.")] = None
    name: str | None = None
    variations: list[
        Annotated[
            SendPushNotificationAction | SendWhatsAppAction, Field(discriminator="type")
        ]
        | Annotated[
            UnknownVariant, KnownKinds("type", "send-mobile-push", "send-whatsapp")
        ]
    ]
    allocations: Annotated[
        dict[str, Any] | None,
        Field(title="ContentExperimentActionDataCurrentExperimentAllocations"),
    ] = None
    started: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    winner_metric: Annotated[
        ContentExperimentActionDataCurrentExperimentWinnerMetric | None,
        Field(
            description="The metric to use to determine the winner of the content experiment\n    action.",
            title="ContentExperimentActionDataCurrentExperimentWinnerMetric",
        ),
    ] = None


class ContentExperimentActionData(KlaviyoModel):
    status: Annotated[
        AbTestActionDataStatus | None,
        Field(
            description="Flow action status.",
            examples=["draft"],
            title="ContentExperimentActionDataStatus",
        ),
    ] = "draft"
    experiment_status: Annotated[
        AbTestActionDataExperimentStatus | None,
        Field(
            description="Not allowed on create.",
            title="ContentExperimentActionDataExperimentStatus",
        ),
    ] = None
    main_action: (
        Annotated[
            SendPushNotificationAction | SendWhatsAppAction, Field(discriminator="type")
        ]
        | Annotated[
            UnknownVariant, KnownKinds("type", "send-mobile-push", "send-whatsapp")
        ]
    )
    current_experiment: Annotated[
        ContentExperimentActionDataCurrentExperiment | None,
        Field(title="ContentExperimentActionDataCurrentExperiment"),
    ] = None


class ContentExperimentAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["content-experiment"], Field(title="ContentExperimentActionType")
    ] = "content-experiment"
    links: Link | None = None
    data: Annotated[
        ContentExperimentActionData, Field(title="ContentExperimentActionData")
    ]


class MultiBranchSplitAction(KlaviyoModel):
    id: Annotated[
        str | None,
        Field(
            description="The real ID of an action. Not allowed on create.",
            examples=["123"],
        ),
    ] = None
    temporary_id: Annotated[
        str | None,
        Field(
            description="A temporary ID to use only during a create operation. Existing actions should use the id field.",
            examples=["action-1"],
        ),
    ] = None
    type: Annotated[
        Literal["multi-branch-split"], Field(title="MultiBranchSplitActionType")
    ] = "multi-branch-split"
    links: Any | None = None
    data: MultiBranchSplitActionData | None = None


class PatchFlowActionEncodedResponseAttributes(KlaviyoModel):
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    definition: Annotated[
        Annotated[
            ActionOutputSplitAction
            | BackInStockDelayAction
            | ConditionalBranchAction
            | ContentExperimentAction
            | SendEmailAction
            | SendPushNotificationAction
            | SendSmsAction
            | SendWebhookAction
            | SendInternalAlertAction
            | SendWhatsAppAction
            | TimeDelayAction
            | TriggerBranchAction
            | UpdateProfileAction
            | TargetDateAction
            | CountdownDelayAction
            | AbTestAction
            | InternalServiceAction
            | CodeAction
            | MultiBranchSplitAction
            | ListUpdateAction
            | None,
            Field(discriminator="type"),
        ]
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "type",
                "ab-test",
                "action-output-split",
                "back-in-stock-delay",
                "code",
                "conditional-split",
                "content-experiment",
                "countdown-delay",
                "internal-service",
                "list-update",
                "multi-branch-split",
                "send-email",
                "send-internal-alert",
                "send-mobile-push",
                "send-sms",
                "send-webhook",
                "send-whatsapp",
                "target-date",
                "time-delay",
                "trigger-split",
                "update-profile",
            ),
        ],
        Field(description="The encoded flow action definition."),
    ] = None


class PatchFlowActionEncodedResponseData(KlaviyoModel):
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    id: str
    attributes: Annotated[
        PatchFlowActionEncodedResponseAttributes,
        Field(title="PatchFlowActionEncodedResponseAttributes"),
    ]
    relationships: Annotated[
        PatchFlowActionEncodedResponseRelationships | None,
        Field(title="PatchFlowActionEncodedResponseRelationships"),
    ] = None
    links: Links


class PatchFlowActionEncodedResponse(KlaviyoModel):
    data: Annotated[
        PatchFlowActionEncodedResponseData,
        Field(title="PatchFlowActionEncodedResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostFlowActionEncodedResponseAttributes(PatchFlowActionEncodedResponseAttributes):
    pass


class PostFlowActionEncodedResponseData(KlaviyoModel):
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    id: str
    attributes: Annotated[
        PostFlowActionEncodedResponseAttributes,
        Field(title="PostFlowActionEncodedResponseAttributes"),
    ]
    relationships: Annotated[
        PostFlowActionEncodedResponseRelationships | None,
        Field(title="PostFlowActionEncodedResponseRelationships"),
    ] = None
    links: Links


class PostFlowActionEncodedResponse(KlaviyoModel):
    data: Annotated[
        PostFlowActionEncodedResponseData,
        Field(title="PostFlowActionEncodedResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class FlowActionEncodedResponseAttributes(PatchFlowActionEncodedResponseAttributes):
    pass


class FlowActionEncodedResponseResource(KlaviyoModel):
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    id: str
    attributes: Annotated[
        FlowActionEncodedResponseAttributes,
        Field(title="FlowActionEncodedResponseAttributes"),
    ]
    relationships: Annotated[
        FlowActionEncodedResponseRelationships | None,
        Field(title="FlowActionEncodedResponseRelationships"),
    ] = None
    links: Links


class FlowActionInsertQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        ActionOutputSplitAction
        | BackInStockDelayAction
        | ConditionalBranchAction
        | ContentExperimentAction
        | SendEmailAction
        | SendPushNotificationAction
        | SendSmsAction
        | SendWebhookAction
        | SendInternalAlertAction
        | SendWhatsAppAction
        | TimeDelayAction
        | TriggerBranchAction
        | UpdateProfileAction
        | TargetDateAction
        | CountdownDelayAction
        | AbTestAction
        | InternalServiceAction
        | CodeAction
        | MultiBranchSplitAction
        | ListUpdateAction,
        Field(
            description="The complete encoded definition of the action to insert. Use a `temporary_id` instead of an `id` for the new action. The `temporary_id` correlates links within this request and is not an idempotency key.",
            discriminator="type",
            examples=[
                {
                    "type": "time-delay",
                    "temporary_id": "new-delay",
                    "data": {"unit": "hours", "value": 1},
                }
            ],
        ),
    ]
    allow_live_action: Annotated[
        bool,
        Field(
            description="Set to true to allow inserting an action that is always created live into a live flow. The action can affect profiles already progressing through that flow."
        ),
    ] = False
    anchor_action: Annotated[
        FlowActionInsertQueryAnchorAction | None,
        Field(
            alias="anchor-action",
            description="The existing action and outgoing link used as the placement anchor.",
            title="FlowActionInsertQueryAnchorAction",
        ),
    ] = None


class FlowActionInsertQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    attributes: Annotated[
        FlowActionInsertQueryAttributes, Field(title="FlowActionInsertQueryAttributes")
    ]
    relationships: Annotated[
        FlowActionInsertQueryRelationships | None,
        Field(title="FlowActionInsertQueryRelationships"),
    ] = None


class FlowActionUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    definition: Annotated[
        ActionOutputSplitAction
        | BackInStockDelayAction
        | ConditionalBranchAction
        | ContentExperimentAction
        | SendEmailAction
        | SendPushNotificationAction
        | SendSmsAction
        | SendWebhookAction
        | SendInternalAlertAction
        | SendWhatsAppAction
        | TimeDelayAction
        | TriggerBranchAction
        | UpdateProfileAction
        | TargetDateAction
        | CountdownDelayAction
        | AbTestAction
        | InternalServiceAction
        | CodeAction
        | MultiBranchSplitAction
        | ListUpdateAction,
        Field(description="The encoded flow action definition.", discriminator="type"),
    ]


class FlowActionUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["flow-action"], Field(title="FlowActionEnum")] = (
        "flow-action"
    )
    id: str | None = None
    attributes: Annotated[
        FlowActionUpdateQueryAttributes, Field(title="FlowActionUpdateQueryAttributes")
    ]
    relationships: Annotated[
        FlowActionUpdateQueryRelationships | None,
        Field(title="FlowActionUpdateQueryRelationships"),
    ] = None


class FlowDefinition(KlaviyoModel):
    triggers: Annotated[
        list[
            ListTrigger
            | SegmentTrigger
            | MetricTrigger
            | ProfilePropertyDateTrigger
            | CustomDateTrigger
            | PriceDropTrigger
            | LowInventoryTrigger
            | UnknownVariant
        ],
        Field(
            description="Corresponds to the object which triggers the flow. Only one trigger is supported."
        ),
    ]
    profile_filter: Annotated[
        FlowDefinitionProfileFilter | None,
        Field(
            description="Filters for users entering the flow. These filters are used on every action in the flow.",
            title="FlowDefinitionProfileFilter",
        ),
    ] = None
    actions: Annotated[
        list[
            Annotated[
                ActionOutputSplitAction
                | BackInStockDelayAction
                | ConditionalBranchAction
                | ContentExperimentAction
                | SendEmailAction
                | SendPushNotificationAction
                | SendSmsAction
                | SendWebhookAction
                | SendInternalAlertAction
                | SendWhatsAppAction
                | TimeDelayAction
                | TriggerBranchAction
                | UpdateProfileAction
                | TargetDateAction
                | CountdownDelayAction
                | AbTestAction
                | InternalServiceAction
                | CodeAction
                | MultiBranchSplitAction
                | ListUpdateAction,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type",
                    "ab-test",
                    "action-output-split",
                    "back-in-stock-delay",
                    "code",
                    "conditional-split",
                    "content-experiment",
                    "countdown-delay",
                    "internal-service",
                    "list-update",
                    "multi-branch-split",
                    "send-email",
                    "send-internal-alert",
                    "send-mobile-push",
                    "send-sms",
                    "send-webhook",
                    "send-whatsapp",
                    "target-date",
                    "time-delay",
                    "trigger-split",
                    "update-profile",
                ),
            ]
        ],
        Field(
            description="A list of actions that make up the flow. Actions are linked to each other by their ids."
        ),
    ]
    entry_action_id: Annotated[
        str | None,
        Field(
            description="The ID of the action that is the entry point of the flow.",
            examples=["123"],
        ),
    ]
    reentry_criteria: Annotated[
        ReentryCriteria | None,
        Field(
            description="Controls when a customer can re-enter the flow. If unit is 'alltime', a duration of 1 means no re-entry, while a duration of 0 means re-entry is allowed."
        ),
    ] = None


class GetFlowActionEncodedResponseCollection(KlaviyoModel):
    data: list[FlowActionEncodedResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetFlowActionEncodedResponse(KlaviyoModel):
    data: FlowActionEncodedResponseResource
    included: (
        list[
            Annotated[
                FlowResponseResource | FlowMessageEncodedResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "flow", "flow-message")]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFlowMessageEncodedResponse(KlaviyoModel):
    data: FlowMessageEncodedResponseResource
    included: (
        list[
            Annotated[
                FlowActionEncodedResponseResource | TemplateResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "flow-action", "template")]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetFlowResponseCollection(KlaviyoModel):
    data: list[FlowResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                FlowActionEncodedResponseResource | TagResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "flow-action", "tag")]
        ]
        | None
    ) = None


class GetFlowV2ResponseAttributes(KlaviyoModel):
    name: str | None = None
    status: str | None = None
    archived: bool | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    trigger_type: Annotated[
        FlowResponseTriggerType | None,
        Field(
            description="Corresponds to the object which triggered the flow.",
            title="FlowV2ResponseTriggerType",
        ),
    ] = None
    definition: Annotated[
        FlowDefinition | None,
        Field(
            description="The encoded flow definition. Unsupported objects (triggers, actions, etc.) will be included but labeled as unsupported."
        ),
    ] = None


class GetFlowV2ResponseData(FlowV2ResponseResource):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    attributes: Annotated[
        GetFlowV2ResponseAttributes, Field(title="GetFlowV2ResponseAttributes")
    ]


class GetFlowV2Response(KlaviyoModel):
    data: Annotated[GetFlowV2ResponseData, Field(title="GetFlowV2ResponseData")]
    included: (
        list[
            Annotated[
                FlowActionEncodedResponseResource | TagResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "flow-action", "tag")]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostFlowV2ResponseAttributes(KlaviyoModel):
    name: str | None = None
    status: str | None = None
    archived: bool | None = None
    created: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    updated: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None
    trigger_type: Annotated[
        FlowResponseTriggerType | None,
        Field(
            description="Corresponds to the object which triggered the flow.",
            title="PostFlowV2ResponseTriggerType",
        ),
    ] = None
    definition: Annotated[
        FlowDefinition | None,
        Field(
            description="The encoded flow definition. Unsupported objects (triggers, actions, etc.) will be included but labeled as unsupported."
        ),
    ] = None


class PostFlowV2ResponseData(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str
    attributes: Annotated[
        PostFlowV2ResponseAttributes, Field(title="PostFlowV2ResponseAttributes")
    ]
    relationships: Annotated[
        PostFlowV2ResponseRelationships | None,
        Field(title="PostFlowV2ResponseRelationships"),
    ] = None
    links: Links


class PostFlowV2Response(KlaviyoModel):
    data: Annotated[PostFlowV2ResponseData, Field(title="PostFlowV2ResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class FlowActionInsertQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FlowActionInsertQueryResource


class FlowActionUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FlowActionUpdateQueryResource


class FlowCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str, Field(description="The name of the Flow", examples=["Welcome Flow"])
    ]
    definition: Annotated[
        FlowDefinition,
        Field(
            description="The encoded flow definition. New objects that do not yet exist, such as actions, need to use a `temporary_id`, not an `id`."
        ),
    ]


class FlowCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    attributes: Annotated[
        FlowCreateQueryAttributes, Field(title="FlowCreateQueryAttributes")
    ]


class FlowCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FlowCreateQueryResource
