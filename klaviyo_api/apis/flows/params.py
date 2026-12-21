# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class ListTriggerParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    id: str | None


class SegmentTriggerParam(TypedDict, total=False):
    type: Required[Literal["segment"]]
    id: str | None


class StringOperatorStringFilterParam(TypedDict, total=False):
    type: Required[Literal["string"]]
    operator: Required[
        Literal[
            "contains",
            "ends-with",
            "equals",
            "not-contains",
            "not-ends-with",
            "not-equals",
            "not-starts-with",
            "nregex",
            "regex",
            "starts-with",
        ]
    ]
    value: Required[str | None]


class StringArrayOperatorStringArrayFilterParam(TypedDict, total=False):
    type: Required[Literal["string"]]
    operator: Required[Literal["in", "not-in"]]
    value: Required[list[str] | tuple[str, ...]]


class NumericOperatorNumericFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[
        Literal[
            "equals",
            "greater-than",
            "greater-than-or-equal",
            "less-than",
            "less-than-or-equal",
            "not-equals",
        ]
    ]
    value: Required[int | float]


class NumericRangeFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[Literal["between"]]
    start: Required[int | float]
    end: Required[int | float]


class BooleanFilterParam(TypedDict, total=False):
    type: Required[Literal["boolean"]]
    operator: Required[Literal["equals"]]
    value: Required[bool]


class StaticDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["after", "before"]]
    date: Required[str | datetime]


class StaticDateRangeFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["between-static"]]
    start: Required[str | datetime]
    end: Required[str | datetime]


class RelativeDateOperatorBaseRelativeDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["at-least", "in-the-last", "in-the-next"]]
    unit: Required[Literal["day", "hour", "week"]]
    quantity: Required[int]


class RelativeAnniversaryDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["anniversary-last", "anniversary-next"]]
    unit: Required[Literal["day", "hour", "week"]]
    quantity: Required[int]


class RelativeDateRangeFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["between"]]
    start: Required[int]
    end: Required[int]
    unit: Required[Literal["day", "hour", "week"]]


class CalendarDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["calendar-month"]]
    value: Required[int]


class AnniversaryDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["anniversary", "anniversary-month"]]


class ListContainsOperatorListContainsFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[Literal["contains", "not-contains"]]
    value: Required[int | str | None]


class ListLengthFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[
        Literal[
            "length-equals",
            "length-greater-than",
            "length-greater-than-or-equal",
            "length-less-than",
            "length-less-than-or-equal",
        ]
    ]
    value: Required[int]


class ExistenceOperatorExistenceFilterParam(TypedDict, total=False):
    type: Required[Literal["existence"]]
    operator: Required[Literal["is-set", "not-set"]]


class MetricPropertyConditionParam(TypedDict, total=False):
    type: Required[Literal["metric-property"]]
    metric_id: Required[str]
    field: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class MetricTriggerTriggerFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[Sequence[MetricPropertyConditionParam]]


class MetricTriggerTriggerFilterParam(TypedDict, total=False):
    condition_groups: Required[Sequence[MetricTriggerTriggerFilterConditionGroupsParam]]


class MetricTriggerParam(TypedDict, total=False):
    type: Required[Literal["metric"]]
    id: str | None
    trigger_filter: MetricTriggerTriggerFilterParam | None


class ProfilePropertyDateTriggerParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    date_field_type: Required[Literal["profile-property"]]
    date_profile_property: Required[str]
    timedelta_unit_before_date: Literal["days", "months", "weeks"]
    timedelta_value_before_date: Required[int]
    recurrence_frequency: Literal["annually", "monthly", "never", "weekly"]
    timezone: Literal[
        "Africa/Abidjan",
        "Africa/Accra",
        "Africa/Addis_Ababa",
        "Africa/Algiers",
        "Africa/Asmara",
        "Africa/Bamako",
        "Africa/Bangui",
        "Africa/Banjul",
        "Africa/Bissau",
        "Africa/Blantyre",
        "Africa/Brazzaville",
        "Africa/Bujumbura",
        "Africa/Cairo",
        "Africa/Casablanca",
        "Africa/Ceuta",
        "Africa/Conakry",
        "Africa/Dakar",
        "Africa/Dar_es_Salaam",
        "Africa/Djibouti",
        "Africa/Douala",
        "Africa/El_Aaiun",
        "Africa/Freetown",
        "Africa/Gaborone",
        "Africa/Harare",
        "Africa/Johannesburg",
        "Africa/Juba",
        "Africa/Kampala",
        "Africa/Khartoum",
        "Africa/Kigali",
        "Africa/Kinshasa",
        "Africa/Lagos",
        "Africa/Libreville",
        "Africa/Lome",
        "Africa/Luanda",
        "Africa/Lubumbashi",
        "Africa/Lusaka",
        "Africa/Malabo",
        "Africa/Maputo",
        "Africa/Maseru",
        "Africa/Mbabane",
        "Africa/Mogadishu",
        "Africa/Monrovia",
        "Africa/Nairobi",
        "Africa/Ndjamena",
        "Africa/Niamey",
        "Africa/Nouakchott",
        "Africa/Ouagadougou",
        "Africa/Porto-Novo",
        "Africa/Sao_Tome",
        "Africa/Tripoli",
        "Africa/Tunis",
        "Africa/Windhoek",
        "America/Adak",
        "America/Anchorage",
        "America/Anguilla",
        "America/Antigua",
        "America/Araguaina",
        "America/Argentina/Buenos_Aires",
        "America/Argentina/Catamarca",
        "America/Argentina/Cordoba",
        "America/Argentina/Jujuy",
        "America/Argentina/La_Rioja",
        "America/Argentina/Mendoza",
        "America/Argentina/Rio_Gallegos",
        "America/Argentina/Salta",
        "America/Argentina/San_Juan",
        "America/Argentina/San_Luis",
        "America/Argentina/Tucuman",
        "America/Argentina/Ushuaia",
        "America/Aruba",
        "America/Asuncion",
        "America/Atikokan",
        "America/Bahia",
        "America/Bahia_Banderas",
        "America/Barbados",
        "America/Belem",
        "America/Belize",
        "America/Blanc-Sablon",
        "America/Boa_Vista",
        "America/Bogota",
        "America/Boise",
        "America/Cambridge_Bay",
        "America/Campo_Grande",
        "America/Cancun",
        "America/Caracas",
        "America/Cayenne",
        "America/Cayman",
        "America/Chicago",
        "America/Chihuahua",
        "America/Ciudad_Juarez",
        "America/Costa_Rica",
        "America/Coyhaique",
        "America/Creston",
        "America/Cuiaba",
        "America/Curacao",
        "America/Danmarkshavn",
        "America/Dawson",
        "America/Dawson_Creek",
        "America/Denver",
        "America/Detroit",
        "America/Dominica",
        "America/Edmonton",
        "America/Eirunepe",
        "America/El_Salvador",
        "America/Fort_Nelson",
        "America/Fortaleza",
        "America/Glace_Bay",
        "America/Goose_Bay",
        "America/Grand_Turk",
        "America/Grenada",
        "America/Guadeloupe",
        "America/Guatemala",
        "America/Guayaquil",
        "America/Guyana",
        "America/Halifax",
        "America/Havana",
        "America/Hermosillo",
        "America/Indiana/Indianapolis",
        "America/Indiana/Knox",
        "America/Indiana/Marengo",
        "America/Indiana/Petersburg",
        "America/Indiana/Tell_City",
        "America/Indiana/Vevay",
        "America/Indiana/Vincennes",
        "America/Indiana/Winamac",
        "America/Inuvik",
        "America/Iqaluit",
        "America/Jamaica",
        "America/Juneau",
        "America/Kentucky/Louisville",
        "America/Kentucky/Monticello",
        "America/Kralendijk",
        "America/La_Paz",
        "America/Lima",
        "America/Los_Angeles",
        "America/Lower_Princes",
        "America/Maceio",
        "America/Managua",
        "America/Manaus",
        "America/Marigot",
        "America/Martinique",
        "America/Matamoros",
        "America/Mazatlan",
        "America/Menominee",
        "America/Merida",
        "America/Metlakatla",
        "America/Mexico_City",
        "America/Miquelon",
        "America/Moncton",
        "America/Monterrey",
        "America/Montevideo",
        "America/Montserrat",
        "America/Nassau",
        "America/New_York",
        "America/Nome",
        "America/Noronha",
        "America/North_Dakota/Beulah",
        "America/North_Dakota/Center",
        "America/North_Dakota/New_Salem",
        "America/Nuuk",
        "America/Ojinaga",
        "America/Panama",
        "America/Paramaribo",
        "America/Phoenix",
        "America/Port-au-Prince",
        "America/Port_of_Spain",
        "America/Porto_Velho",
        "America/Puerto_Rico",
        "America/Punta_Arenas",
        "America/Rankin_Inlet",
        "America/Recife",
        "America/Regina",
        "America/Resolute",
        "America/Rio_Branco",
        "America/Santarem",
        "America/Santiago",
        "America/Santo_Domingo",
        "America/Sao_Paulo",
        "America/Scoresbysund",
        "America/Sitka",
        "America/St_Barthelemy",
        "America/St_Johns",
        "America/St_Kitts",
        "America/St_Lucia",
        "America/St_Thomas",
        "America/St_Vincent",
        "America/Swift_Current",
        "America/Tegucigalpa",
        "America/Thule",
        "America/Tijuana",
        "America/Toronto",
        "America/Tortola",
        "America/Vancouver",
        "America/Whitehorse",
        "America/Winnipeg",
        "America/Yakutat",
        "Antarctica/Casey",
        "Antarctica/Davis",
        "Antarctica/DumontDUrville",
        "Antarctica/Macquarie",
        "Antarctica/Mawson",
        "Antarctica/McMurdo",
        "Antarctica/Palmer",
        "Antarctica/Rothera",
        "Antarctica/Syowa",
        "Antarctica/Troll",
        "Antarctica/Vostok",
        "Arctic/Longyearbyen",
        "Asia/Aden",
        "Asia/Almaty",
        "Asia/Amman",
        "Asia/Anadyr",
        "Asia/Aqtau",
        "Asia/Aqtobe",
        "Asia/Ashgabat",
        "Asia/Atyrau",
        "Asia/Baghdad",
        "Asia/Bahrain",
        "Asia/Baku",
        "Asia/Bangkok",
        "Asia/Barnaul",
        "Asia/Beirut",
        "Asia/Bishkek",
        "Asia/Brunei",
        "Asia/Chita",
        "Asia/Colombo",
        "Asia/Damascus",
        "Asia/Dhaka",
        "Asia/Dili",
        "Asia/Dubai",
        "Asia/Dushanbe",
        "Asia/Famagusta",
        "Asia/Gaza",
        "Asia/Hebron",
        "Asia/Ho_Chi_Minh",
        "Asia/Hong_Kong",
        "Asia/Hovd",
        "Asia/Irkutsk",
        "Asia/Jakarta",
        "Asia/Jayapura",
        "Asia/Jerusalem",
        "Asia/Kabul",
        "Asia/Kamchatka",
        "Asia/Karachi",
        "Asia/Kathmandu",
        "Asia/Khandyga",
        "Asia/Kolkata",
        "Asia/Krasnoyarsk",
        "Asia/Kuala_Lumpur",
        "Asia/Kuching",
        "Asia/Kuwait",
        "Asia/Macau",
        "Asia/Magadan",
        "Asia/Makassar",
        "Asia/Manila",
        "Asia/Muscat",
        "Asia/Nicosia",
        "Asia/Novokuznetsk",
        "Asia/Novosibirsk",
        "Asia/Omsk",
        "Asia/Oral",
        "Asia/Phnom_Penh",
        "Asia/Pontianak",
        "Asia/Pyongyang",
        "Asia/Qatar",
        "Asia/Qostanay",
        "Asia/Qyzylorda",
        "Asia/Riyadh",
        "Asia/Sakhalin",
        "Asia/Samarkand",
        "Asia/Seoul",
        "Asia/Shanghai",
        "Asia/Singapore",
        "Asia/Srednekolymsk",
        "Asia/Taipei",
        "Asia/Tashkent",
        "Asia/Tbilisi",
        "Asia/Tehran",
        "Asia/Thimphu",
        "Asia/Tokyo",
        "Asia/Tomsk",
        "Asia/Ulaanbaatar",
        "Asia/Urumqi",
        "Asia/Ust-Nera",
        "Asia/Vientiane",
        "Asia/Vladivostok",
        "Asia/Yakutsk",
        "Asia/Yangon",
        "Asia/Yekaterinburg",
        "Asia/Yerevan",
        "Atlantic/Azores",
        "Atlantic/Bermuda",
        "Atlantic/Canary",
        "Atlantic/Cape_Verde",
        "Atlantic/Faroe",
        "Atlantic/Madeira",
        "Atlantic/Reykjavik",
        "Atlantic/South_Georgia",
        "Atlantic/St_Helena",
        "Atlantic/Stanley",
        "Australia/Adelaide",
        "Australia/Brisbane",
        "Australia/Broken_Hill",
        "Australia/Darwin",
        "Australia/Eucla",
        "Australia/Hobart",
        "Australia/Lindeman",
        "Australia/Lord_Howe",
        "Australia/Melbourne",
        "Australia/Perth",
        "Australia/Sydney",
        "Canada/Atlantic",
        "Canada/Central",
        "Canada/Eastern",
        "Canada/Mountain",
        "Canada/Newfoundland",
        "Canada/Pacific",
        "Europe/Amsterdam",
        "Europe/Andorra",
        "Europe/Astrakhan",
        "Europe/Athens",
        "Europe/Belgrade",
        "Europe/Berlin",
        "Europe/Bratislava",
        "Europe/Brussels",
        "Europe/Bucharest",
        "Europe/Budapest",
        "Europe/Busingen",
        "Europe/Chisinau",
        "Europe/Copenhagen",
        "Europe/Dublin",
        "Europe/Gibraltar",
        "Europe/Guernsey",
        "Europe/Helsinki",
        "Europe/Isle_of_Man",
        "Europe/Istanbul",
        "Europe/Jersey",
        "Europe/Kaliningrad",
        "Europe/Kirov",
        "Europe/Kyiv",
        "Europe/Lisbon",
        "Europe/Ljubljana",
        "Europe/London",
        "Europe/Luxembourg",
        "Europe/Madrid",
        "Europe/Malta",
        "Europe/Mariehamn",
        "Europe/Minsk",
        "Europe/Monaco",
        "Europe/Moscow",
        "Europe/Oslo",
        "Europe/Paris",
        "Europe/Podgorica",
        "Europe/Prague",
        "Europe/Riga",
        "Europe/Rome",
        "Europe/Samara",
        "Europe/San_Marino",
        "Europe/Sarajevo",
        "Europe/Saratov",
        "Europe/Simferopol",
        "Europe/Skopje",
        "Europe/Sofia",
        "Europe/Stockholm",
        "Europe/Tallinn",
        "Europe/Tirane",
        "Europe/Ulyanovsk",
        "Europe/Vaduz",
        "Europe/Vatican",
        "Europe/Vienna",
        "Europe/Vilnius",
        "Europe/Volgograd",
        "Europe/Warsaw",
        "Europe/Zagreb",
        "Europe/Zurich",
        "GMT",
        "Indian/Antananarivo",
        "Indian/Chagos",
        "Indian/Christmas",
        "Indian/Cocos",
        "Indian/Comoro",
        "Indian/Kerguelen",
        "Indian/Mahe",
        "Indian/Maldives",
        "Indian/Mauritius",
        "Indian/Mayotte",
        "Indian/Reunion",
        "Pacific/Apia",
        "Pacific/Auckland",
        "Pacific/Bougainville",
        "Pacific/Chatham",
        "Pacific/Chuuk",
        "Pacific/Easter",
        "Pacific/Efate",
        "Pacific/Fakaofo",
        "Pacific/Fiji",
        "Pacific/Funafuti",
        "Pacific/Galapagos",
        "Pacific/Gambier",
        "Pacific/Guadalcanal",
        "Pacific/Guam",
        "Pacific/Honolulu",
        "Pacific/Kanton",
        "Pacific/Kiritimati",
        "Pacific/Kosrae",
        "Pacific/Kwajalein",
        "Pacific/Majuro",
        "Pacific/Marquesas",
        "Pacific/Midway",
        "Pacific/Nauru",
        "Pacific/Niue",
        "Pacific/Norfolk",
        "Pacific/Noumea",
        "Pacific/Pago_Pago",
        "Pacific/Palau",
        "Pacific/Pitcairn",
        "Pacific/Pohnpei",
        "Pacific/Port_Moresby",
        "Pacific/Rarotonga",
        "Pacific/Saipan",
        "Pacific/Tahiti",
        "Pacific/Tarawa",
        "Pacific/Tongatapu",
        "Pacific/Wake",
        "Pacific/Wallis",
        "US/Alaska",
        "US/Arizona",
        "US/Central",
        "US/Eastern",
        "US/Hawaii",
        "US/Mountain",
        "US/Pacific",
        "UTC",
        "profile",
    ]
    trigger_time: Required[str]
    trigger_days: (
        Sequence[
            Literal[
                "friday",
                "monday",
                "saturday",
                "sunday",
                "thursday",
                "tuesday",
                "wednesday",
            ]
        ]
        | None
    )


class CustomObjectTriggerConditionParam(TypedDict, total=False):
    type: Required[Literal["custom-object-trigger-property"]]
    property_id: Required[int]
    filter: Required[
        StringOperatorStringFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeDateRangeFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class CustomDateTriggerTriggerFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[Sequence[CustomObjectTriggerConditionParam]]


class CustomDateTriggerTriggerFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[CustomDateTriggerTriggerFilterConditionGroupsParam]
    ]


class CustomObjectDateTriggerParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    date_field_type: Required[Literal["custom-object"]]
    custom_object_label: Required[str]
    custom_object_property_id: Required[int]
    object_type_id: Required[str]
    object_type_relationship_id: Required[str]
    trigger_filter: CustomDateTriggerTriggerFilterParam | None
    timedelta_unit_before_date: Literal["days", "months", "weeks"]
    timedelta_value_before_date: Required[int]
    recurrence_frequency: Literal["annually", "monthly", "never", "weekly"]
    timezone: Literal[
        "Africa/Abidjan",
        "Africa/Accra",
        "Africa/Addis_Ababa",
        "Africa/Algiers",
        "Africa/Asmara",
        "Africa/Bamako",
        "Africa/Bangui",
        "Africa/Banjul",
        "Africa/Bissau",
        "Africa/Blantyre",
        "Africa/Brazzaville",
        "Africa/Bujumbura",
        "Africa/Cairo",
        "Africa/Casablanca",
        "Africa/Ceuta",
        "Africa/Conakry",
        "Africa/Dakar",
        "Africa/Dar_es_Salaam",
        "Africa/Djibouti",
        "Africa/Douala",
        "Africa/El_Aaiun",
        "Africa/Freetown",
        "Africa/Gaborone",
        "Africa/Harare",
        "Africa/Johannesburg",
        "Africa/Juba",
        "Africa/Kampala",
        "Africa/Khartoum",
        "Africa/Kigali",
        "Africa/Kinshasa",
        "Africa/Lagos",
        "Africa/Libreville",
        "Africa/Lome",
        "Africa/Luanda",
        "Africa/Lubumbashi",
        "Africa/Lusaka",
        "Africa/Malabo",
        "Africa/Maputo",
        "Africa/Maseru",
        "Africa/Mbabane",
        "Africa/Mogadishu",
        "Africa/Monrovia",
        "Africa/Nairobi",
        "Africa/Ndjamena",
        "Africa/Niamey",
        "Africa/Nouakchott",
        "Africa/Ouagadougou",
        "Africa/Porto-Novo",
        "Africa/Sao_Tome",
        "Africa/Tripoli",
        "Africa/Tunis",
        "Africa/Windhoek",
        "America/Adak",
        "America/Anchorage",
        "America/Anguilla",
        "America/Antigua",
        "America/Araguaina",
        "America/Argentina/Buenos_Aires",
        "America/Argentina/Catamarca",
        "America/Argentina/Cordoba",
        "America/Argentina/Jujuy",
        "America/Argentina/La_Rioja",
        "America/Argentina/Mendoza",
        "America/Argentina/Rio_Gallegos",
        "America/Argentina/Salta",
        "America/Argentina/San_Juan",
        "America/Argentina/San_Luis",
        "America/Argentina/Tucuman",
        "America/Argentina/Ushuaia",
        "America/Aruba",
        "America/Asuncion",
        "America/Atikokan",
        "America/Bahia",
        "America/Bahia_Banderas",
        "America/Barbados",
        "America/Belem",
        "America/Belize",
        "America/Blanc-Sablon",
        "America/Boa_Vista",
        "America/Bogota",
        "America/Boise",
        "America/Cambridge_Bay",
        "America/Campo_Grande",
        "America/Cancun",
        "America/Caracas",
        "America/Cayenne",
        "America/Cayman",
        "America/Chicago",
        "America/Chihuahua",
        "America/Ciudad_Juarez",
        "America/Costa_Rica",
        "America/Coyhaique",
        "America/Creston",
        "America/Cuiaba",
        "America/Curacao",
        "America/Danmarkshavn",
        "America/Dawson",
        "America/Dawson_Creek",
        "America/Denver",
        "America/Detroit",
        "America/Dominica",
        "America/Edmonton",
        "America/Eirunepe",
        "America/El_Salvador",
        "America/Fort_Nelson",
        "America/Fortaleza",
        "America/Glace_Bay",
        "America/Goose_Bay",
        "America/Grand_Turk",
        "America/Grenada",
        "America/Guadeloupe",
        "America/Guatemala",
        "America/Guayaquil",
        "America/Guyana",
        "America/Halifax",
        "America/Havana",
        "America/Hermosillo",
        "America/Indiana/Indianapolis",
        "America/Indiana/Knox",
        "America/Indiana/Marengo",
        "America/Indiana/Petersburg",
        "America/Indiana/Tell_City",
        "America/Indiana/Vevay",
        "America/Indiana/Vincennes",
        "America/Indiana/Winamac",
        "America/Inuvik",
        "America/Iqaluit",
        "America/Jamaica",
        "America/Juneau",
        "America/Kentucky/Louisville",
        "America/Kentucky/Monticello",
        "America/Kralendijk",
        "America/La_Paz",
        "America/Lima",
        "America/Los_Angeles",
        "America/Lower_Princes",
        "America/Maceio",
        "America/Managua",
        "America/Manaus",
        "America/Marigot",
        "America/Martinique",
        "America/Matamoros",
        "America/Mazatlan",
        "America/Menominee",
        "America/Merida",
        "America/Metlakatla",
        "America/Mexico_City",
        "America/Miquelon",
        "America/Moncton",
        "America/Monterrey",
        "America/Montevideo",
        "America/Montserrat",
        "America/Nassau",
        "America/New_York",
        "America/Nome",
        "America/Noronha",
        "America/North_Dakota/Beulah",
        "America/North_Dakota/Center",
        "America/North_Dakota/New_Salem",
        "America/Nuuk",
        "America/Ojinaga",
        "America/Panama",
        "America/Paramaribo",
        "America/Phoenix",
        "America/Port-au-Prince",
        "America/Port_of_Spain",
        "America/Porto_Velho",
        "America/Puerto_Rico",
        "America/Punta_Arenas",
        "America/Rankin_Inlet",
        "America/Recife",
        "America/Regina",
        "America/Resolute",
        "America/Rio_Branco",
        "America/Santarem",
        "America/Santiago",
        "America/Santo_Domingo",
        "America/Sao_Paulo",
        "America/Scoresbysund",
        "America/Sitka",
        "America/St_Barthelemy",
        "America/St_Johns",
        "America/St_Kitts",
        "America/St_Lucia",
        "America/St_Thomas",
        "America/St_Vincent",
        "America/Swift_Current",
        "America/Tegucigalpa",
        "America/Thule",
        "America/Tijuana",
        "America/Toronto",
        "America/Tortola",
        "America/Vancouver",
        "America/Whitehorse",
        "America/Winnipeg",
        "America/Yakutat",
        "Antarctica/Casey",
        "Antarctica/Davis",
        "Antarctica/DumontDUrville",
        "Antarctica/Macquarie",
        "Antarctica/Mawson",
        "Antarctica/McMurdo",
        "Antarctica/Palmer",
        "Antarctica/Rothera",
        "Antarctica/Syowa",
        "Antarctica/Troll",
        "Antarctica/Vostok",
        "Arctic/Longyearbyen",
        "Asia/Aden",
        "Asia/Almaty",
        "Asia/Amman",
        "Asia/Anadyr",
        "Asia/Aqtau",
        "Asia/Aqtobe",
        "Asia/Ashgabat",
        "Asia/Atyrau",
        "Asia/Baghdad",
        "Asia/Bahrain",
        "Asia/Baku",
        "Asia/Bangkok",
        "Asia/Barnaul",
        "Asia/Beirut",
        "Asia/Bishkek",
        "Asia/Brunei",
        "Asia/Chita",
        "Asia/Colombo",
        "Asia/Damascus",
        "Asia/Dhaka",
        "Asia/Dili",
        "Asia/Dubai",
        "Asia/Dushanbe",
        "Asia/Famagusta",
        "Asia/Gaza",
        "Asia/Hebron",
        "Asia/Ho_Chi_Minh",
        "Asia/Hong_Kong",
        "Asia/Hovd",
        "Asia/Irkutsk",
        "Asia/Jakarta",
        "Asia/Jayapura",
        "Asia/Jerusalem",
        "Asia/Kabul",
        "Asia/Kamchatka",
        "Asia/Karachi",
        "Asia/Kathmandu",
        "Asia/Khandyga",
        "Asia/Kolkata",
        "Asia/Krasnoyarsk",
        "Asia/Kuala_Lumpur",
        "Asia/Kuching",
        "Asia/Kuwait",
        "Asia/Macau",
        "Asia/Magadan",
        "Asia/Makassar",
        "Asia/Manila",
        "Asia/Muscat",
        "Asia/Nicosia",
        "Asia/Novokuznetsk",
        "Asia/Novosibirsk",
        "Asia/Omsk",
        "Asia/Oral",
        "Asia/Phnom_Penh",
        "Asia/Pontianak",
        "Asia/Pyongyang",
        "Asia/Qatar",
        "Asia/Qostanay",
        "Asia/Qyzylorda",
        "Asia/Riyadh",
        "Asia/Sakhalin",
        "Asia/Samarkand",
        "Asia/Seoul",
        "Asia/Shanghai",
        "Asia/Singapore",
        "Asia/Srednekolymsk",
        "Asia/Taipei",
        "Asia/Tashkent",
        "Asia/Tbilisi",
        "Asia/Tehran",
        "Asia/Thimphu",
        "Asia/Tokyo",
        "Asia/Tomsk",
        "Asia/Ulaanbaatar",
        "Asia/Urumqi",
        "Asia/Ust-Nera",
        "Asia/Vientiane",
        "Asia/Vladivostok",
        "Asia/Yakutsk",
        "Asia/Yangon",
        "Asia/Yekaterinburg",
        "Asia/Yerevan",
        "Atlantic/Azores",
        "Atlantic/Bermuda",
        "Atlantic/Canary",
        "Atlantic/Cape_Verde",
        "Atlantic/Faroe",
        "Atlantic/Madeira",
        "Atlantic/Reykjavik",
        "Atlantic/South_Georgia",
        "Atlantic/St_Helena",
        "Atlantic/Stanley",
        "Australia/Adelaide",
        "Australia/Brisbane",
        "Australia/Broken_Hill",
        "Australia/Darwin",
        "Australia/Eucla",
        "Australia/Hobart",
        "Australia/Lindeman",
        "Australia/Lord_Howe",
        "Australia/Melbourne",
        "Australia/Perth",
        "Australia/Sydney",
        "Canada/Atlantic",
        "Canada/Central",
        "Canada/Eastern",
        "Canada/Mountain",
        "Canada/Newfoundland",
        "Canada/Pacific",
        "Europe/Amsterdam",
        "Europe/Andorra",
        "Europe/Astrakhan",
        "Europe/Athens",
        "Europe/Belgrade",
        "Europe/Berlin",
        "Europe/Bratislava",
        "Europe/Brussels",
        "Europe/Bucharest",
        "Europe/Budapest",
        "Europe/Busingen",
        "Europe/Chisinau",
        "Europe/Copenhagen",
        "Europe/Dublin",
        "Europe/Gibraltar",
        "Europe/Guernsey",
        "Europe/Helsinki",
        "Europe/Isle_of_Man",
        "Europe/Istanbul",
        "Europe/Jersey",
        "Europe/Kaliningrad",
        "Europe/Kirov",
        "Europe/Kyiv",
        "Europe/Lisbon",
        "Europe/Ljubljana",
        "Europe/London",
        "Europe/Luxembourg",
        "Europe/Madrid",
        "Europe/Malta",
        "Europe/Mariehamn",
        "Europe/Minsk",
        "Europe/Monaco",
        "Europe/Moscow",
        "Europe/Oslo",
        "Europe/Paris",
        "Europe/Podgorica",
        "Europe/Prague",
        "Europe/Riga",
        "Europe/Rome",
        "Europe/Samara",
        "Europe/San_Marino",
        "Europe/Sarajevo",
        "Europe/Saratov",
        "Europe/Simferopol",
        "Europe/Skopje",
        "Europe/Sofia",
        "Europe/Stockholm",
        "Europe/Tallinn",
        "Europe/Tirane",
        "Europe/Ulyanovsk",
        "Europe/Vaduz",
        "Europe/Vatican",
        "Europe/Vienna",
        "Europe/Vilnius",
        "Europe/Volgograd",
        "Europe/Warsaw",
        "Europe/Zagreb",
        "Europe/Zurich",
        "GMT",
        "Indian/Antananarivo",
        "Indian/Chagos",
        "Indian/Christmas",
        "Indian/Cocos",
        "Indian/Comoro",
        "Indian/Kerguelen",
        "Indian/Mahe",
        "Indian/Maldives",
        "Indian/Mauritius",
        "Indian/Mayotte",
        "Indian/Reunion",
        "Pacific/Apia",
        "Pacific/Auckland",
        "Pacific/Bougainville",
        "Pacific/Chatham",
        "Pacific/Chuuk",
        "Pacific/Easter",
        "Pacific/Efate",
        "Pacific/Fakaofo",
        "Pacific/Fiji",
        "Pacific/Funafuti",
        "Pacific/Galapagos",
        "Pacific/Gambier",
        "Pacific/Guadalcanal",
        "Pacific/Guam",
        "Pacific/Honolulu",
        "Pacific/Kanton",
        "Pacific/Kiritimati",
        "Pacific/Kosrae",
        "Pacific/Kwajalein",
        "Pacific/Majuro",
        "Pacific/Marquesas",
        "Pacific/Midway",
        "Pacific/Nauru",
        "Pacific/Niue",
        "Pacific/Norfolk",
        "Pacific/Noumea",
        "Pacific/Pago_Pago",
        "Pacific/Palau",
        "Pacific/Pitcairn",
        "Pacific/Pohnpei",
        "Pacific/Port_Moresby",
        "Pacific/Rarotonga",
        "Pacific/Saipan",
        "Pacific/Tahiti",
        "Pacific/Tarawa",
        "Pacific/Tongatapu",
        "Pacific/Wake",
        "Pacific/Wallis",
        "US/Alaska",
        "US/Arizona",
        "US/Central",
        "US/Eastern",
        "US/Hawaii",
        "US/Mountain",
        "US/Pacific",
        "UTC",
        "profile",
    ]
    trigger_time: Required[str]
    trigger_days: (
        Sequence[
            Literal[
                "friday",
                "monday",
                "saturday",
                "sunday",
                "thursday",
                "tuesday",
                "wednesday",
            ]
        ]
        | None
    )


class PriceDropConditionParam(TypedDict, total=False):
    type: Required[Literal["price-drop-property"]]
    metric_id: Required[str | None]
    field: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class PriceDropTriggerTriggerFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[Sequence[PriceDropConditionParam]]


class PriceDropTriggerTriggerFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[PriceDropTriggerTriggerFilterConditionGroupsParam]
    ]


class PriceDropTriggerParam(TypedDict, total=False):
    type: Required[Literal["price-drop"]]
    trigger_filter: Required[PriceDropTriggerTriggerFilterParam | None]
    price_drop_amount_value: Required[int | float]
    price_drop_amount_unit: Literal["currency", "percent"]
    audience: Required[Sequence[Literal["checkout-started", "viewed"]]]
    timeframe_days: int
    currency_type: Literal["usd"]


class LowInventoryConditionParam(TypedDict, total=False):
    type: Required[Literal["low-inventory-property"]]
    metric_id: Required[str | None]
    field: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class LowInventoryTriggerTriggerFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[Sequence[LowInventoryConditionParam]]


class LowInventoryTriggerTriggerFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[LowInventoryTriggerTriggerFilterConditionGroupsParam]
    ]


class LowInventoryTriggerParam(TypedDict, total=False):
    type: Required[Literal["low-inventory"]]
    product_level: Required[Literal["product", "variant"]]
    trigger_filter: Required[LowInventoryTriggerTriggerFilterParam | None]
    inventory_count: Required[int]
    audience: Required[Sequence[Literal["added-to-cart", "checkout-started", "viewed"]]]
    timeframe_days: int


class StringPhoneOperatorStringArrayFilterParam(TypedDict, total=False):
    type: Required[Literal["string"]]
    operator: Required[Literal["phone-country-code-in", "phone-country-code-not-in"]]
    value: Required[list[str] | tuple[str, ...]]


class ProfilePropertyConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-property"]]
    property: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | StringPhoneOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class ProfileHasGroupMembershipConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-group-membership"]]
    is_member: Required[Literal[True]]
    group_ids: Required[list[str] | tuple[str, ...]]
    timeframe_filter: (
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeDateRangeFilterParam
        | None
    )


class ProfileNoGroupMembershipConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-group-membership"]]
    is_member: Required[Literal[False]]
    group_ids: Required[list[str] | tuple[str, ...]]


class ProfileRegionConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-region"]]
    in_region: Required[bool]
    region: Required[Literal["european_union", "united_states"]]


class GreaterThanPositiveNumericFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[Literal["greater-than"]]
    value: Required[int | float]


class LessThanPositiveNumericFilterParam(TypedDict, total=False):
    type: Required[Literal["numeric"]]
    operator: Required[Literal["less-than"]]
    value: Required[int | float]


class ProfilePostalCodeDistanceConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-postal-code-distance"]]
    country_code: Required[str]
    postal_code: Required[str]
    unit: Required[Literal["kilometers", "miles"]]
    filter: Required[
        GreaterThanPositiveNumericFilterParam | LessThanPositiveNumericFilterParam
    ]


class ProfilePredictiveAnalyticsDateConditionParam(TypedDict, total=False):
    dimension: Required[Literal["expected_date_of_next_purchase"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]
    type: Required[Literal["profile-predictive-analytics"]]


class ProfilePredictiveAnalyticsStringFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["equals"] | Literal["not-equals"]]
    value: Required[Literal["likely_female", "likely_male", "uncertain"]]


class ProfilePredictiveAnalyticsStringConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[Literal["predicted_gender"]]
    filter: Required[ProfilePredictiveAnalyticsStringFilterParam]


class ProfilePredictiveAnalyticsNumericConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[
        Literal[
            "average_days_between_orders",
            "average_order_value",
            "churn_probability",
            "historic_clv",
            "historic_number_of_orders",
            "predicted_clv",
            "predicted_number_of_orders",
            "total_clv",
        ]
    ]
    filter: Required[NumericOperatorNumericFilterParam]


class ProfilePredictiveAnalyticsChannelAffinityPriorityFilterParam(
    TypedDict, total=False
):
    type: Literal["numeric"]
    operator: Required[Literal["equals"]]
    value: Required[int]


class ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam(
    TypedDict, total=False
):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[Literal["channel_affinity"]]
    measurement: Required[Literal["priority"]]
    predicted_channel: Required[Literal["email", "push", "sms", "whatsapp"]]
    filter: Required[ProfilePredictiveAnalyticsChannelAffinityPriorityFilterParam]


class ProfilePredictiveAnalyticsChannelAffinityRankFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["equals"] | Literal["not-equals"]]
    value: Required[Literal["high", "low", "medium"]]


class ProfilePredictiveAnalyticsChannelAffinityRankConditionParam(
    TypedDict, total=False
):
    type: Required[Literal["profile-predictive-analytics"]]
    dimension: Required[Literal["channel_affinity"]]
    measurement: Required[Literal["rank"]]
    predicted_channel: Required[Literal["email", "push", "sms", "whatsapp"]]
    filter: Required[ProfilePredictiveAnalyticsChannelAffinityRankFilterParam]


class HasEmailMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]
    filters: None


class DoubleOptinFilterParam(TypedDict, total=False):
    field: Required[Literal["is_double_opt_in"]]
    filter: Required[BooleanFilterParam]


class StatusDateFilterParam(TypedDict, total=False):
    field: Required[Literal["status_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]


class EqualsStringFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["equals"]]
    value: Required[str | None]


class CustomSourceFilterParam(TypedDict, total=False):
    field: Required[Literal["custom_source"]]
    filter: Required[EqualsStringFilterParam]


class InStringArrayFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["in"]]
    value: Required[list[str] | tuple[str, ...]]


class FormMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["form"]]
    filter: InStringArrayFilterParam | None


class PreferencePageFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["preference_page"]]
    filter: EqualsStringFilterParam | None


class APIMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["api"]]
    filter: InStringArrayFilterParam | None


class InboundMessageMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["inbound_message"]]


class BackInStockMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["back_in_stock"]]


class SftpMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["sftp"]]


class ManualImportManualMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_import"]]
    filter: InStringArrayFilterParam | None


class ManualAddManualMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_add"]]
    filter: InStringArrayFilterParam | None


class ShopifyIntegrationFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["in"]]
    value: Required[Sequence[Literal["shopify"]]]


class ShopifyIntegrationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["integration"]]
    filter: Required[ShopifyIntegrationFilterParam]


class HasEmailMarketingSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["subscribed"]]
    filters: (
        Sequence[
            DoubleOptinFilterParam
            | StatusDateFilterParam
            | CustomSourceFilterParam
            | FormMethodFilterParam
            | PreferencePageFilterParam
            | APIMethodFilterParam
            | InboundMessageMethodFilterParam
            | BackInStockMethodFilterParam
            | SftpMethodFilterParam
            | ManualImportManualMethodFilterParam
            | ManualAddManualMethodFilterParam
            | ShopifyIntegrationMethodFilterParam
        ]
        | None
    )


class HasEmailMarketingNeverSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["never_subscribed"]]
    filters: None


class HasEmailMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["email"]]
    can_receive_marketing: Required[Literal[True]]
    consent_status: Required[
        HasEmailMarketingParam
        | HasEmailMarketingSubscribedParam
        | HasEmailMarketingNeverSubscribedParam
    ]


class IsSetExistenceFilterParam(TypedDict, total=False):
    type: Required[Literal["existence"]]
    operator: Required[Literal["is-set"]]


class BounceDateFilterParam(TypedDict, total=False):
    field: Required[Literal["bounce_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | IsSetExistenceFilterParam
    ]


class ManualSuppressionDateFilterParam(TypedDict, total=False):
    field: Required[Literal["manual_suppression_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | IsSetExistenceFilterParam
    ]


class InvalidEmailDateFilterParam(TypedDict, total=False):
    field: Required[Literal["invalid_email_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | IsSetExistenceFilterParam
    ]


class NoEmailMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]
    filters: (
        Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
        | None
    )


class PreferencePageMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["preference_page"]]


class ManualRemoveMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_remove"]]


class SpamComplaintMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["spam_complaint"]]


class MailboxProviderMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["mailbox_provider"]]


class OneClickUnsubscribeMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["one_click_unsubscribe"]]


class ManualImportMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["manual_import"]]


class DataWarehouseImportMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["data_warehouse_import"]]


class ProfileModificationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["profile_modification"]]


class ConstantContactIntegrationFilterParam(TypedDict, total=False):
    type: Literal["string"]
    operator: Required[Literal["in"]]
    value: Required[Sequence[Literal["constant_contact"]]]


class ConstantContactIntegrationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["integration"]]
    filter: Required[ConstantContactIntegrationFilterParam]


class NoEmailMarketingUnsubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["unsubscribed"]]
    filters: (
        Sequence[
            StatusDateFilterParam
            | APIMethodFilterParam
            | InboundMessageMethodFilterParam
            | PreferencePageMethodFilterParam
            | ManualRemoveMethodFilterParam
            | SpamComplaintMethodFilterParam
            | MailboxProviderMethodFilterParam
            | OneClickUnsubscribeMethodFilterParam
            | ManualImportMethodFilterParam
            | SftpMethodFilterParam
            | DataWarehouseImportMethodFilterParam
            | ProfileModificationMethodFilterParam
            | ConstantContactIntegrationMethodFilterParam
        ]
        | Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
        | None
    )


class NoEmailMarketingNeverSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["never_subscribed"]]
    filters: Required[
        Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
    ]


class NoEmailMarketingSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["subscribed"]]
    filters: Required[
        Sequence[
            BounceDateFilterParam
            | ManualSuppressionDateFilterParam
            | InvalidEmailDateFilterParam
        ]
    ]


class NoEmailMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["email"]]
    can_receive_marketing: Required[Literal[False]]
    consent_status: Required[
        NoEmailMarketingParam
        | NoEmailMarketingUnsubscribedParam
        | NoEmailMarketingNeverSubscribedParam
        | NoEmailMarketingSubscribedParam
    ]


class CheckoutMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["checkout"]]


class SubscribedSMSIsRcsCapableFilterParam(TypedDict, total=False):
    field: Required[Literal["is_rcs_capable"]]
    filter: Required[BooleanFilterParam]


class HasSMSMarketingSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["subscribed"]]
    filters: (
        Sequence[
            StatusDateFilterParam
            | FormMethodFilterParam
            | ManualImportManualMethodFilterParam
            | ManualAddManualMethodFilterParam
            | CheckoutMethodFilterParam
            | InboundMessageMethodFilterParam
            | PreferencePageMethodFilterParam
            | SftpMethodFilterParam
            | ShopifyIntegrationMethodFilterParam
            | SubscribedSMSIsRcsCapableFilterParam
        ]
        | None
    )


class HasSMSMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["sms"]]
    can_receive_marketing: Required[Literal[True]]
    consent_status: Required[HasSMSMarketingSubscribedParam]


class NoSMSMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]


class BulkRemoveMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["bulk_remove"]]


class CarrierDeactivationMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["carrier_deactivation"]]


class ProvidedLandlineMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["provided_landline"]]


class MessageBlockedMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["message_blocked"]]


class ProvidedNoAgeMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["provided_no_age"]]


class FailedAgeGateMethodFilterParam(TypedDict, total=False):
    field: Required[Literal["method"]]
    method: Required[Literal["failed_age_gate"]]


class NoSMSMarketingUnsubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["unsubscribed"]]
    filters: (
        Sequence[
            StatusDateFilterParam
            | FormMethodFilterParam
            | ManualImportManualMethodFilterParam
            | ManualAddManualMethodFilterParam
            | ManualRemoveMethodFilterParam
            | BulkRemoveMethodFilterParam
            | CheckoutMethodFilterParam
            | InboundMessageMethodFilterParam
            | PreferencePageMethodFilterParam
            | SftpMethodFilterParam
            | CarrierDeactivationMethodFilterParam
            | ProvidedLandlineMethodFilterParam
            | MessageBlockedMethodFilterParam
            | ProvidedNoAgeMethodFilterParam
            | FailedAgeGateMethodFilterParam
            | ShopifyIntegrationMethodFilterParam
        ]
        | None
    )


class NoSMSMarketingNeverSubscribedParam(TypedDict, total=False):
    subscription: Required[Literal["never_subscribed"]]


class NoSMSMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["sms"]]
    can_receive_marketing: Required[Literal[False]]
    consent_status: Required[
        NoSMSMarketingParam
        | NoSMSMarketingUnsubscribedParam
        | NoSMSMarketingNeverSubscribedParam
    ]


class HasPushMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]
    filters: Sequence[StatusDateFilterParam] | None


class HasPushMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["push"]]
    can_receive_marketing: Required[Literal[True]]
    consent_status: Required[HasPushMarketingParam]


class NoPushMarketingParam(TypedDict, total=False):
    subscription: Required[Literal["any"]]


class NoPushMarketingConsentParam(TypedDict, total=False):
    channel: Required[Literal["push"]]
    can_receive_marketing: Required[Literal[False]]
    consent_status: Required[NoPushMarketingParam]


class ProfileMarketingConsentConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-marketing-consent"]]
    consent: Required[
        HasEmailMarketingConsentParam
        | NoEmailMarketingConsentParam
        | HasSMSMarketingConsentParam
        | NoSMSMarketingConsentParam
        | HasPushMarketingConsentParam
        | NoPushMarketingConsentParam
    ]


class AlltimeDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["alltime"]]


class SinceFlowStartDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["flow-start"]]


class ListSetFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[
        Literal["contains-all", "contains-any", "not-contains-all", "not-contains-any"]
    ]
    value: Required[list[str] | tuple[str, ...]]


class ListSubstringFilterParam(TypedDict, total=False):
    type: Required[Literal["list"]]
    operator: Required[Literal["contains-substring", "not-contains-substring"]]
    value: Required[str | None]


class ProfileMetricPropertyFilterParam(TypedDict, total=False):
    property: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | ExistenceOperatorExistenceFilterParam
        | ListSetFilterParam
        | ListLengthFilterParam
        | ListSubstringFilterParam
        | BooleanFilterParam
        | NumericOperatorNumericFilterParam
    ]


class FlowsProfileMetricConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-metric"]]
    metric_id: Required[str]
    measurement: Required[Literal["count", "sum"]]
    measurement_filter: Required[NumericOperatorNumericFilterParam]
    timeframe_filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | AlltimeDateFilterParam
        | SinceFlowStartDateFilterParam
    ]
    metric_filters: Sequence[ProfileMetricPropertyFilterParam] | None


class ProfileRandomSampleConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-sample"]]
    percentage: Required[int]


class IntegerFilterParam(TypedDict, total=False):
    type: Literal["numeric"]
    operator: Required[
        Literal[
            "equals",
            "greater-than",
            "greater-than-or-equal",
            "less-than",
            "less-than-or-equal",
            "not-equals",
        ]
    ]
    value: Required[int]


class ProfileHasCustomObjectFilterParam(TypedDict, total=False):
    property_id: Required[int]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class ProfileHasCustomObjectConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-has-custom-object"]]
    object_type_id: Required[str]
    object_type_relationship_id: Required[str]
    filter: Required[IntegerFilterParam]
    filters: Required[Sequence[ProfileHasCustomObjectFilterParam]]


class EffectiveDateFilterParam(TypedDict, total=False):
    field: Required[Literal["effective_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]


class RecordedDateFilterParam(TypedDict, total=False):
    field: Required[Literal["recorded_date"]]
    filter: Required[
        StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
    ]


class MethodFilterParam(TypedDict, total=False):
    field: Required[Literal["subscribe_method"]]
    method: Required[
        Literal[
            "api",
            "back_in_stock",
            "bigcommerce",
            "bulk_remove",
            "campaign_monitor",
            "carrier_deactivation",
            "checkout",
            "constant_contact",
            "exact_target",
            "facebook",
            "failed_age_gate",
            "inbound_message",
            "integration",
            "mad_mimi",
            "magento_two",
            "mailbox_provider",
            "manual_add",
            "manual_import",
            "manual_remove",
            "message_blocked",
            "netsuite",
            "preference_page",
            "provided_landline",
            "provided_no_age",
            "sftp",
            "shopify",
            "social_instagram_message",
            "spam_complaint",
            "square",
            "wix",
            "woocommerce",
        ]
    ]


class FormSubscribeFilterParam(TypedDict, total=False):
    field: Required[Literal["subscribe_method"]]
    method: Required[Literal["form"]]
    filter: InStringArrayFilterParam | None


class ExplicitlyReachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["explicitly_reachable"]]
    filters: Required[
        Sequence[
            EffectiveDateFilterParam
            | RecordedDateFilterParam
            | MethodFilterParam
            | FormSubscribeFilterParam
        ]
    ]


class ImplicitlyReachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_reachable"]]


class ImplicitlyOrExplicitlyReachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_or_explicitly_reachable"]]


class ExplicitlyUnreachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["explicitly_unreachable"]]
    filters: Required[
        Sequence[
            EffectiveDateFilterParam
            | RecordedDateFilterParam
            | MethodFilterParam
            | FormSubscribeFilterParam
        ]
    ]


class ImplicitlyUnreachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_unreachable"]]


class ImplicitlyOrExplicitlyUnreachableParam(TypedDict, total=False):
    reachable_status: Required[Literal["implicitly_or_explicitly_unreachable"]]


class ProfilePermissionsConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-permissions"]]
    permission: Required[
        ExplicitlyReachableParam
        | ImplicitlyReachableParam
        | ImplicitlyOrExplicitlyReachableParam
        | ExplicitlyUnreachableParam
        | ImplicitlyUnreachableParam
        | ImplicitlyOrExplicitlyUnreachableParam
    ]
    channel: Required[
        Literal[
            "email_click_tracking",
            "email_open_tracking",
            "whatsapp_marketing",
            "whatsapp_transactional",
        ]
    ]


class InTheLastBaseRelativeDateFilterParam(TypedDict, total=False):
    type: Required[Literal["date"]]
    operator: Required[Literal["in-the-last"]]
    unit: Required[Literal["day", "hour", "week"]]
    quantity: Required[int]


class ProfileHasNotReceivedEmailMessageConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-not-sent-email"]]
    timeframe_filter: Required[
        AlltimeDateFilterParam | InTheLastBaseRelativeDateFilterParam
    ]


class ProfileHasNotReceivedSmsMessageConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-not-sent-sms"]]
    timeframe_filter: Required[
        AlltimeDateFilterParam | InTheLastBaseRelativeDateFilterParam
    ]


class ProfileHasNotReceivedPushMessageConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-not-sent-push"]]
    timeframe_filter: Required[
        AlltimeDateFilterParam | InTheLastBaseRelativeDateFilterParam
    ]


class ProfileNotInFlowConditionParam(TypedDict, total=False):
    type: Required[Literal["profile-not-in-flow"]]
    timeframe_filter: Required[
        AlltimeDateFilterParam | InTheLastBaseRelativeDateFilterParam
    ]


class FlowDefinitionProfileFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
            | ProfileNotInFlowConditionParam
        ]
    ]


class FlowDefinitionProfileFilterParam(TypedDict, total=False):
    """Filters for users entering the flow. These filters are used on every action in the flow."""

    condition_groups: Required[
        Sequence[FlowDefinitionProfileFilterConditionGroupsParam]
    ]


class BooleanBranchLinksParam(TypedDict, total=False):
    next_if_true: str | None
    next_if_false: str | None


class ActionOutputConditionParam(TypedDict, total=False):
    type: Literal["action-output"]
    output_config_id: Required[int]
    field: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class ActionOutputSplitActionDataActionOutputFilterConditionGroupsParam(
    TypedDict, total=False
):
    conditions: Required[Sequence[ActionOutputConditionParam]]


class ActionOutputSplitActionDataActionOutputFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[ActionOutputSplitActionDataActionOutputFilterConditionGroupsParam]
    ]


class ActionOutputSplitActionDataParam(TypedDict, total=False):
    action_output_filter: Required[
        ActionOutputSplitActionDataActionOutputFilterParam | None
    ]


class ActionOutputSplitActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["action-output-split"]]
    links: BooleanBranchLinksParam | None
    data: ActionOutputSplitActionDataParam | None


class LinkParam(TypedDict, total=False):
    next: str | None


class BackInStockDelayActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["back-in-stock-delay"]]
    links: LinkParam | None


class ConditionalBranchActionDataProfileFilterConditionGroupsParam(
    TypedDict, total=False
):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
        ]
    ]


class ConditionalBranchActionDataProfileFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[ConditionalBranchActionDataProfileFilterConditionGroupsParam]
    ]


class ConditionalBranchActionDataParam(TypedDict, total=False):
    profile_filter: Required[ConditionalBranchActionDataProfileFilterParam | None]


class ConditionalBranchActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["conditional-split"]]
    links: BooleanBranchLinksParam | None
    data: ConditionalBranchActionDataParam | None


class IncrementParam(TypedDict, total=False):
    badge_config: Required[Literal["increment_one"]]


class StaticCountParam(TypedDict, total=False):
    badge_config: Required[Literal["set_count"]]
    value: Required[str]


class PropertyParam(TypedDict, total=False):
    badge_config: Required[Literal["set_property"]]
    set_from_property: Required[str]


class FlowPushNotificationAdditionalFiltersConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
        ]
    ]


class FlowPushNotificationAdditionalFiltersParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[FlowPushNotificationAdditionalFiltersConditionGroupsParam]
    ]


class PushActionButtonV2Param(TypedDict, total=False):
    label: Required[str]
    action_type: Required[Literal["deep_link", "dismiss", "open_app", "open_url"]]
    position: int | None
    url: str | None
    icon: str | None
    custom_action_id: str | None
    ios_deep_link: str | None
    android_deep_link: str | None


class PushCarouselCardV2Param(TypedDict, total=False):
    image_asset_id: Required[str]
    action_type: Required[Literal["deep_link", "dismiss", "open_app", "open_url"]]
    title: str | None
    description: str | None
    url: str | None
    ios_deep_link: str | None
    android_deep_link: str | None


class FlowPushNotificationParam(TypedDict, total=False):
    title: str | None
    body: Required[str]
    sound: bool
    badge: bool
    badge_options: IncrementParam | StaticCountParam | PropertyParam
    image_id: str | None
    dynamic_image: str | None
    video_asset_id: str | None
    on_open: Literal["home", "link", "open_url"]
    ios_link: str | None
    android_link: str | None
    web_url: str | None
    push_type: Literal["silent", "standard"] | None
    content_available: bool
    send_to_inbox: bool
    inbox_ttl_seconds: int | None
    mutable_content: bool
    push_platform_target: int
    send_to_primary: bool
    add_tracking_params: bool
    kv_pairs: Mapping[str, Any] | None
    conversion_metric_id: str | None
    smart_sending_enabled: bool
    additional_filters: FlowPushNotificationAdditionalFiltersParam | None
    action_buttons: Sequence[PushActionButtonV2Param] | None
    carousel_cards: Sequence[PushCarouselCardV2Param] | None
    fallback_title: str | None
    fallback_body: str | None
    name: str | None
    id: str | None


class SendPushNotificationActionDataParam(TypedDict, total=False):
    message: FlowPushNotificationParam | None
    status: Literal["disabled", "draft", "live", "manual"]


class SendPushNotificationActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["send-mobile-push"]]
    links: LinkParam | None
    data: SendPushNotificationActionDataParam | None


class FlowWhatsAppAdditionalFiltersConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
        ]
    ]


class FlowWhatsAppAdditionalFiltersParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[FlowWhatsAppAdditionalFiltersConditionGroupsParam]
    ]


class FlowWhatsAppParam(TypedDict, total=False):
    id: str | None
    name: str | None
    vendor_id: str | None
    smart_sending_enabled: bool
    transactional: bool
    add_tracking_params: bool
    additional_filters: FlowWhatsAppAdditionalFiltersParam | None
    automation_id: str | None
    expiry_hours: int | None


class SendWhatsAppActionDataParam(TypedDict, total=False):
    message: FlowWhatsAppParam | None
    status: Literal["disabled", "draft", "live", "manual"]


class SendWhatsAppActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["send-whatsapp"]]
    links: LinkParam | None
    data: SendWhatsAppActionDataParam | None


class ContentExperimentActionDataCurrentExperimentParam(TypedDict, total=False):
    id: str | None
    name: str | None
    variations: Required[
        Sequence[SendPushNotificationActionParam | SendWhatsAppActionParam]
    ]
    allocations: Mapping[str, Any] | None
    started: str | datetime | None
    winner_metric: Literal["click-rate", "open-rate"] | None


class ContentExperimentActionDataParam(TypedDict, total=False):
    status: Literal["disabled", "draft", "live", "manual"]
    experiment_status: Literal["completed", "draft", "live"] | None
    main_action: Required[SendPushNotificationActionParam | SendWhatsAppActionParam]
    current_experiment: ContentExperimentActionDataCurrentExperimentParam | None


class ContentExperimentActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["content-experiment"]]
    links: LinkParam | None
    data: Required[ContentExperimentActionDataParam]


class UtmParamParam(TypedDict, total=False):
    param: Required[str]
    value: Required[str]


class FlowEmailAdditionalFiltersConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
        ]
    ]


class FlowEmailAdditionalFiltersParam(TypedDict, total=False):
    condition_groups: Required[Sequence[FlowEmailAdditionalFiltersConditionGroupsParam]]


class FlowEmailParam(TypedDict, total=False):
    from_email: str | None
    from_label: str | None
    reply_to_email: str | None
    cc_email: str | None
    bcc_email: str | None
    subject_line: str | None
    preview_text: str | None
    template_id: str | None
    smart_sending_enabled: bool
    transactional: bool
    add_tracking_params: bool
    custom_tracking_params: Sequence[UtmParamParam] | None
    additional_filters: FlowEmailAdditionalFiltersParam | None
    name: str | None
    id: str | None


class SendEmailActionDataParam(TypedDict, total=False):
    message: FlowEmailParam | None
    status: Literal["disabled", "draft", "live", "manual"]


class SendEmailActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["send-email"]]
    links: LinkParam | None
    data: SendEmailActionDataParam | None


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


class FlowSmsAdditionalFiltersConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
        ]
    ]


class FlowSmsAdditionalFiltersParam(TypedDict, total=False):
    condition_groups: Required[Sequence[FlowSmsAdditionalFiltersConditionGroupsParam]]


class FlowSmsParam(TypedDict, total=False):
    body: Required[str]
    image_id: str | None
    dynamic_image: str | None
    message_hierarchy: (
        Sequence[MessageHierarchyRcsItemParam | MessageHierarchySmsItemParam] | None
    )
    shorten_links: bool
    include_contact_card: bool
    add_org_prefix: bool
    add_info_link: bool
    add_opt_out_language: bool
    smart_sending_enabled: bool
    sms_quiet_hours_enabled: bool
    transactional: bool
    add_tracking_params: bool
    custom_tracking_params: Sequence[UtmParamParam] | None
    template_id: str | None
    additional_filters: FlowSmsAdditionalFiltersParam | None
    automation_id: str | None
    expiry_hours: int | None
    name: str | None
    id: str | None


class SendSmsActionDataParam(TypedDict, total=False):
    message: FlowSmsParam | None
    status: Literal["disabled", "draft", "live", "manual"]


class SendSmsActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["send-sms"]]
    links: LinkParam | None
    data: SendSmsActionDataParam | None


class FlowWebhookParam(TypedDict, total=False):
    url: Required[str | None]
    headers: Mapping[str, Any] | None
    body: str | None
    name: str | None
    id: str | None


class SendWebhookActionDataParam(TypedDict, total=False):
    message: Required[FlowWebhookParam]
    status: Literal["disabled", "draft", "live", "manual"]


class SendWebhookActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["send-webhook"]]
    links: LinkParam | None
    data: SendWebhookActionDataParam | None


class FlowInternalAlertParam(TypedDict, total=False):
    from_email: Required[str | None]
    from_label: Required[str | None]
    to_emails: Required[list[str] | tuple[str, ...]]
    subject_line: Required[str | None]
    template_id: str | None
    name: str | None
    id: str | None


class SendInternalAlertActionDataParam(TypedDict, total=False):
    message: Required[FlowInternalAlertParam]
    status: Literal["disabled", "draft", "live", "manual"]


class SendInternalAlertActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["send-internal-alert"]]
    links: LinkParam | None
    data: SendInternalAlertActionDataParam | None


class TimeDelayActionDataParam(TypedDict, total=False):
    unit: Literal["days", "hours", "minutes"]
    value: Required[int]
    secondary_value: int | None
    timezone: Literal[
        "Africa/Abidjan",
        "Africa/Accra",
        "Africa/Addis_Ababa",
        "Africa/Algiers",
        "Africa/Asmara",
        "Africa/Bamako",
        "Africa/Bangui",
        "Africa/Banjul",
        "Africa/Bissau",
        "Africa/Blantyre",
        "Africa/Brazzaville",
        "Africa/Bujumbura",
        "Africa/Cairo",
        "Africa/Casablanca",
        "Africa/Ceuta",
        "Africa/Conakry",
        "Africa/Dakar",
        "Africa/Dar_es_Salaam",
        "Africa/Djibouti",
        "Africa/Douala",
        "Africa/El_Aaiun",
        "Africa/Freetown",
        "Africa/Gaborone",
        "Africa/Harare",
        "Africa/Johannesburg",
        "Africa/Juba",
        "Africa/Kampala",
        "Africa/Khartoum",
        "Africa/Kigali",
        "Africa/Kinshasa",
        "Africa/Lagos",
        "Africa/Libreville",
        "Africa/Lome",
        "Africa/Luanda",
        "Africa/Lubumbashi",
        "Africa/Lusaka",
        "Africa/Malabo",
        "Africa/Maputo",
        "Africa/Maseru",
        "Africa/Mbabane",
        "Africa/Mogadishu",
        "Africa/Monrovia",
        "Africa/Nairobi",
        "Africa/Ndjamena",
        "Africa/Niamey",
        "Africa/Nouakchott",
        "Africa/Ouagadougou",
        "Africa/Porto-Novo",
        "Africa/Sao_Tome",
        "Africa/Tripoli",
        "Africa/Tunis",
        "Africa/Windhoek",
        "America/Adak",
        "America/Anchorage",
        "America/Anguilla",
        "America/Antigua",
        "America/Araguaina",
        "America/Argentina/Buenos_Aires",
        "America/Argentina/Catamarca",
        "America/Argentina/Cordoba",
        "America/Argentina/Jujuy",
        "America/Argentina/La_Rioja",
        "America/Argentina/Mendoza",
        "America/Argentina/Rio_Gallegos",
        "America/Argentina/Salta",
        "America/Argentina/San_Juan",
        "America/Argentina/San_Luis",
        "America/Argentina/Tucuman",
        "America/Argentina/Ushuaia",
        "America/Aruba",
        "America/Asuncion",
        "America/Atikokan",
        "America/Bahia",
        "America/Bahia_Banderas",
        "America/Barbados",
        "America/Belem",
        "America/Belize",
        "America/Blanc-Sablon",
        "America/Boa_Vista",
        "America/Bogota",
        "America/Boise",
        "America/Cambridge_Bay",
        "America/Campo_Grande",
        "America/Cancun",
        "America/Caracas",
        "America/Cayenne",
        "America/Cayman",
        "America/Chicago",
        "America/Chihuahua",
        "America/Ciudad_Juarez",
        "America/Costa_Rica",
        "America/Coyhaique",
        "America/Creston",
        "America/Cuiaba",
        "America/Curacao",
        "America/Danmarkshavn",
        "America/Dawson",
        "America/Dawson_Creek",
        "America/Denver",
        "America/Detroit",
        "America/Dominica",
        "America/Edmonton",
        "America/Eirunepe",
        "America/El_Salvador",
        "America/Fort_Nelson",
        "America/Fortaleza",
        "America/Glace_Bay",
        "America/Goose_Bay",
        "America/Grand_Turk",
        "America/Grenada",
        "America/Guadeloupe",
        "America/Guatemala",
        "America/Guayaquil",
        "America/Guyana",
        "America/Halifax",
        "America/Havana",
        "America/Hermosillo",
        "America/Indiana/Indianapolis",
        "America/Indiana/Knox",
        "America/Indiana/Marengo",
        "America/Indiana/Petersburg",
        "America/Indiana/Tell_City",
        "America/Indiana/Vevay",
        "America/Indiana/Vincennes",
        "America/Indiana/Winamac",
        "America/Inuvik",
        "America/Iqaluit",
        "America/Jamaica",
        "America/Juneau",
        "America/Kentucky/Louisville",
        "America/Kentucky/Monticello",
        "America/Kralendijk",
        "America/La_Paz",
        "America/Lima",
        "America/Los_Angeles",
        "America/Lower_Princes",
        "America/Maceio",
        "America/Managua",
        "America/Manaus",
        "America/Marigot",
        "America/Martinique",
        "America/Matamoros",
        "America/Mazatlan",
        "America/Menominee",
        "America/Merida",
        "America/Metlakatla",
        "America/Mexico_City",
        "America/Miquelon",
        "America/Moncton",
        "America/Monterrey",
        "America/Montevideo",
        "America/Montserrat",
        "America/Nassau",
        "America/New_York",
        "America/Nome",
        "America/Noronha",
        "America/North_Dakota/Beulah",
        "America/North_Dakota/Center",
        "America/North_Dakota/New_Salem",
        "America/Nuuk",
        "America/Ojinaga",
        "America/Panama",
        "America/Paramaribo",
        "America/Phoenix",
        "America/Port-au-Prince",
        "America/Port_of_Spain",
        "America/Porto_Velho",
        "America/Puerto_Rico",
        "America/Punta_Arenas",
        "America/Rankin_Inlet",
        "America/Recife",
        "America/Regina",
        "America/Resolute",
        "America/Rio_Branco",
        "America/Santarem",
        "America/Santiago",
        "America/Santo_Domingo",
        "America/Sao_Paulo",
        "America/Scoresbysund",
        "America/Sitka",
        "America/St_Barthelemy",
        "America/St_Johns",
        "America/St_Kitts",
        "America/St_Lucia",
        "America/St_Thomas",
        "America/St_Vincent",
        "America/Swift_Current",
        "America/Tegucigalpa",
        "America/Thule",
        "America/Tijuana",
        "America/Toronto",
        "America/Tortola",
        "America/Vancouver",
        "America/Whitehorse",
        "America/Winnipeg",
        "America/Yakutat",
        "Antarctica/Casey",
        "Antarctica/Davis",
        "Antarctica/DumontDUrville",
        "Antarctica/Macquarie",
        "Antarctica/Mawson",
        "Antarctica/McMurdo",
        "Antarctica/Palmer",
        "Antarctica/Rothera",
        "Antarctica/Syowa",
        "Antarctica/Troll",
        "Antarctica/Vostok",
        "Arctic/Longyearbyen",
        "Asia/Aden",
        "Asia/Almaty",
        "Asia/Amman",
        "Asia/Anadyr",
        "Asia/Aqtau",
        "Asia/Aqtobe",
        "Asia/Ashgabat",
        "Asia/Atyrau",
        "Asia/Baghdad",
        "Asia/Bahrain",
        "Asia/Baku",
        "Asia/Bangkok",
        "Asia/Barnaul",
        "Asia/Beirut",
        "Asia/Bishkek",
        "Asia/Brunei",
        "Asia/Chita",
        "Asia/Colombo",
        "Asia/Damascus",
        "Asia/Dhaka",
        "Asia/Dili",
        "Asia/Dubai",
        "Asia/Dushanbe",
        "Asia/Famagusta",
        "Asia/Gaza",
        "Asia/Hebron",
        "Asia/Ho_Chi_Minh",
        "Asia/Hong_Kong",
        "Asia/Hovd",
        "Asia/Irkutsk",
        "Asia/Jakarta",
        "Asia/Jayapura",
        "Asia/Jerusalem",
        "Asia/Kabul",
        "Asia/Kamchatka",
        "Asia/Karachi",
        "Asia/Kathmandu",
        "Asia/Khandyga",
        "Asia/Kolkata",
        "Asia/Krasnoyarsk",
        "Asia/Kuala_Lumpur",
        "Asia/Kuching",
        "Asia/Kuwait",
        "Asia/Macau",
        "Asia/Magadan",
        "Asia/Makassar",
        "Asia/Manila",
        "Asia/Muscat",
        "Asia/Nicosia",
        "Asia/Novokuznetsk",
        "Asia/Novosibirsk",
        "Asia/Omsk",
        "Asia/Oral",
        "Asia/Phnom_Penh",
        "Asia/Pontianak",
        "Asia/Pyongyang",
        "Asia/Qatar",
        "Asia/Qostanay",
        "Asia/Qyzylorda",
        "Asia/Riyadh",
        "Asia/Sakhalin",
        "Asia/Samarkand",
        "Asia/Seoul",
        "Asia/Shanghai",
        "Asia/Singapore",
        "Asia/Srednekolymsk",
        "Asia/Taipei",
        "Asia/Tashkent",
        "Asia/Tbilisi",
        "Asia/Tehran",
        "Asia/Thimphu",
        "Asia/Tokyo",
        "Asia/Tomsk",
        "Asia/Ulaanbaatar",
        "Asia/Urumqi",
        "Asia/Ust-Nera",
        "Asia/Vientiane",
        "Asia/Vladivostok",
        "Asia/Yakutsk",
        "Asia/Yangon",
        "Asia/Yekaterinburg",
        "Asia/Yerevan",
        "Atlantic/Azores",
        "Atlantic/Bermuda",
        "Atlantic/Canary",
        "Atlantic/Cape_Verde",
        "Atlantic/Faroe",
        "Atlantic/Madeira",
        "Atlantic/Reykjavik",
        "Atlantic/South_Georgia",
        "Atlantic/St_Helena",
        "Atlantic/Stanley",
        "Australia/Adelaide",
        "Australia/Brisbane",
        "Australia/Broken_Hill",
        "Australia/Darwin",
        "Australia/Eucla",
        "Australia/Hobart",
        "Australia/Lindeman",
        "Australia/Lord_Howe",
        "Australia/Melbourne",
        "Australia/Perth",
        "Australia/Sydney",
        "Canada/Atlantic",
        "Canada/Central",
        "Canada/Eastern",
        "Canada/Mountain",
        "Canada/Newfoundland",
        "Canada/Pacific",
        "Europe/Amsterdam",
        "Europe/Andorra",
        "Europe/Astrakhan",
        "Europe/Athens",
        "Europe/Belgrade",
        "Europe/Berlin",
        "Europe/Bratislava",
        "Europe/Brussels",
        "Europe/Bucharest",
        "Europe/Budapest",
        "Europe/Busingen",
        "Europe/Chisinau",
        "Europe/Copenhagen",
        "Europe/Dublin",
        "Europe/Gibraltar",
        "Europe/Guernsey",
        "Europe/Helsinki",
        "Europe/Isle_of_Man",
        "Europe/Istanbul",
        "Europe/Jersey",
        "Europe/Kaliningrad",
        "Europe/Kirov",
        "Europe/Kyiv",
        "Europe/Lisbon",
        "Europe/Ljubljana",
        "Europe/London",
        "Europe/Luxembourg",
        "Europe/Madrid",
        "Europe/Malta",
        "Europe/Mariehamn",
        "Europe/Minsk",
        "Europe/Monaco",
        "Europe/Moscow",
        "Europe/Oslo",
        "Europe/Paris",
        "Europe/Podgorica",
        "Europe/Prague",
        "Europe/Riga",
        "Europe/Rome",
        "Europe/Samara",
        "Europe/San_Marino",
        "Europe/Sarajevo",
        "Europe/Saratov",
        "Europe/Simferopol",
        "Europe/Skopje",
        "Europe/Sofia",
        "Europe/Stockholm",
        "Europe/Tallinn",
        "Europe/Tirane",
        "Europe/Ulyanovsk",
        "Europe/Vaduz",
        "Europe/Vatican",
        "Europe/Vienna",
        "Europe/Vilnius",
        "Europe/Volgograd",
        "Europe/Warsaw",
        "Europe/Zagreb",
        "Europe/Zurich",
        "GMT",
        "Indian/Antananarivo",
        "Indian/Chagos",
        "Indian/Christmas",
        "Indian/Cocos",
        "Indian/Comoro",
        "Indian/Kerguelen",
        "Indian/Mahe",
        "Indian/Maldives",
        "Indian/Mauritius",
        "Indian/Mayotte",
        "Indian/Reunion",
        "Pacific/Apia",
        "Pacific/Auckland",
        "Pacific/Bougainville",
        "Pacific/Chatham",
        "Pacific/Chuuk",
        "Pacific/Easter",
        "Pacific/Efate",
        "Pacific/Fakaofo",
        "Pacific/Fiji",
        "Pacific/Funafuti",
        "Pacific/Galapagos",
        "Pacific/Gambier",
        "Pacific/Guadalcanal",
        "Pacific/Guam",
        "Pacific/Honolulu",
        "Pacific/Kanton",
        "Pacific/Kiritimati",
        "Pacific/Kosrae",
        "Pacific/Kwajalein",
        "Pacific/Majuro",
        "Pacific/Marquesas",
        "Pacific/Midway",
        "Pacific/Nauru",
        "Pacific/Niue",
        "Pacific/Norfolk",
        "Pacific/Noumea",
        "Pacific/Pago_Pago",
        "Pacific/Palau",
        "Pacific/Pitcairn",
        "Pacific/Pohnpei",
        "Pacific/Port_Moresby",
        "Pacific/Rarotonga",
        "Pacific/Saipan",
        "Pacific/Tahiti",
        "Pacific/Tarawa",
        "Pacific/Tongatapu",
        "Pacific/Wake",
        "Pacific/Wallis",
        "US/Alaska",
        "US/Arizona",
        "US/Central",
        "US/Eastern",
        "US/Hawaii",
        "US/Mountain",
        "US/Pacific",
        "UTC",
        "profile",
    ]
    delay_until_time: str | None
    delay_until_weekdays: (
        Sequence[
            Literal[
                "friday",
                "monday",
                "saturday",
                "sunday",
                "thursday",
                "tuesday",
                "wednesday",
            ]
        ]
        | None
    )


class TimeDelayActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["time-delay"]]
    links: LinkParam | None
    data: Required[TimeDelayActionDataParam]


class CustomObjectPropertyConditionParam(TypedDict, total=False):
    type: Required[Literal["custom-object-property"]]
    custom_object_label: Required[str]
    field: Required[str]
    filter: Required[
        StringOperatorStringFilterParam
        | StringArrayOperatorStringArrayFilterParam
        | NumericOperatorNumericFilterParam
        | NumericRangeFilterParam
        | BooleanFilterParam
        | StaticDateFilterParam
        | StaticDateRangeFilterParam
        | RelativeDateOperatorBaseRelativeDateFilterParam
        | RelativeAnniversaryDateFilterParam
        | RelativeDateRangeFilterParam
        | CalendarDateFilterParam
        | AnniversaryDateFilterParam
        | ListContainsOperatorListContainsFilterParam
        | ListLengthFilterParam
        | ExistenceOperatorExistenceFilterParam
    ]


class TriggerBranchActionDataTriggerFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            MetricPropertyConditionParam
            | CustomObjectTriggerConditionParam
            | CustomObjectPropertyConditionParam
            | PriceDropConditionParam
            | LowInventoryConditionParam
        ]
    ]


class TriggerBranchActionDataTriggerFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[TriggerBranchActionDataTriggerFilterConditionGroupsParam]
    ]


class TriggerBranchActionDataParam(TypedDict, total=False):
    trigger_filter: Required[TriggerBranchActionDataTriggerFilterParam | None]
    trigger_id: Required[str]
    trigger_type: Required[
        Literal[
            "date",
            "list",
            "low-inventory",
            "metric",
            "price-drop",
            "scheduled",
            "segment",
        ]
    ]
    trigger_subtype: (
        Literal[
            "custom-object", "legacy-custom-object", "profile-property", "profile-trait"
        ]
        | None
    )


class TriggerBranchActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["trigger-split"]]
    links: BooleanBranchLinksParam | None
    data: TriggerBranchActionDataParam | None


class ProfileOperationUpdateOrCreateStringParam(TypedDict, total=False):
    operator: Required[Literal["create", "update"]]
    property_type: Required[Literal["string"]]
    property_key: Required[str]
    property_value: Required[str]


class ProfileOperationUpdateOrCreateBooleanParam(TypedDict, total=False):
    operator: Required[Literal["create", "update"]]
    property_type: Required[Literal["boolean"]]
    property_key: Required[str]
    property_value: Required[bool]


class ProfileOperationUpdateOrCreateNumericParam(TypedDict, total=False):
    operator: Required[Literal["create", "update"]]
    property_type: Required[Literal["numeric"]]
    property_key: Required[str]
    property_value: Required[int | float]


class ProfileOperationUpdateOrCreateDateParam(TypedDict, total=False):
    operator: Required[Literal["create", "update"]]
    property_type: Required[Literal["date"]]
    property_key: Required[str]
    property_value: Required[str | date | Literal["today"]]


class ProfileOperationUpdateOrCreateListParam(TypedDict, total=False):
    operator: Required[Literal["create", "update"]]
    property_type: Required[Literal["list"]]
    property_operation: Literal["add", "remove"] | None
    property_key: Required[str]
    property_value: Required[str]


class ProfileOperationDeleteParam(TypedDict, total=False):
    operator: Required[Literal["delete"]]
    property_key: Required[str]


class UpdateProfileActionDataParam(TypedDict, total=False):
    profile_operations: Required[
        Sequence[
            ProfileOperationUpdateOrCreateStringParam
            | ProfileOperationUpdateOrCreateBooleanParam
            | ProfileOperationUpdateOrCreateNumericParam
            | ProfileOperationUpdateOrCreateDateParam
            | ProfileOperationUpdateOrCreateListParam
            | ProfileOperationDeleteParam
        ]
    ]
    status: Literal["disabled", "draft", "live", "manual"]


class UpdateProfileActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["update-profile"]]
    links: LinkParam | None
    data: UpdateProfileActionDataParam | None


class TargetDateActionDataParam(TypedDict, total=False):
    timezone: Literal[
        "Africa/Abidjan",
        "Africa/Accra",
        "Africa/Addis_Ababa",
        "Africa/Algiers",
        "Africa/Asmara",
        "Africa/Bamako",
        "Africa/Bangui",
        "Africa/Banjul",
        "Africa/Bissau",
        "Africa/Blantyre",
        "Africa/Brazzaville",
        "Africa/Bujumbura",
        "Africa/Cairo",
        "Africa/Casablanca",
        "Africa/Ceuta",
        "Africa/Conakry",
        "Africa/Dakar",
        "Africa/Dar_es_Salaam",
        "Africa/Djibouti",
        "Africa/Douala",
        "Africa/El_Aaiun",
        "Africa/Freetown",
        "Africa/Gaborone",
        "Africa/Harare",
        "Africa/Johannesburg",
        "Africa/Juba",
        "Africa/Kampala",
        "Africa/Khartoum",
        "Africa/Kigali",
        "Africa/Kinshasa",
        "Africa/Lagos",
        "Africa/Libreville",
        "Africa/Lome",
        "Africa/Luanda",
        "Africa/Lubumbashi",
        "Africa/Lusaka",
        "Africa/Malabo",
        "Africa/Maputo",
        "Africa/Maseru",
        "Africa/Mbabane",
        "Africa/Mogadishu",
        "Africa/Monrovia",
        "Africa/Nairobi",
        "Africa/Ndjamena",
        "Africa/Niamey",
        "Africa/Nouakchott",
        "Africa/Ouagadougou",
        "Africa/Porto-Novo",
        "Africa/Sao_Tome",
        "Africa/Tripoli",
        "Africa/Tunis",
        "Africa/Windhoek",
        "America/Adak",
        "America/Anchorage",
        "America/Anguilla",
        "America/Antigua",
        "America/Araguaina",
        "America/Argentina/Buenos_Aires",
        "America/Argentina/Catamarca",
        "America/Argentina/Cordoba",
        "America/Argentina/Jujuy",
        "America/Argentina/La_Rioja",
        "America/Argentina/Mendoza",
        "America/Argentina/Rio_Gallegos",
        "America/Argentina/Salta",
        "America/Argentina/San_Juan",
        "America/Argentina/San_Luis",
        "America/Argentina/Tucuman",
        "America/Argentina/Ushuaia",
        "America/Aruba",
        "America/Asuncion",
        "America/Atikokan",
        "America/Bahia",
        "America/Bahia_Banderas",
        "America/Barbados",
        "America/Belem",
        "America/Belize",
        "America/Blanc-Sablon",
        "America/Boa_Vista",
        "America/Bogota",
        "America/Boise",
        "America/Cambridge_Bay",
        "America/Campo_Grande",
        "America/Cancun",
        "America/Caracas",
        "America/Cayenne",
        "America/Cayman",
        "America/Chicago",
        "America/Chihuahua",
        "America/Ciudad_Juarez",
        "America/Costa_Rica",
        "America/Coyhaique",
        "America/Creston",
        "America/Cuiaba",
        "America/Curacao",
        "America/Danmarkshavn",
        "America/Dawson",
        "America/Dawson_Creek",
        "America/Denver",
        "America/Detroit",
        "America/Dominica",
        "America/Edmonton",
        "America/Eirunepe",
        "America/El_Salvador",
        "America/Fort_Nelson",
        "America/Fortaleza",
        "America/Glace_Bay",
        "America/Goose_Bay",
        "America/Grand_Turk",
        "America/Grenada",
        "America/Guadeloupe",
        "America/Guatemala",
        "America/Guayaquil",
        "America/Guyana",
        "America/Halifax",
        "America/Havana",
        "America/Hermosillo",
        "America/Indiana/Indianapolis",
        "America/Indiana/Knox",
        "America/Indiana/Marengo",
        "America/Indiana/Petersburg",
        "America/Indiana/Tell_City",
        "America/Indiana/Vevay",
        "America/Indiana/Vincennes",
        "America/Indiana/Winamac",
        "America/Inuvik",
        "America/Iqaluit",
        "America/Jamaica",
        "America/Juneau",
        "America/Kentucky/Louisville",
        "America/Kentucky/Monticello",
        "America/Kralendijk",
        "America/La_Paz",
        "America/Lima",
        "America/Los_Angeles",
        "America/Lower_Princes",
        "America/Maceio",
        "America/Managua",
        "America/Manaus",
        "America/Marigot",
        "America/Martinique",
        "America/Matamoros",
        "America/Mazatlan",
        "America/Menominee",
        "America/Merida",
        "America/Metlakatla",
        "America/Mexico_City",
        "America/Miquelon",
        "America/Moncton",
        "America/Monterrey",
        "America/Montevideo",
        "America/Montserrat",
        "America/Nassau",
        "America/New_York",
        "America/Nome",
        "America/Noronha",
        "America/North_Dakota/Beulah",
        "America/North_Dakota/Center",
        "America/North_Dakota/New_Salem",
        "America/Nuuk",
        "America/Ojinaga",
        "America/Panama",
        "America/Paramaribo",
        "America/Phoenix",
        "America/Port-au-Prince",
        "America/Port_of_Spain",
        "America/Porto_Velho",
        "America/Puerto_Rico",
        "America/Punta_Arenas",
        "America/Rankin_Inlet",
        "America/Recife",
        "America/Regina",
        "America/Resolute",
        "America/Rio_Branco",
        "America/Santarem",
        "America/Santiago",
        "America/Santo_Domingo",
        "America/Sao_Paulo",
        "America/Scoresbysund",
        "America/Sitka",
        "America/St_Barthelemy",
        "America/St_Johns",
        "America/St_Kitts",
        "America/St_Lucia",
        "America/St_Thomas",
        "America/St_Vincent",
        "America/Swift_Current",
        "America/Tegucigalpa",
        "America/Thule",
        "America/Tijuana",
        "America/Toronto",
        "America/Tortola",
        "America/Vancouver",
        "America/Whitehorse",
        "America/Winnipeg",
        "America/Yakutat",
        "Antarctica/Casey",
        "Antarctica/Davis",
        "Antarctica/DumontDUrville",
        "Antarctica/Macquarie",
        "Antarctica/Mawson",
        "Antarctica/McMurdo",
        "Antarctica/Palmer",
        "Antarctica/Rothera",
        "Antarctica/Syowa",
        "Antarctica/Troll",
        "Antarctica/Vostok",
        "Arctic/Longyearbyen",
        "Asia/Aden",
        "Asia/Almaty",
        "Asia/Amman",
        "Asia/Anadyr",
        "Asia/Aqtau",
        "Asia/Aqtobe",
        "Asia/Ashgabat",
        "Asia/Atyrau",
        "Asia/Baghdad",
        "Asia/Bahrain",
        "Asia/Baku",
        "Asia/Bangkok",
        "Asia/Barnaul",
        "Asia/Beirut",
        "Asia/Bishkek",
        "Asia/Brunei",
        "Asia/Chita",
        "Asia/Colombo",
        "Asia/Damascus",
        "Asia/Dhaka",
        "Asia/Dili",
        "Asia/Dubai",
        "Asia/Dushanbe",
        "Asia/Famagusta",
        "Asia/Gaza",
        "Asia/Hebron",
        "Asia/Ho_Chi_Minh",
        "Asia/Hong_Kong",
        "Asia/Hovd",
        "Asia/Irkutsk",
        "Asia/Jakarta",
        "Asia/Jayapura",
        "Asia/Jerusalem",
        "Asia/Kabul",
        "Asia/Kamchatka",
        "Asia/Karachi",
        "Asia/Kathmandu",
        "Asia/Khandyga",
        "Asia/Kolkata",
        "Asia/Krasnoyarsk",
        "Asia/Kuala_Lumpur",
        "Asia/Kuching",
        "Asia/Kuwait",
        "Asia/Macau",
        "Asia/Magadan",
        "Asia/Makassar",
        "Asia/Manila",
        "Asia/Muscat",
        "Asia/Nicosia",
        "Asia/Novokuznetsk",
        "Asia/Novosibirsk",
        "Asia/Omsk",
        "Asia/Oral",
        "Asia/Phnom_Penh",
        "Asia/Pontianak",
        "Asia/Pyongyang",
        "Asia/Qatar",
        "Asia/Qostanay",
        "Asia/Qyzylorda",
        "Asia/Riyadh",
        "Asia/Sakhalin",
        "Asia/Samarkand",
        "Asia/Seoul",
        "Asia/Shanghai",
        "Asia/Singapore",
        "Asia/Srednekolymsk",
        "Asia/Taipei",
        "Asia/Tashkent",
        "Asia/Tbilisi",
        "Asia/Tehran",
        "Asia/Thimphu",
        "Asia/Tokyo",
        "Asia/Tomsk",
        "Asia/Ulaanbaatar",
        "Asia/Urumqi",
        "Asia/Ust-Nera",
        "Asia/Vientiane",
        "Asia/Vladivostok",
        "Asia/Yakutsk",
        "Asia/Yangon",
        "Asia/Yekaterinburg",
        "Asia/Yerevan",
        "Atlantic/Azores",
        "Atlantic/Bermuda",
        "Atlantic/Canary",
        "Atlantic/Cape_Verde",
        "Atlantic/Faroe",
        "Atlantic/Madeira",
        "Atlantic/Reykjavik",
        "Atlantic/South_Georgia",
        "Atlantic/St_Helena",
        "Atlantic/Stanley",
        "Australia/Adelaide",
        "Australia/Brisbane",
        "Australia/Broken_Hill",
        "Australia/Darwin",
        "Australia/Eucla",
        "Australia/Hobart",
        "Australia/Lindeman",
        "Australia/Lord_Howe",
        "Australia/Melbourne",
        "Australia/Perth",
        "Australia/Sydney",
        "Canada/Atlantic",
        "Canada/Central",
        "Canada/Eastern",
        "Canada/Mountain",
        "Canada/Newfoundland",
        "Canada/Pacific",
        "Europe/Amsterdam",
        "Europe/Andorra",
        "Europe/Astrakhan",
        "Europe/Athens",
        "Europe/Belgrade",
        "Europe/Berlin",
        "Europe/Bratislava",
        "Europe/Brussels",
        "Europe/Bucharest",
        "Europe/Budapest",
        "Europe/Busingen",
        "Europe/Chisinau",
        "Europe/Copenhagen",
        "Europe/Dublin",
        "Europe/Gibraltar",
        "Europe/Guernsey",
        "Europe/Helsinki",
        "Europe/Isle_of_Man",
        "Europe/Istanbul",
        "Europe/Jersey",
        "Europe/Kaliningrad",
        "Europe/Kirov",
        "Europe/Kyiv",
        "Europe/Lisbon",
        "Europe/Ljubljana",
        "Europe/London",
        "Europe/Luxembourg",
        "Europe/Madrid",
        "Europe/Malta",
        "Europe/Mariehamn",
        "Europe/Minsk",
        "Europe/Monaco",
        "Europe/Moscow",
        "Europe/Oslo",
        "Europe/Paris",
        "Europe/Podgorica",
        "Europe/Prague",
        "Europe/Riga",
        "Europe/Rome",
        "Europe/Samara",
        "Europe/San_Marino",
        "Europe/Sarajevo",
        "Europe/Saratov",
        "Europe/Simferopol",
        "Europe/Skopje",
        "Europe/Sofia",
        "Europe/Stockholm",
        "Europe/Tallinn",
        "Europe/Tirane",
        "Europe/Ulyanovsk",
        "Europe/Vaduz",
        "Europe/Vatican",
        "Europe/Vienna",
        "Europe/Vilnius",
        "Europe/Volgograd",
        "Europe/Warsaw",
        "Europe/Zagreb",
        "Europe/Zurich",
        "GMT",
        "Indian/Antananarivo",
        "Indian/Chagos",
        "Indian/Christmas",
        "Indian/Cocos",
        "Indian/Comoro",
        "Indian/Kerguelen",
        "Indian/Mahe",
        "Indian/Maldives",
        "Indian/Mauritius",
        "Indian/Mayotte",
        "Indian/Reunion",
        "Pacific/Apia",
        "Pacific/Auckland",
        "Pacific/Bougainville",
        "Pacific/Chatham",
        "Pacific/Chuuk",
        "Pacific/Easter",
        "Pacific/Efate",
        "Pacific/Fakaofo",
        "Pacific/Fiji",
        "Pacific/Funafuti",
        "Pacific/Galapagos",
        "Pacific/Gambier",
        "Pacific/Guadalcanal",
        "Pacific/Guam",
        "Pacific/Honolulu",
        "Pacific/Kanton",
        "Pacific/Kiritimati",
        "Pacific/Kosrae",
        "Pacific/Kwajalein",
        "Pacific/Majuro",
        "Pacific/Marquesas",
        "Pacific/Midway",
        "Pacific/Nauru",
        "Pacific/Niue",
        "Pacific/Norfolk",
        "Pacific/Noumea",
        "Pacific/Pago_Pago",
        "Pacific/Palau",
        "Pacific/Pitcairn",
        "Pacific/Pohnpei",
        "Pacific/Port_Moresby",
        "Pacific/Rarotonga",
        "Pacific/Saipan",
        "Pacific/Tahiti",
        "Pacific/Tarawa",
        "Pacific/Tongatapu",
        "Pacific/Wake",
        "Pacific/Wallis",
        "US/Alaska",
        "US/Arizona",
        "US/Central",
        "US/Eastern",
        "US/Hawaii",
        "US/Mountain",
        "US/Pacific",
        "UTC",
        "profile",
    ]
    target_time: str
    target_days: (
        Sequence[
            Literal[
                "friday",
                "monday",
                "saturday",
                "sunday",
                "thursday",
                "tuesday",
                "wednesday",
            ]
        ]
        | None
    )


class TargetDateActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["target-date"]]
    links: LinkParam | None
    data: Required[TargetDateActionDataParam]


class CountdownDelayActionDataParam(TypedDict, total=False):
    unit: Literal["days", "months", "weeks"]
    value: int
    timezone: Literal[
        "Africa/Abidjan",
        "Africa/Accra",
        "Africa/Addis_Ababa",
        "Africa/Algiers",
        "Africa/Asmara",
        "Africa/Bamako",
        "Africa/Bangui",
        "Africa/Banjul",
        "Africa/Bissau",
        "Africa/Blantyre",
        "Africa/Brazzaville",
        "Africa/Bujumbura",
        "Africa/Cairo",
        "Africa/Casablanca",
        "Africa/Ceuta",
        "Africa/Conakry",
        "Africa/Dakar",
        "Africa/Dar_es_Salaam",
        "Africa/Djibouti",
        "Africa/Douala",
        "Africa/El_Aaiun",
        "Africa/Freetown",
        "Africa/Gaborone",
        "Africa/Harare",
        "Africa/Johannesburg",
        "Africa/Juba",
        "Africa/Kampala",
        "Africa/Khartoum",
        "Africa/Kigali",
        "Africa/Kinshasa",
        "Africa/Lagos",
        "Africa/Libreville",
        "Africa/Lome",
        "Africa/Luanda",
        "Africa/Lubumbashi",
        "Africa/Lusaka",
        "Africa/Malabo",
        "Africa/Maputo",
        "Africa/Maseru",
        "Africa/Mbabane",
        "Africa/Mogadishu",
        "Africa/Monrovia",
        "Africa/Nairobi",
        "Africa/Ndjamena",
        "Africa/Niamey",
        "Africa/Nouakchott",
        "Africa/Ouagadougou",
        "Africa/Porto-Novo",
        "Africa/Sao_Tome",
        "Africa/Tripoli",
        "Africa/Tunis",
        "Africa/Windhoek",
        "America/Adak",
        "America/Anchorage",
        "America/Anguilla",
        "America/Antigua",
        "America/Araguaina",
        "America/Argentina/Buenos_Aires",
        "America/Argentina/Catamarca",
        "America/Argentina/Cordoba",
        "America/Argentina/Jujuy",
        "America/Argentina/La_Rioja",
        "America/Argentina/Mendoza",
        "America/Argentina/Rio_Gallegos",
        "America/Argentina/Salta",
        "America/Argentina/San_Juan",
        "America/Argentina/San_Luis",
        "America/Argentina/Tucuman",
        "America/Argentina/Ushuaia",
        "America/Aruba",
        "America/Asuncion",
        "America/Atikokan",
        "America/Bahia",
        "America/Bahia_Banderas",
        "America/Barbados",
        "America/Belem",
        "America/Belize",
        "America/Blanc-Sablon",
        "America/Boa_Vista",
        "America/Bogota",
        "America/Boise",
        "America/Cambridge_Bay",
        "America/Campo_Grande",
        "America/Cancun",
        "America/Caracas",
        "America/Cayenne",
        "America/Cayman",
        "America/Chicago",
        "America/Chihuahua",
        "America/Ciudad_Juarez",
        "America/Costa_Rica",
        "America/Coyhaique",
        "America/Creston",
        "America/Cuiaba",
        "America/Curacao",
        "America/Danmarkshavn",
        "America/Dawson",
        "America/Dawson_Creek",
        "America/Denver",
        "America/Detroit",
        "America/Dominica",
        "America/Edmonton",
        "America/Eirunepe",
        "America/El_Salvador",
        "America/Fort_Nelson",
        "America/Fortaleza",
        "America/Glace_Bay",
        "America/Goose_Bay",
        "America/Grand_Turk",
        "America/Grenada",
        "America/Guadeloupe",
        "America/Guatemala",
        "America/Guayaquil",
        "America/Guyana",
        "America/Halifax",
        "America/Havana",
        "America/Hermosillo",
        "America/Indiana/Indianapolis",
        "America/Indiana/Knox",
        "America/Indiana/Marengo",
        "America/Indiana/Petersburg",
        "America/Indiana/Tell_City",
        "America/Indiana/Vevay",
        "America/Indiana/Vincennes",
        "America/Indiana/Winamac",
        "America/Inuvik",
        "America/Iqaluit",
        "America/Jamaica",
        "America/Juneau",
        "America/Kentucky/Louisville",
        "America/Kentucky/Monticello",
        "America/Kralendijk",
        "America/La_Paz",
        "America/Lima",
        "America/Los_Angeles",
        "America/Lower_Princes",
        "America/Maceio",
        "America/Managua",
        "America/Manaus",
        "America/Marigot",
        "America/Martinique",
        "America/Matamoros",
        "America/Mazatlan",
        "America/Menominee",
        "America/Merida",
        "America/Metlakatla",
        "America/Mexico_City",
        "America/Miquelon",
        "America/Moncton",
        "America/Monterrey",
        "America/Montevideo",
        "America/Montserrat",
        "America/Nassau",
        "America/New_York",
        "America/Nome",
        "America/Noronha",
        "America/North_Dakota/Beulah",
        "America/North_Dakota/Center",
        "America/North_Dakota/New_Salem",
        "America/Nuuk",
        "America/Ojinaga",
        "America/Panama",
        "America/Paramaribo",
        "America/Phoenix",
        "America/Port-au-Prince",
        "America/Port_of_Spain",
        "America/Porto_Velho",
        "America/Puerto_Rico",
        "America/Punta_Arenas",
        "America/Rankin_Inlet",
        "America/Recife",
        "America/Regina",
        "America/Resolute",
        "America/Rio_Branco",
        "America/Santarem",
        "America/Santiago",
        "America/Santo_Domingo",
        "America/Sao_Paulo",
        "America/Scoresbysund",
        "America/Sitka",
        "America/St_Barthelemy",
        "America/St_Johns",
        "America/St_Kitts",
        "America/St_Lucia",
        "America/St_Thomas",
        "America/St_Vincent",
        "America/Swift_Current",
        "America/Tegucigalpa",
        "America/Thule",
        "America/Tijuana",
        "America/Toronto",
        "America/Tortola",
        "America/Vancouver",
        "America/Whitehorse",
        "America/Winnipeg",
        "America/Yakutat",
        "Antarctica/Casey",
        "Antarctica/Davis",
        "Antarctica/DumontDUrville",
        "Antarctica/Macquarie",
        "Antarctica/Mawson",
        "Antarctica/McMurdo",
        "Antarctica/Palmer",
        "Antarctica/Rothera",
        "Antarctica/Syowa",
        "Antarctica/Troll",
        "Antarctica/Vostok",
        "Arctic/Longyearbyen",
        "Asia/Aden",
        "Asia/Almaty",
        "Asia/Amman",
        "Asia/Anadyr",
        "Asia/Aqtau",
        "Asia/Aqtobe",
        "Asia/Ashgabat",
        "Asia/Atyrau",
        "Asia/Baghdad",
        "Asia/Bahrain",
        "Asia/Baku",
        "Asia/Bangkok",
        "Asia/Barnaul",
        "Asia/Beirut",
        "Asia/Bishkek",
        "Asia/Brunei",
        "Asia/Chita",
        "Asia/Colombo",
        "Asia/Damascus",
        "Asia/Dhaka",
        "Asia/Dili",
        "Asia/Dubai",
        "Asia/Dushanbe",
        "Asia/Famagusta",
        "Asia/Gaza",
        "Asia/Hebron",
        "Asia/Ho_Chi_Minh",
        "Asia/Hong_Kong",
        "Asia/Hovd",
        "Asia/Irkutsk",
        "Asia/Jakarta",
        "Asia/Jayapura",
        "Asia/Jerusalem",
        "Asia/Kabul",
        "Asia/Kamchatka",
        "Asia/Karachi",
        "Asia/Kathmandu",
        "Asia/Khandyga",
        "Asia/Kolkata",
        "Asia/Krasnoyarsk",
        "Asia/Kuala_Lumpur",
        "Asia/Kuching",
        "Asia/Kuwait",
        "Asia/Macau",
        "Asia/Magadan",
        "Asia/Makassar",
        "Asia/Manila",
        "Asia/Muscat",
        "Asia/Nicosia",
        "Asia/Novokuznetsk",
        "Asia/Novosibirsk",
        "Asia/Omsk",
        "Asia/Oral",
        "Asia/Phnom_Penh",
        "Asia/Pontianak",
        "Asia/Pyongyang",
        "Asia/Qatar",
        "Asia/Qostanay",
        "Asia/Qyzylorda",
        "Asia/Riyadh",
        "Asia/Sakhalin",
        "Asia/Samarkand",
        "Asia/Seoul",
        "Asia/Shanghai",
        "Asia/Singapore",
        "Asia/Srednekolymsk",
        "Asia/Taipei",
        "Asia/Tashkent",
        "Asia/Tbilisi",
        "Asia/Tehran",
        "Asia/Thimphu",
        "Asia/Tokyo",
        "Asia/Tomsk",
        "Asia/Ulaanbaatar",
        "Asia/Urumqi",
        "Asia/Ust-Nera",
        "Asia/Vientiane",
        "Asia/Vladivostok",
        "Asia/Yakutsk",
        "Asia/Yangon",
        "Asia/Yekaterinburg",
        "Asia/Yerevan",
        "Atlantic/Azores",
        "Atlantic/Bermuda",
        "Atlantic/Canary",
        "Atlantic/Cape_Verde",
        "Atlantic/Faroe",
        "Atlantic/Madeira",
        "Atlantic/Reykjavik",
        "Atlantic/South_Georgia",
        "Atlantic/St_Helena",
        "Atlantic/Stanley",
        "Australia/Adelaide",
        "Australia/Brisbane",
        "Australia/Broken_Hill",
        "Australia/Darwin",
        "Australia/Eucla",
        "Australia/Hobart",
        "Australia/Lindeman",
        "Australia/Lord_Howe",
        "Australia/Melbourne",
        "Australia/Perth",
        "Australia/Sydney",
        "Canada/Atlantic",
        "Canada/Central",
        "Canada/Eastern",
        "Canada/Mountain",
        "Canada/Newfoundland",
        "Canada/Pacific",
        "Europe/Amsterdam",
        "Europe/Andorra",
        "Europe/Astrakhan",
        "Europe/Athens",
        "Europe/Belgrade",
        "Europe/Berlin",
        "Europe/Bratislava",
        "Europe/Brussels",
        "Europe/Bucharest",
        "Europe/Budapest",
        "Europe/Busingen",
        "Europe/Chisinau",
        "Europe/Copenhagen",
        "Europe/Dublin",
        "Europe/Gibraltar",
        "Europe/Guernsey",
        "Europe/Helsinki",
        "Europe/Isle_of_Man",
        "Europe/Istanbul",
        "Europe/Jersey",
        "Europe/Kaliningrad",
        "Europe/Kirov",
        "Europe/Kyiv",
        "Europe/Lisbon",
        "Europe/Ljubljana",
        "Europe/London",
        "Europe/Luxembourg",
        "Europe/Madrid",
        "Europe/Malta",
        "Europe/Mariehamn",
        "Europe/Minsk",
        "Europe/Monaco",
        "Europe/Moscow",
        "Europe/Oslo",
        "Europe/Paris",
        "Europe/Podgorica",
        "Europe/Prague",
        "Europe/Riga",
        "Europe/Rome",
        "Europe/Samara",
        "Europe/San_Marino",
        "Europe/Sarajevo",
        "Europe/Saratov",
        "Europe/Simferopol",
        "Europe/Skopje",
        "Europe/Sofia",
        "Europe/Stockholm",
        "Europe/Tallinn",
        "Europe/Tirane",
        "Europe/Ulyanovsk",
        "Europe/Vaduz",
        "Europe/Vatican",
        "Europe/Vienna",
        "Europe/Vilnius",
        "Europe/Volgograd",
        "Europe/Warsaw",
        "Europe/Zagreb",
        "Europe/Zurich",
        "GMT",
        "Indian/Antananarivo",
        "Indian/Chagos",
        "Indian/Christmas",
        "Indian/Cocos",
        "Indian/Comoro",
        "Indian/Kerguelen",
        "Indian/Mahe",
        "Indian/Maldives",
        "Indian/Mauritius",
        "Indian/Mayotte",
        "Indian/Reunion",
        "Pacific/Apia",
        "Pacific/Auckland",
        "Pacific/Bougainville",
        "Pacific/Chatham",
        "Pacific/Chuuk",
        "Pacific/Easter",
        "Pacific/Efate",
        "Pacific/Fakaofo",
        "Pacific/Fiji",
        "Pacific/Funafuti",
        "Pacific/Galapagos",
        "Pacific/Gambier",
        "Pacific/Guadalcanal",
        "Pacific/Guam",
        "Pacific/Honolulu",
        "Pacific/Kanton",
        "Pacific/Kiritimati",
        "Pacific/Kosrae",
        "Pacific/Kwajalein",
        "Pacific/Majuro",
        "Pacific/Marquesas",
        "Pacific/Midway",
        "Pacific/Nauru",
        "Pacific/Niue",
        "Pacific/Norfolk",
        "Pacific/Noumea",
        "Pacific/Pago_Pago",
        "Pacific/Palau",
        "Pacific/Pitcairn",
        "Pacific/Pohnpei",
        "Pacific/Port_Moresby",
        "Pacific/Rarotonga",
        "Pacific/Saipan",
        "Pacific/Tahiti",
        "Pacific/Tarawa",
        "Pacific/Tongatapu",
        "Pacific/Wake",
        "Pacific/Wallis",
        "US/Alaska",
        "US/Arizona",
        "US/Central",
        "US/Eastern",
        "US/Hawaii",
        "US/Mountain",
        "US/Pacific",
        "UTC",
        "profile",
    ]
    delay_until_time: str | None
    delay_until_weekdays: (
        Sequence[
            Literal[
                "friday",
                "monday",
                "saturday",
                "sunday",
                "thursday",
                "tuesday",
                "wednesday",
            ]
        ]
        | None
    )


class CountdownDelayActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["countdown-delay"]]
    links: LinkParam | None
    data: Required[CountdownDelayActionDataParam]


class AutomaticWinnerSelectionSettingsParam(TypedDict, total=False):
    enabled: Required[bool]
    automatic_end_date: str | datetime | None
    automatic_end_statistical_certainty: Required[bool]


class AbTestActionDataCurrentExperimentParam(TypedDict, total=False):
    id: str | None
    name: str | None
    variations: Required[Sequence[SendEmailActionParam | SendSmsActionParam]]
    allocations: Mapping[str, Any] | None
    started: str | datetime | None
    winner_metric: (
        Literal["submission", "unique-clicks", "unique-opens", "unique-placed-orders"]
        | None
    )
    automatic_winner_selection_settings: AutomaticWinnerSelectionSettingsParam | None


class AbTestActionDataParam(TypedDict, total=False):
    status: Literal["disabled", "draft", "live", "manual"]
    experiment_status: Literal["completed", "draft", "live"]
    main_action: Required[SendEmailActionParam | SendSmsActionParam]
    current_experiment: AbTestActionDataCurrentExperimentParam | None
    concluded_experiment_id: str | None
    winning_variation_id: str | None


class AbTestActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["ab-test"]]
    links: LinkParam | None
    data: Required[AbTestActionDataParam]


class InternalScheduledReportDataParam(TypedDict, total=False):
    service_method_type: Required[Literal["schedule-report"]]
    report_id: Required[str]


class InternalTrackEventDataParam(TypedDict, total=False):
    service_method_type: Required[Literal["track-event"]]
    event_key: str | None
    event_payload: Mapping[str, Any] | None
    tracking_company_id: str | None


class InternalScheduledReportBuilderReportDataParam(TypedDict, total=False):
    service_method_type: Required[Literal["schedule-report-builder-report"]]
    report_id: Required[str]


class InternalUnknownServiceDataParam(TypedDict, total=False):
    service_method_type: Required[Literal["unknown"]]


class InternalServiceActionDataParam(TypedDict, total=False):
    service_configuration: (
        InternalScheduledReportDataParam
        | InternalTrackEventDataParam
        | InternalScheduledReportBuilderReportDataParam
        | InternalUnknownServiceDataParam
        | None
    )
    status: Literal["disabled", "draft", "live", "manual"]


class InternalServiceActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["internal-service"]]
    links: LinkParam | None
    data: InternalServiceActionDataParam | None


class CodeActionDataParam(TypedDict, total=False):
    name: str | None
    code_function_id: str | None
    status: Literal["disabled", "draft", "live", "manual"] | None


class CodeActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["code"]]
    links: LinkParam | None
    data: CodeActionDataParam | None


class MultiBranchSplitBranchBranchFilterConditionGroupsParam(TypedDict, total=False):
    conditions: Required[
        Sequence[
            ProfilePropertyConditionParam
            | ProfileHasGroupMembershipConditionParam
            | ProfileNoGroupMembershipConditionParam
            | ProfileRegionConditionParam
            | ProfilePostalCodeDistanceConditionParam
            | ProfilePredictiveAnalyticsDateConditionParam
            | ProfilePredictiveAnalyticsStringConditionParam
            | ProfilePredictiveAnalyticsNumericConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityPriorityConditionParam
            | ProfilePredictiveAnalyticsChannelAffinityRankConditionParam
            | ProfileMarketingConsentConditionParam
            | FlowsProfileMetricConditionParam
            | ProfileRandomSampleConditionParam
            | ProfileHasCustomObjectConditionParam
            | ProfilePermissionsConditionParam
            | ProfileHasNotReceivedEmailMessageConditionParam
            | ProfileHasNotReceivedSmsMessageConditionParam
            | ProfileHasNotReceivedPushMessageConditionParam
            | ProfileNotInFlowConditionParam
            | MetricPropertyConditionParam
            | CustomObjectTriggerConditionParam
            | CustomObjectPropertyConditionParam
            | PriceDropConditionParam
            | LowInventoryConditionParam
        ]
    ]


class MultiBranchSplitBranchBranchFilterParam(TypedDict, total=False):
    condition_groups: Required[
        Sequence[MultiBranchSplitBranchBranchFilterConditionGroupsParam]
    ]


class MultiBranchSplitBranchParam(TypedDict, total=False):
    branch_id: Required[str]
    order: int | None
    is_else: bool
    branch_filter: MultiBranchSplitBranchBranchFilterParam | None
    links: LinkParam | None
    name: str | None


class MultiBranchSplitActionDataParam(TypedDict, total=False):
    branches: Required[Sequence[MultiBranchSplitBranchParam]]
    name: Required[str]


class MultiBranchSplitActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    type: Required[Literal["multi-branch-split"]]
    links: None
    data: MultiBranchSplitActionDataParam | None


class ListUpdateActionDataParam(TypedDict, total=False):
    name: Required[str]
    on_execution: Required[Literal[False, True] | None]
    list_id: Required[str | None]
    status: Literal["disabled", "draft", "live", "manual"]


class ListUpdateActionParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    data: Required[ListUpdateActionDataParam]
    type: Required[Literal["list-update"]]
    links: LinkParam | None


class ReentryCriteriaParam(TypedDict, total=False):
    duration: Required[int]
    unit: Required[Literal["day", "hour", "week"] | Literal["alltime"]]


class FlowDefinitionParam(TypedDict, total=False):
    triggers: Required[
        Sequence[
            ListTriggerParam
            | SegmentTriggerParam
            | MetricTriggerParam
            | ProfilePropertyDateTriggerParam
            | CustomObjectDateTriggerParam
            | PriceDropTriggerParam
            | LowInventoryTriggerParam
        ]
    ]
    profile_filter: FlowDefinitionProfileFilterParam | None
    actions: Required[
        Sequence[
            ActionOutputSplitActionParam
            | BackInStockDelayActionParam
            | ConditionalBranchActionParam
            | ContentExperimentActionParam
            | SendEmailActionParam
            | SendPushNotificationActionParam
            | SendSmsActionParam
            | SendWebhookActionParam
            | SendInternalAlertActionParam
            | SendWhatsAppActionParam
            | TimeDelayActionParam
            | TriggerBranchActionParam
            | UpdateProfileActionParam
            | TargetDateActionParam
            | CountdownDelayActionParam
            | AbTestActionParam
            | InternalServiceActionParam
            | CodeActionParam
            | MultiBranchSplitActionParam
            | ListUpdateActionParam
        ]
    ]
    entry_action_id: Required[str | None]
    reentry_criteria: ReentryCriteriaParam | None


class CreateFlowAttributes(TypedDict, total=False):
    name: Required[str]
    definition: Required[FlowDefinitionParam]


class ActionOutputSplitActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["action-output-split"]]
    links: Required[BooleanBranchLinksParam]


class BackInStockDelayActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["back-in-stock-delay"]]
    links: Required[LinkParam]


class ConditionalBranchActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["conditional-split"]]
    links: Required[BooleanBranchLinksParam]


class ContentExperimentActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["content-experiment"]]
    links: Required[LinkParam]


class SendEmailActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["send-email"]]
    links: Required[LinkParam]


class SendPushNotificationActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["send-mobile-push"]]
    links: Required[LinkParam]


class SendSmsActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["send-sms"]]
    links: Required[LinkParam]


class SendWebhookActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["send-webhook"]]
    links: Required[LinkParam]


class SendInternalAlertActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["send-internal-alert"]]
    links: Required[LinkParam]


class SendWhatsAppActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["send-whatsapp"]]
    links: Required[LinkParam]


class TimeDelayActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["time-delay"]]
    links: Required[LinkParam]


class TriggerBranchActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["trigger-split"]]
    links: Required[BooleanBranchLinksParam]


class UpdateProfileActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["update-profile"]]
    links: Required[LinkParam]


class TargetDateActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["target-date"]]
    links: Required[LinkParam]


class CountdownDelayActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["countdown-delay"]]
    links: Required[LinkParam]


class AbTestActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["ab-test"]]
    links: Required[LinkParam]


class InternalServiceActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["internal-service"]]
    links: Required[LinkParam]


class CodeActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["code"]]
    links: Required[LinkParam]


class MultiBranchSplitBranchLinkOnlyParam(TypedDict, total=False):
    branch_id: Required[str]
    links: Required[LinkParam]


class MultiBranchSplitActionLinkOnlyDataParam(TypedDict, total=False):
    branches: Required[Sequence[MultiBranchSplitBranchLinkOnlyParam]]


class MultiBranchSplitActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["multi-branch-split"]]
    data: Required[MultiBranchSplitActionLinkOnlyDataParam]


class ListUpdateActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["list-update"]]
    links: Required[LinkParam]


class EnrollFormActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["enroll-form"]]
    links: Required[LinkParam]


class CustomerHubBlockActionLinkOnlyParam(TypedDict, total=False):
    type: Required[Literal["enroll-customer-hub-block"]]
    links: Required[LinkParam]


class FlowActionAnchorQueryAttributesParam(TypedDict, total=False):
    definition: Required[
        ActionOutputSplitActionLinkOnlyParam
        | BackInStockDelayActionLinkOnlyParam
        | ConditionalBranchActionLinkOnlyParam
        | ContentExperimentActionLinkOnlyParam
        | SendEmailActionLinkOnlyParam
        | SendPushNotificationActionLinkOnlyParam
        | SendSmsActionLinkOnlyParam
        | SendWebhookActionLinkOnlyParam
        | SendInternalAlertActionLinkOnlyParam
        | SendWhatsAppActionLinkOnlyParam
        | TimeDelayActionLinkOnlyParam
        | TriggerBranchActionLinkOnlyParam
        | UpdateProfileActionLinkOnlyParam
        | TargetDateActionLinkOnlyParam
        | CountdownDelayActionLinkOnlyParam
        | AbTestActionLinkOnlyParam
        | InternalServiceActionLinkOnlyParam
        | CodeActionLinkOnlyParam
        | MultiBranchSplitActionLinkOnlyParam
        | ListUpdateActionLinkOnlyParam
        | EnrollFormActionLinkOnlyParam
        | CustomerHubBlockActionLinkOnlyParam
    ]


class FlowActionAnchorQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["flow-action"]
    id: Required[str]
    attributes: Required[FlowActionAnchorQueryAttributesParam]


class FlowActionInsertQueryAnchorActionParam(TypedDict, total=False):
    """The existing action and outgoing link used as the placement anchor."""

    data: Required[FlowActionAnchorQueryResourceObjectParam]


CreateFlowActionAttributes = TypedDict(
    "CreateFlowActionAttributes",
    {
        "definition": "Required[ActionOutputSplitActionParam | BackInStockDelayActionParam | ConditionalBranchActionParam | ContentExperimentActionParam | SendEmailActionParam | SendPushNotificationActionParam | SendSmsActionParam | SendWebhookActionParam | SendInternalAlertActionParam | SendWhatsAppActionParam | TimeDelayActionParam | TriggerBranchActionParam | UpdateProfileActionParam | TargetDateActionParam | CountdownDelayActionParam | AbTestActionParam | InternalServiceActionParam | CodeActionParam | MultiBranchSplitActionParam | ListUpdateActionParam]",
        "allow_live_action": "bool",
        "anchor-action": "FlowActionInsertQueryAnchorActionParam | None",
    },
    total=False,
)


class CreateFlowActionRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    flow: str


class UpdateFlowAttributes(TypedDict, total=False):
    status: Required[str]


class UpdateFlowActionAttributes(TypedDict, total=False):
    definition: Required[
        ActionOutputSplitActionParam
        | BackInStockDelayActionParam
        | ConditionalBranchActionParam
        | ContentExperimentActionParam
        | SendEmailActionParam
        | SendPushNotificationActionParam
        | SendSmsActionParam
        | SendWebhookActionParam
        | SendInternalAlertActionParam
        | SendWhatsAppActionParam
        | TimeDelayActionParam
        | TriggerBranchActionParam
        | UpdateProfileActionParam
        | TargetDateActionParam
        | CountdownDelayActionParam
        | AbTestActionParam
        | InternalServiceActionParam
        | CodeActionParam
        | MultiBranchSplitActionParam
        | ListUpdateActionParam
    ]


UpdateFlowActionRelationships = TypedDict(
    "UpdateFlowActionRelationships", {"winning-variation": "str"}, total=False
)
