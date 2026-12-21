# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class PaddingParam(TypedDict, total=False):
    left: int
    right: int
    top: int
    bottom: int


class BorderStyleParam(TypedDict, total=False):
    radius: int
    color: str | None
    style: Literal["dashed", "dotted", "solid"] | None
    thickness: int | None


class TextStyleParam(TypedDict, total=False):
    font_family: (
        Literal[
            "Arial Black,Arial",
            "Arial, 'Helvetica Neue', Helvetica, sans-serif",
            "Century Gothic,AppleGothic,Arial",
            "Comic Sans MS,Comic Sans,cursive",
            "Courier",
            "Courier New",
            "Geneva,Arial",
            "Georgia",
            "Helvetica,Arial",
            "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "MS Serif,Georgia",
            "New York,Georgia",
            "Palatino Linotype,Palatino,Georgia",
            "Palatino,Georgia",
            "Tahoma,sans-serif",
            "Times New Roman",
            "Trebuchet MS",
            "Verdana",
        ]
        | str
    )
    font_size: int
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    text_color: str
    character_spacing: int | None
    font_style: str | None
    text_decoration: str | None


class ButtonDropShadowStylesParam(TypedDict, total=False):
    enabled: bool
    color: str
    blur: int
    x_offset: int
    y_offset: int


class ButtonStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    width: Literal["fill", "fit"]
    inner_padding: PaddingParam | None
    height: int | Literal["auto"]
    alignment: Literal["center", "left", "right"]
    hover_background_color: str | None
    hover_text_color: str | None
    border_styles: BorderStyleParam
    text_styles: TextStyleParam
    color: str | None
    drop_shadow: ButtonDropShadowStylesParam


class AnimationParam(TypedDict, total=False):
    type: Literal[
        "fadeIn",
        "fadeInUp",
        "none",
        "pulse",
        "slideInDown",
        "slideInLeft",
        "slideInRight",
        "slideInUp",
        "zoomIn",
    ]
    duration: int
    delay: int
    easing: Literal["ease", "ease-in", "ease-in-out", "ease-out", "linear"]
    repeat: bool


class VisitorCountryCriterionParam(TypedDict, total=False):
    type: Literal["visitor-country"]
    operator: Required[Literal["in", "nin"]]
    codes: Required[
        Sequence[
            Literal[
                "con_AF", "con_AS", "con_EU", "con_EUP", "con_NA", "con_OC", "con_SA"
            ]
            | Literal[
                "AD",
                "AE",
                "AF",
                "AG",
                "AI",
                "AL",
                "AM",
                "AN",
                "AO",
                "AQ",
                "AR",
                "AS",
                "AT",
                "AU",
                "AW",
                "AX",
                "AZ",
                "BA",
                "BB",
                "BD",
                "BE",
                "BF",
                "BG",
                "BH",
                "BI",
                "BJ",
                "BM",
                "BN",
                "BO",
                "BR",
                "BS",
                "BT",
                "BV",
                "BW",
                "BY",
                "BZ",
                "CA",
                "CC",
                "CD",
                "CF",
                "CG",
                "CH",
                "CI",
                "CK",
                "CL",
                "CM",
                "CN",
                "CO",
                "CR",
                "CU",
                "CV",
                "CX",
                "CY",
                "CZ",
                "DE",
                "DJ",
                "DK",
                "DM",
                "DO",
                "DZ",
                "EC",
                "EE",
                "EG",
                "EH",
                "ER",
                "ES",
                "ET",
                "FI",
                "FJ",
                "FK",
                "FM",
                "FO",
                "FR",
                "GA",
                "GB",
                "GD",
                "GE",
                "GF",
                "GG",
                "GH",
                "GI",
                "GL",
                "GM",
                "GN",
                "GP",
                "GQ",
                "GR",
                "GS",
                "GT",
                "GU",
                "GW",
                "GY",
                "HK",
                "HM",
                "HN",
                "HR",
                "HT",
                "HU",
                "ID",
                "IE",
                "IL",
                "IM",
                "IN",
                "IO",
                "IQ",
                "IR",
                "IS",
                "IT",
                "JE",
                "JM",
                "JO",
                "JP",
                "KE",
                "KG",
                "KH",
                "KI",
                "KM",
                "KN",
                "KP",
                "KR",
                "KW",
                "KY",
                "KZ",
                "LA",
                "LB",
                "LC",
                "LI",
                "LK",
                "LR",
                "LS",
                "LT",
                "LU",
                "LV",
                "LY",
                "MA",
                "MC",
                "MD",
                "ME",
                "MG",
                "MH",
                "MK",
                "ML",
                "MM",
                "MN",
                "MO",
                "MP",
                "MQ",
                "MR",
                "MS",
                "MT",
                "MU",
                "MV",
                "MW",
                "MX",
                "MY",
                "MZ",
                "NA",
                "NC",
                "NE",
                "NF",
                "NG",
                "NI",
                "NL",
                "NO",
                "NP",
                "NR",
                "NU",
                "NZ",
                "OM",
                "PA",
                "PE",
                "PF",
                "PG",
                "PH",
                "PK",
                "PL",
                "PM",
                "PN",
                "PR",
                "PS",
                "PT",
                "PW",
                "PY",
                "QA",
                "RE",
                "RO",
                "RS",
                "RU",
                "RW",
                "SA",
                "SB",
                "SC",
                "SD",
                "SE",
                "SG",
                "SH",
                "SI",
                "SJ",
                "SK",
                "SL",
                "SM",
                "SN",
                "SO",
                "SR",
                "ST",
                "SV",
                "SY",
                "SZ",
                "TC",
                "TD",
                "TF",
                "TG",
                "TH",
                "TJ",
                "TK",
                "TL",
                "TM",
                "TN",
                "TO",
                "TR",
                "TT",
                "TV",
                "TW",
                "TZ",
                "UA",
                "UG",
                "UM",
                "US",
                "UY",
                "UZ",
                "VA",
                "VC",
                "VE",
                "VG",
                "VI",
                "VN",
                "VU",
                "WF",
                "WS",
                "YE",
                "YT",
                "ZA",
                "ZM",
                "ZW",
            ]
        ]
    ]


class DisplayConditionStanzaParam(TypedDict, total=False):
    criteria: Required[Sequence[VisitorCountryCriterionParam]]


class DisplayConditionsParam(TypedDict, total=False):
    stanzas: Sequence[DisplayConditionStanzaParam] | None


class AdditionalFieldParam(TypedDict, total=False):
    name: Required[str]
    value: Required[str]


class ButtonPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: Required[str]
    additional_fields: Sequence[AdditionalFieldParam] | None


class ClosePropertiesParam(TypedDict, total=False):
    list_id: str | None


class CloseParam(TypedDict, total=False):
    id: str | None
    submit: Required[bool]
    type: Required[Literal["close"]]
    properties: ClosePropertiesParam | None


class NextStepPropertiesParam(TypedDict, total=False):
    list_id: str | None


class NextStepParam(TypedDict, total=False):
    id: str | None
    submit: Required[bool]
    type: Required[Literal["next_step"]]
    properties: NextStepPropertiesParam | None


class OpenFormPropertiesParam(TypedDict, total=False):
    close_form: bool
    form_id_to_open: Required[str]


class OpenFormParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["open_form"]]
    submit: Literal[True]
    properties: Required[OpenFormPropertiesParam]


class PromotionalSMSSubscriptionParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["promotional_sms_subscription"]]
    properties: None


class RedirectPropertiesParam(TypedDict, total=False):
    list_id: str | None
    url: str
    new_window: bool


class RedirectParam(TypedDict, total=False):
    id: str | None
    submit: Required[bool]
    type: Required[Literal["redirect"]]
    properties: Required[RedirectPropertiesParam]


class ResendOptInCodeParam(TypedDict, total=False):
    id: str | None
    submit: Literal[False]
    type: Required[Literal["resend_opt_in_code"]]
    properties: None


class SubmitOptInCodeParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["submit_opt_in_code"]]
    properties: None


class SubscribeViaSMSPropertiesParam(TypedDict, total=False):
    opt_in_keyword: Required[str | None]
    opt_in_message: Required[str]
    sending_number: Required[str | None]


class SubscribeViaSMSParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["subscribe_via_sms"]]
    properties: Required[SubscribeViaSMSPropertiesParam]


class SubscribeViaWhatsAppPropertiesParam(TypedDict, total=False):
    opt_in_keyword: Required[str | None]
    opt_in_message: Required[str]
    sending_number: Required[str | None]


class SubscribeViaWhatsAppParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["subscribe_via_whatsapp"]]
    properties: Required[SubscribeViaWhatsAppPropertiesParam]


class GoToInboxParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["go_to_inbox"]]
    properties: None


class SubmitBackInStockPropertiesParam(TypedDict, total=False):
    list_id: str | None


class SubmitBackInStockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["submit_back_in_stock"]]
    properties: SubmitBackInStockPropertiesParam | None
    submit: Literal[True]


class SkipToSuccessParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["skip_to_success"]]
    submit: Literal[False]
    properties: Required[Mapping[str, Any]]


class IafDeeplinkToScreenPropertiesParam(TypedDict, total=False):
    deep_link_url: str
    deep_link_url_ios: str
    deep_link_url_android: str
    use_separate_deep_link_urls: bool | None


class IafDeeplinkToScreenParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["iaf_deeplink_to_screen"]]
    properties: Required[IafDeeplinkToScreenPropertiesParam]


class IafOpenUrlPropertiesParam(TypedDict, total=False):
    web_url: str


class IafOpenUrlParam(TypedDict, total=False):
    id: str | None
    submit: Literal[True]
    type: Required[Literal["iaf_open_url"]]
    properties: Required[IafOpenUrlPropertiesParam]


class CreateTicketPropertiesParam(TypedDict, total=False):
    after_submit: Literal["close", "next_step", "redirect"]
    url: str
    new_window: bool


class CreateTicketParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["create_ticket"]]
    submit: Literal[False]
    properties: CreateTicketPropertiesParam | None


class ButtonParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["button"]]
    styles: ButtonStylesParam
    properties: Required[ButtonPropertiesParam]
    action: (
        CloseParam
        | NextStepParam
        | OpenFormParam
        | PromotionalSMSSubscriptionParam
        | RedirectParam
        | ResendOptInCodeParam
        | SubmitOptInCodeParam
        | SubscribeViaSMSParam
        | SubscribeViaWhatsAppParam
        | GoToInboxParam
        | SubmitBackInStockParam
        | SkipToSuccessParam
        | IafDeeplinkToScreenParam
        | IafOpenUrlParam
        | CreateTicketParam
    )


class TextStyleOverridesParam(TypedDict, total=False):
    font_family: (
        Literal[
            "Arial Black,Arial",
            "Arial, 'Helvetica Neue', Helvetica, sans-serif",
            "Century Gothic,AppleGothic,Arial",
            "Comic Sans MS,Comic Sans,cursive",
            "Courier",
            "Courier New",
            "Geneva,Arial",
            "Georgia",
            "Helvetica,Arial",
            "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "MS Serif,Georgia",
            "New York,Georgia",
            "Palatino Linotype,Palatino,Georgia",
            "Palatino,Georgia",
            "Tahoma,sans-serif",
            "Times New Roman",
            "Trebuchet MS",
            "Verdana",
        ]
        | str
        | None
    )
    font_size: int | None
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    character_spacing: int | None
    text_color: str | None


class InputStyleOverridesParam(TypedDict, total=False):
    enabled: bool
    input_text_styles: TextStyleOverridesParam | None
    label_text_styles: TextStyleOverridesParam | None
    placeholder_text_styles: TextStyleOverridesParam | None
    background_color: str | None
    border_color: str | None
    border_focus_color: str | None
    focus_outline_color: str | None
    corner_radius: int | None
    field_height: int | None


class AgeGateStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class ErrorMessagesParam(TypedDict, total=False):
    required: str
    invalid: str


class AgeGatePropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    placeholder: str | None
    error_messages: ErrorMessagesParam | None
    property_name: Literal["$age_gated_date_of_birth"]
    date_format: str
    sms_country_code: Literal[
        "AT", "AU", "CH", "DE", "ES", "FR", "GB", "IE", "IT", "PT", "US"
    ]
    required: Literal[True]


class AgeGateParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["age_gate"]]
    styles: AgeGateStylesParam
    properties: Required[AgeGatePropertiesParam]
    display_device: Sequence[Literal["both", "desktop", "mobile"]]


class CouponStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    text_styles: TextStyleParam
    border_styles: BorderStyleParam | None
    coupon_background_color: str | None


class UniqueCouponConfigParam(TypedDict, total=False):
    type: Required[Literal["unique"]]
    id: int | None
    code: str | None
    fallback_coupon_code: str | None
    integration: Literal[
        "api", "magento_two", "prestashop", "shopify", "uploaded", "woocommerce"
    ]


class StaticCouponConfigParam(TypedDict, total=False):
    type: Required[Literal["static"]]
    text: str | None


class CouponPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    coupon: Required[UniqueCouponConfigParam | StaticCouponConfigParam]
    success_message: str | None


class CouponParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["coupon"]]
    styles: CouponStylesParam
    properties: Required[CouponPropertiesParam]


class DateStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class DatePropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    property_name: Required[str]
    label: str | None
    show_label: bool
    placeholder: str | None
    required: bool | None
    error_messages: ErrorMessagesParam | None
    date_format: str


class DateParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["date"]]
    styles: DateStylesParam
    properties: Required[DatePropertiesParam]


class EmailStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class EmailPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    placeholder: str | None
    required: bool | None
    error_messages: ErrorMessagesParam | None
    property_name: Literal["$email"]


class EmailParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["email"]]
    styles: EmailStylesParam
    properties: Required[EmailPropertiesParam]


class HTMLTextStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None


class HTMLTextPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    content: str


class HTMLTextParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["html_text"]]
    styles: HTMLTextStylesParam
    properties: HTMLTextPropertiesParam


class OptInCodeStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class OptInCodePropertiesParam(TypedDict, total=False):
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    placeholder: str | None
    error_messages: ErrorMessagesParam | None
    property_name: Literal["opt_in_code"]
    required: Literal[True]
    display_device: Sequence[Literal["both", "desktop", "mobile"]]


class OptInCodeParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["opt_in_code"]]
    styles: OptInCodeStylesParam
    properties: Required[OptInCodePropertiesParam]


class PhoneNumberStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class PhoneNumberConsentChannelSettingsParam(TypedDict, total=False):
    consent_type: Literal["phone_number_only", "promotional", "transactional"] | None


class ChannelSettingsParam(TypedDict, total=False):
    sms: PhoneNumberConsentChannelSettingsParam
    whatsapp: PhoneNumberConsentChannelSettingsParam


class PhoneNumberPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    placeholder: str | None
    required: bool | None
    error_messages: ErrorMessagesParam | None
    property_name: str
    sms_consent_type: (
        Sequence[Literal["phone_number_only", "promotional", "transactional"]] | None
    )
    channel_settings: ChannelSettingsParam | None


class PhoneNumberParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["phone_number"]]
    styles: PhoneNumberStylesParam
    properties: Required[PhoneNumberPropertiesParam]


class SMSConsentCheckboxStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None
    horizontal_alignment: Literal["center", "left", "right"]


class SMSConsentCheckboxPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    error_messages: ErrorMessagesParam | None
    required: Literal[False]
    property_name: Literal["opt_in_promotional_sms"]
    checkbox_text: Required[str]
    placeholder: None
    channels: Sequence[Literal["sms", "whatsapp"]]


class SMSConsentCheckboxParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["promotional_sms_checkbox"]]
    styles: SMSConsentCheckboxStylesParam
    properties: Required[SMSConsentCheckboxPropertiesParam]


class TextStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class TextPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    property_name: Required[str]
    label: str | None
    show_label: bool
    placeholder: str | None
    required: bool | None
    error_messages: ErrorMessagesParam | None


class TextParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["text"]]
    styles: TextStylesParam
    properties: Required[TextPropertiesParam]


class TextAreaStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class TextAreaPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    property_name: Required[str]
    label: str | None
    show_label: bool
    placeholder: str | None
    required: bool | None
    error_messages: ErrorMessagesParam | None


class TextAreaParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["text_area"]]
    styles: TextAreaStylesParam
    properties: Required[TextAreaPropertiesParam]


class CheckboxesStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None
    arrangement: Literal["horizontal", "vertical"]
    alignment: Literal["center", "left", "right"]


class PropertyOptionParam(TypedDict, total=False):
    label: Required[str]
    value: Required[str]


class CheckboxesPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    property_name: Required[str]
    label: str | None
    show_label: bool
    required: bool | None
    error_messages: ErrorMessagesParam | None
    options: Required[Sequence[PropertyOptionParam]]
    placeholder: str | None


class CheckboxesParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["checkboxes"]]
    styles: CheckboxesStylesParam
    properties: Required[CheckboxesPropertiesParam]


class RadioButtonsStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None
    arrangement: Literal["horizontal", "vertical"]
    alignment: Literal["center", "left", "right"]


class RadioButtonsPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    property_name: Required[str]
    label: str | None
    show_label: bool
    required: bool | None
    error_messages: ErrorMessagesParam | None
    options: Required[Sequence[PropertyOptionParam]]
    placeholder: str | None


class RadioButtonsParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["radio_buttons"]]
    styles: RadioButtonsStylesParam
    properties: Required[RadioButtonsPropertiesParam]


class DropdownStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None


class DropdownPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    property_name: Required[str]
    label: str | None
    show_label: bool
    required: bool | None
    error_messages: ErrorMessagesParam | None
    options: Required[Sequence[PropertyOptionParam]]
    placeholder: str | None


class DropdownParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["dropdown"]]
    styles: DropdownStylesParam
    properties: Required[DropdownPropertiesParam]


class ImageDropShadowStylesParam(TypedDict, total=False):
    enabled: bool
    color: str
    blur: int
    x_offset: int
    y_offset: int


class ImageBorderRadiusParam(TypedDict, total=False):
    top_left: int
    top_right: int
    bottom_right: int
    bottom_left: int


class ImageStylesParam(TypedDict, total=False):
    horizontal_alignment: Literal["center", "left", "right"]
    width: int | None
    padding: PaddingParam
    background_color: str | None
    drop_shadow: ImageDropShadowStylesParam
    border_radius: ImageBorderRadiusParam


class ImageAssetPropertiesParam(TypedDict, total=False):
    src: str | None
    alt_text: str | None
    original_image_url: str | None
    id: int | None
    asset_id: int | None


class ImagePropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    image: Required[ImageAssetPropertiesParam | None]
    additional_fields: Sequence[AdditionalFieldParam] | None


class ImageParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["image"]]
    styles: ImageStylesParam
    properties: Required[ImagePropertiesParam]
    action: (
        CloseParam
        | NextStepParam
        | OpenFormParam
        | PromotionalSMSSubscriptionParam
        | RedirectParam
        | ResendOptInCodeParam
        | SubmitOptInCodeParam
        | SubscribeViaSMSParam
        | SubscribeViaWhatsAppParam
        | GoToInboxParam
        | SubmitBackInStockParam
        | SkipToSuccessParam
        | IafDeeplinkToScreenParam
        | IafOpenUrlParam
        | CreateTicketParam
        | None
    )


class CountdownTimerStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    text_styles: TextStyleParam
    card_color: str
    label_font_size: int
    label_font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900]


class FixedTimerConfigurationParam(TypedDict, total=False):
    type: Required[Literal["fixed"]]
    timezone: Required[
        Literal[
            "Africa/Abidjan",
            "Africa/Accra",
            "Africa/Addis_Ababa",
            "Africa/Algiers",
            "Africa/Asmara",
            "Africa/Asmera",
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
            "Africa/Timbuktu",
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
            "America/Argentina/ComodRivadavia",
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
            "America/Atka",
            "America/Bahia",
            "America/Bahia_Banderas",
            "America/Barbados",
            "America/Belem",
            "America/Belize",
            "America/Blanc-Sablon",
            "America/Boa_Vista",
            "America/Bogota",
            "America/Boise",
            "America/Buenos_Aires",
            "America/Cambridge_Bay",
            "America/Campo_Grande",
            "America/Cancun",
            "America/Caracas",
            "America/Catamarca",
            "America/Cayenne",
            "America/Cayman",
            "America/Chicago",
            "America/Chihuahua",
            "America/Ciudad_Juarez",
            "America/Coral_Harbour",
            "America/Cordoba",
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
            "America/Ensenada",
            "America/Fort_Nelson",
            "America/Fort_Wayne",
            "America/Fortaleza",
            "America/Glace_Bay",
            "America/Godthab",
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
            "America/Indianapolis",
            "America/Inuvik",
            "America/Iqaluit",
            "America/Jamaica",
            "America/Jujuy",
            "America/Juneau",
            "America/Kentucky/Louisville",
            "America/Kentucky/Monticello",
            "America/Knox_IN",
            "America/Kralendijk",
            "America/La_Paz",
            "America/Lima",
            "America/Los_Angeles",
            "America/Louisville",
            "America/Lower_Princes",
            "America/Maceio",
            "America/Managua",
            "America/Manaus",
            "America/Marigot",
            "America/Martinique",
            "America/Matamoros",
            "America/Mazatlan",
            "America/Mendoza",
            "America/Menominee",
            "America/Merida",
            "America/Metlakatla",
            "America/Mexico_City",
            "America/Miquelon",
            "America/Moncton",
            "America/Monterrey",
            "America/Montevideo",
            "America/Montreal",
            "America/Montserrat",
            "America/Nassau",
            "America/New_York",
            "America/Nipigon",
            "America/Nome",
            "America/Noronha",
            "America/North_Dakota/Beulah",
            "America/North_Dakota/Center",
            "America/North_Dakota/New_Salem",
            "America/Nuuk",
            "America/Ojinaga",
            "America/Panama",
            "America/Pangnirtung",
            "America/Paramaribo",
            "America/Phoenix",
            "America/Port-au-Prince",
            "America/Port_of_Spain",
            "America/Porto_Acre",
            "America/Porto_Velho",
            "America/Puerto_Rico",
            "America/Punta_Arenas",
            "America/Rainy_River",
            "America/Rankin_Inlet",
            "America/Recife",
            "America/Regina",
            "America/Resolute",
            "America/Rio_Branco",
            "America/Rosario",
            "America/Santa_Isabel",
            "America/Santarem",
            "America/Santiago",
            "America/Santo_Domingo",
            "America/Sao_Paulo",
            "America/Scoresbysund",
            "America/Shiprock",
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
            "America/Thunder_Bay",
            "America/Tijuana",
            "America/Toronto",
            "America/Tortola",
            "America/Vancouver",
            "America/Virgin",
            "America/Whitehorse",
            "America/Winnipeg",
            "America/Yakutat",
            "America/Yellowknife",
            "Antarctica/Casey",
            "Antarctica/Davis",
            "Antarctica/DumontDUrville",
            "Antarctica/Macquarie",
            "Antarctica/Mawson",
            "Antarctica/McMurdo",
            "Antarctica/Palmer",
            "Antarctica/Rothera",
            "Antarctica/South_Pole",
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
            "Asia/Ashkhabad",
            "Asia/Atyrau",
            "Asia/Baghdad",
            "Asia/Bahrain",
            "Asia/Baku",
            "Asia/Bangkok",
            "Asia/Barnaul",
            "Asia/Beirut",
            "Asia/Bishkek",
            "Asia/Brunei",
            "Asia/Calcutta",
            "Asia/Chita",
            "Asia/Choibalsan",
            "Asia/Chongqing",
            "Asia/Chungking",
            "Asia/Colombo",
            "Asia/Dacca",
            "Asia/Damascus",
            "Asia/Dhaka",
            "Asia/Dili",
            "Asia/Dubai",
            "Asia/Dushanbe",
            "Asia/Famagusta",
            "Asia/Gaza",
            "Asia/Harbin",
            "Asia/Hebron",
            "Asia/Ho_Chi_Minh",
            "Asia/Hong_Kong",
            "Asia/Hovd",
            "Asia/Irkutsk",
            "Asia/Istanbul",
            "Asia/Jakarta",
            "Asia/Jayapura",
            "Asia/Jerusalem",
            "Asia/Kabul",
            "Asia/Kamchatka",
            "Asia/Karachi",
            "Asia/Kashgar",
            "Asia/Kathmandu",
            "Asia/Katmandu",
            "Asia/Khandyga",
            "Asia/Kolkata",
            "Asia/Krasnoyarsk",
            "Asia/Kuala_Lumpur",
            "Asia/Kuching",
            "Asia/Kuwait",
            "Asia/Macao",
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
            "Asia/Rangoon",
            "Asia/Riyadh",
            "Asia/Saigon",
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
            "Asia/Tel_Aviv",
            "Asia/Thimbu",
            "Asia/Thimphu",
            "Asia/Tokyo",
            "Asia/Tomsk",
            "Asia/Ujung_Pandang",
            "Asia/Ulaanbaatar",
            "Asia/Ulan_Bator",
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
            "Atlantic/Faeroe",
            "Atlantic/Faroe",
            "Atlantic/Jan_Mayen",
            "Atlantic/Madeira",
            "Atlantic/Reykjavik",
            "Atlantic/South_Georgia",
            "Atlantic/St_Helena",
            "Atlantic/Stanley",
            "Australia/ACT",
            "Australia/Adelaide",
            "Australia/Brisbane",
            "Australia/Broken_Hill",
            "Australia/Canberra",
            "Australia/Currie",
            "Australia/Darwin",
            "Australia/Eucla",
            "Australia/Hobart",
            "Australia/LHI",
            "Australia/Lindeman",
            "Australia/Lord_Howe",
            "Australia/Melbourne",
            "Australia/NSW",
            "Australia/North",
            "Australia/Perth",
            "Australia/Queensland",
            "Australia/South",
            "Australia/Sydney",
            "Australia/Tasmania",
            "Australia/Victoria",
            "Australia/West",
            "Australia/Yancowinna",
            "Brazil/Acre",
            "Brazil/DeNoronha",
            "Brazil/East",
            "Brazil/West",
            "CET",
            "CST6CDT",
            "Canada/Atlantic",
            "Canada/Central",
            "Canada/Eastern",
            "Canada/Mountain",
            "Canada/Newfoundland",
            "Canada/Pacific",
            "Canada/Saskatchewan",
            "Canada/Yukon",
            "Chile/Continental",
            "Chile/EasterIsland",
            "Cuba",
            "EET",
            "EST",
            "EST5EDT",
            "Egypt",
            "Eire",
            "Etc/GMT",
            "Etc/GMT+0",
            "Etc/GMT+1",
            "Etc/GMT+10",
            "Etc/GMT+11",
            "Etc/GMT+12",
            "Etc/GMT+2",
            "Etc/GMT+3",
            "Etc/GMT+4",
            "Etc/GMT+5",
            "Etc/GMT+6",
            "Etc/GMT+7",
            "Etc/GMT+8",
            "Etc/GMT+9",
            "Etc/GMT-0",
            "Etc/GMT-1",
            "Etc/GMT-10",
            "Etc/GMT-11",
            "Etc/GMT-12",
            "Etc/GMT-13",
            "Etc/GMT-14",
            "Etc/GMT-2",
            "Etc/GMT-3",
            "Etc/GMT-4",
            "Etc/GMT-5",
            "Etc/GMT-6",
            "Etc/GMT-7",
            "Etc/GMT-8",
            "Etc/GMT-9",
            "Etc/GMT0",
            "Etc/Greenwich",
            "Etc/UCT",
            "Etc/UTC",
            "Etc/Universal",
            "Etc/Zulu",
            "Europe/Amsterdam",
            "Europe/Andorra",
            "Europe/Astrakhan",
            "Europe/Athens",
            "Europe/Belfast",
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
            "Europe/Kiev",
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
            "Europe/Nicosia",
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
            "Europe/Tiraspol",
            "Europe/Ulyanovsk",
            "Europe/Uzhgorod",
            "Europe/Vaduz",
            "Europe/Vatican",
            "Europe/Vienna",
            "Europe/Vilnius",
            "Europe/Volgograd",
            "Europe/Warsaw",
            "Europe/Zagreb",
            "Europe/Zaporozhye",
            "Europe/Zurich",
            "GB",
            "GB-Eire",
            "GMT",
            "GMT+0",
            "GMT-0",
            "GMT0",
            "Greenwich",
            "HST",
            "Hongkong",
            "Iceland",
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
            "Iran",
            "Israel",
            "Jamaica",
            "Japan",
            "Kwajalein",
            "Libya",
            "MET",
            "MST",
            "MST7MDT",
            "Mexico/BajaNorte",
            "Mexico/BajaSur",
            "Mexico/General",
            "NZ",
            "NZ-CHAT",
            "Navajo",
            "PRC",
            "PST8PDT",
            "Pacific/Apia",
            "Pacific/Auckland",
            "Pacific/Bougainville",
            "Pacific/Chatham",
            "Pacific/Chuuk",
            "Pacific/Easter",
            "Pacific/Efate",
            "Pacific/Enderbury",
            "Pacific/Fakaofo",
            "Pacific/Fiji",
            "Pacific/Funafuti",
            "Pacific/Galapagos",
            "Pacific/Gambier",
            "Pacific/Guadalcanal",
            "Pacific/Guam",
            "Pacific/Honolulu",
            "Pacific/Johnston",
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
            "Pacific/Ponape",
            "Pacific/Port_Moresby",
            "Pacific/Rarotonga",
            "Pacific/Saipan",
            "Pacific/Samoa",
            "Pacific/Tahiti",
            "Pacific/Tarawa",
            "Pacific/Tongatapu",
            "Pacific/Truk",
            "Pacific/Wake",
            "Pacific/Wallis",
            "Pacific/Yap",
            "Poland",
            "Portugal",
            "ROC",
            "ROK",
            "Singapore",
            "Turkey",
            "UCT",
            "US/Alaska",
            "US/Aleutian",
            "US/Arizona",
            "US/Central",
            "US/East-Indiana",
            "US/Eastern",
            "US/Hawaii",
            "US/Indiana-Starke",
            "US/Michigan",
            "US/Mountain",
            "US/Pacific",
            "US/Samoa",
            "UTC",
            "Universal",
            "W-SU",
            "WET",
            "Zulu",
        ]
    ]
    end_time: str | datetime | None


class VariableTimerConfigurationParam(TypedDict, total=False):
    type: Required[Literal["variable"]]
    days: Required[int]
    hours: Required[int]
    minutes: Required[int]


class CountdownTimerPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    clock_face: Literal["flip", "simple"]
    animation: Literal["flash", "heartbeat", "pulse"] | None
    label_format: Literal["double_char", "full", "shortened", "single_char"] | None
    configuration: Required[
        FixedTimerConfigurationParam | VariableTimerConfigurationParam
    ]


class CountdownTimerParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["countdown_timer"]]
    styles: CountdownTimerStylesParam
    properties: Required[CountdownTimerPropertiesParam]


class SignupCounterStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None


class SignupCounterPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    timeframe: Required[Literal["1_hour", "24_hours", "30_days", "7_days"]]
    min_submits: Required[int]
    content: Required[str]


class SignupCounterParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["signup_counter"]]
    styles: SignupCounterStylesParam
    properties: Required[SignupCounterPropertiesParam]


class SpinToWinSliceConfigParam(TypedDict, total=False):
    label: Required[str]
    probability: Required[int]
    step_id: Required[str]


class SpinToWinPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    duplicate_slices: bool
    slices: Required[Sequence[SpinToWinSliceConfigParam]]


class SpinToWinSliceStyleParam(TypedDict, total=False):
    background_color: str
    text_color: str


class SpinToWinStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    slice_styles: Sequence[SpinToWinSliceStyleParam]
    text_styles: TextStyleParam
    center_color: str
    outline_color: str
    outline_thickness: int
    pin_color: str
    wheel_size: int


class SpinToWinParam(TypedDict, total=False):
    id: str | None
    properties: Required[SpinToWinPropertiesParam]
    type: Required[Literal["spin_to_win"]]
    styles: SpinToWinStylesParam


class SMSDisclosureLinkTextStyleParam(TypedDict, total=False):
    font_family: (
        Literal[
            "Arial Black,Arial",
            "Arial, 'Helvetica Neue', Helvetica, sans-serif",
            "Century Gothic,AppleGothic,Arial",
            "Comic Sans MS,Comic Sans,cursive",
            "Courier",
            "Courier New",
            "Geneva,Arial",
            "Georgia",
            "Helvetica,Arial",
            "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "MS Serif,Georgia",
            "New York,Georgia",
            "Palatino Linotype,Palatino,Georgia",
            "Palatino,Georgia",
            "Tahoma,sans-serif",
            "Times New Roman",
            "Trebuchet MS",
            "Verdana",
        ]
        | str
    )
    font_size: int
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    character_spacing: int | None
    font_style: str | None
    text_decoration: str | None
    text_color: str


class SMSDisclosureTextStyleParam(TypedDict, total=False):
    font_family: (
        Literal[
            "Arial Black,Arial",
            "Arial, 'Helvetica Neue', Helvetica, sans-serif",
            "Century Gothic,AppleGothic,Arial",
            "Comic Sans MS,Comic Sans,cursive",
            "Courier",
            "Courier New",
            "Geneva,Arial",
            "Georgia",
            "Helvetica,Arial",
            "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "MS Serif,Georgia",
            "New York,Georgia",
            "Palatino Linotype,Palatino,Georgia",
            "Palatino,Georgia",
            "Tahoma,sans-serif",
            "Times New Roman",
            "Trebuchet MS",
            "Verdana",
        ]
        | str
    )
    font_size: int
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    text_color: str
    character_spacing: int | None
    font_style: str | None
    text_decoration: str | None


class SMSDisclosureStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    link_styles: SMSDisclosureLinkTextStyleParam
    text_styles: SMSDisclosureTextStyleParam


class SMSDisclosureCustomParam(TypedDict, total=False):
    type: Required[Literal["custom"]]
    compliance_company_name: str
    privacy_policy_url: str
    terms_of_service_url: str
    html: str


class SMSDisclosureAccountDefaultParam(TypedDict, total=False):
    type: Required[Literal["account_default"]]
    html: None


class SMSDisclosurePropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    content: SMSDisclosureCustomParam | SMSDisclosureAccountDefaultParam


class SMSDisclosureParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["sms_disclosure"]]
    styles: SMSDisclosureStylesParam
    properties: SMSDisclosurePropertiesParam


class BackInStockEmailConsentCheckboxStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None
    horizontal_alignment: Literal["center", "left", "right"]


class BackInStockEmailConsentCheckboxPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    error_messages: ErrorMessagesParam | None
    required: Literal[False]
    property_name: Literal["opt_in_promotional_email"]
    checkbox_text: Required[str]
    placeholder: None


class BackInStockEmailConsentCheckboxParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["bis_promotional_email_checkbox"]]
    styles: BackInStockEmailConsentCheckboxStylesParam
    properties: Required[BackInStockEmailConsentCheckboxPropertiesParam]


class RatingStyleParam(TypedDict, total=False):
    color: str
    empty_color: str
    font_size: int
    shape: Literal["circle", "heart", "star"]
    alignment: Literal["center", "left", "right"]
    character_spacing: float


class QuoteStyleParam(TypedDict, total=False):
    font_family: str
    font_size: int
    text_color: str
    character_spacing: int
    font_weight: int
    font_style: str | None
    text_decoration: str | None
    alignment: Literal["center", "left", "right"]
    line_height: float


class ReviewerNameStyleParam(TypedDict, total=False):
    layout: Literal["inline", "stacked"]
    font_family: str
    font_size: int
    text_color: str
    character_spacing: int
    font_weight: int
    font_style: str | None
    text_decoration: str | None
    alignment: Literal["center", "left", "right"]
    line_height: float


class VerifiedBadgeStyleParam(TypedDict, total=False):
    size: int
    color_asset: Literal["blue", "dark", "light"]


class ReviewStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    rating_style: RatingStyleParam
    quote_style: QuoteStyleParam
    reviewer_name_style: ReviewerNameStyleParam
    verified_badge_style: VerifiedBadgeStyleParam | None
    block_background_color: str


class ReviewPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    author: str | None
    content: str | None
    rating: int
    verified: bool
    review_id: int | None
    show_rating: bool
    show_author: bool
    show_verified: bool


class ReviewParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["review"]]
    styles: ReviewStylesParam
    properties: Required[ReviewPropertiesParam]


class CustomHTMLPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    content: str


class CustomHTMLParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["custom_html"]]
    styles: Mapping[str, Any]
    properties: CustomHTMLPropertiesParam


class ContinueWithShopStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    border_radius: str | None
    x_spacing_base: str | None
    font_size: str | None
    line_height: str | None
    shop_pay_button_border_radius: str | None
    shop_pay_button_height: str | None
    shop_pay_button_width: str | None


class ContinueWithShopAutofillParam(TypedDict, total=False):
    name: bool
    birthday: bool
    locale: bool
    zip: bool
    address: bool


class ContinueWithShopPhoneConsentParam(TypedDict, total=False):
    channels: Sequence[Literal["sms", "whatsapp"]]
    disclosure_title: str | None
    disclosure_text: str | None


class ContinueWithShopPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    layout: Literal["or", "standalone"]
    button_type: Literal["claim", "continue"]
    autofill: ContinueWithShopAutofillParam
    phone_consent: ContinueWithShopPhoneConsentParam | None


class ContinueWithShopParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["continue_with_shop"]]
    styles: ContinueWithShopStylesParam
    properties: ContinueWithShopPropertiesParam


class MarketingTrackingConsentCheckboxStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    input_styles: InputStyleOverridesParam | None
    horizontal_alignment: Literal["center", "left", "right"]


class MarketingTrackingConsentConfigurationParam(TypedDict, total=False):
    selected_model: Required[
        Literal[
            "ALL_TRACKING_COMBINED_CONSENT",
            "CLICK_TRACKING_COMBINED_CONSENT",
            "MARKETING_AND_ALL_EMAIL_TRACKING",
            "MARKETING_AND_CLICK_TRACKING",
            "MARKETING_AND_OPEN_TRACKING",
            "MARKETING_OPEN_AND_CLICK_TRACKING",
            "OPEN_TRACKING_COMBINED_CONSENT",
        ]
    ]
    content_by_model: Required[Mapping[str, Any]]


class MarketingTrackingConsentCheckboxPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    label: str | None
    show_label: bool
    error_messages: ErrorMessagesParam | None
    required: Literal[False]
    property_name: Literal["opt_in_marketing_tracking_consent"]
    placeholder: None
    marketing_tracking_consent: Required[MarketingTrackingConsentConfigurationParam]


class MarketingTrackingConsentCheckboxParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["marketing_tracking_consent_checkbox"]]
    styles: MarketingTrackingConsentCheckboxStylesParam
    properties: Required[MarketingTrackingConsentCheckboxPropertiesParam]


class BackgroundImageStylesParam(TypedDict, total=False):
    horizontal_alignment: Literal["center", "left", "right"]
    width: int | None
    position: Literal["contain", "cover", "custom"]
    vertical_alignment: Literal["bottom", "center", "top"]
    custom_width: int | None


class BackgroundImageParam(TypedDict, total=False):
    styles: BackgroundImageStylesParam
    properties: Required[ImageAssetPropertiesParam]


class ScratchCardStylesParam(TypedDict, total=False):
    padding: PaddingParam
    background_color: str | None
    cover_color: str
    cover_image: BackgroundImageParam | None
    border_styles: BorderStyleParam | None
    alignment: Literal["center", "left", "right"]
    full_width: bool
    width: int
    height: int
    text_styles: TextStyleParam
    prompt_text_styles: TextStyleParam


class ScratchCardPropertiesParam(TypedDict, total=False):
    display_device: Sequence[Literal["both", "desktop", "mobile"]]
    classname: str | None
    block_animation: AnimationParam | None
    display_conditions: DisplayConditionsParam | None
    revealed_content: str
    prompt_text: str | None
    reveal_threshold: int


class ScratchCardParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["scratch_card"]]
    styles: ScratchCardStylesParam
    properties: ScratchCardPropertiesParam
    action: (
        CloseParam
        | NextStepParam
        | OpenFormParam
        | PromotionalSMSSubscriptionParam
        | RedirectParam
        | ResendOptInCodeParam
        | SubmitOptInCodeParam
        | SubscribeViaSMSParam
        | SubscribeViaWhatsAppParam
        | GoToInboxParam
        | SubmitBackInStockParam
        | SkipToSuccessParam
        | IafDeeplinkToScreenParam
        | IafOpenUrlParam
        | CreateTicketParam
        | None
    )


class RowParam(TypedDict, total=False):
    id: str | None
    blocks: Required[
        Sequence[
            ButtonParam
            | AgeGateParam
            | CouponParam
            | DateParam
            | EmailParam
            | HTMLTextParam
            | OptInCodeParam
            | PhoneNumberParam
            | SMSConsentCheckboxParam
            | TextParam
            | TextAreaParam
            | CheckboxesParam
            | RadioButtonsParam
            | DropdownParam
            | ImageParam
            | CountdownTimerParam
            | SignupCounterParam
            | SpinToWinParam
            | SMSDisclosureParam
            | BackInStockEmailConsentCheckboxParam
            | ReviewParam
            | CustomHTMLParam
            | ContinueWithShopParam
            | MarketingTrackingConsentCheckboxParam
            | ScratchCardParam
        ]
    ]


class ColumnStylesParam(TypedDict, total=False):
    background_image: BackgroundImageParam | None
    background_color: str | None


class ColumnParam(TypedDict, total=False):
    id: str | None
    rows: Sequence[RowParam]
    styles: ColumnStylesParam | None


class StepParam(TypedDict, total=False):
    id: str | None
    temporary_id: str | None
    columns: Required[Sequence[ColumnParam]]
    name: str | None
    steps: Sequence[StepParam] | None


class AfterCloseTimeoutPropertiesParam(TypedDict, total=False):
    timeout_days: int


class AfterCloseTimeoutParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["after_close_or_submit_timeout"]]
    properties: AfterCloseTimeoutPropertiesParam


class CartValuePropertiesParam(TypedDict, total=False):
    comparison: Literal["equals", "greater_than", "less_than"] | None
    value: float | None


class CartItemCountPropertiesParam(TypedDict, total=False):
    comparison: Literal["equals", "greater_than", "less_than"] | None
    value: int | None


class CartProductPropertiesParam(TypedDict, total=False):
    type: Literal["brand", "categories", "id", "name"] | None
    value: str | None


class CartContentPropertiesParam(TypedDict, total=False):
    value: CartValuePropertiesParam | None
    items: CartItemCountPropertiesParam | None
    product: CartProductPropertiesParam | None


class CartContentParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["cart_content"]]
    properties: CartContentPropertiesParam


class CartItemCountParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["cart_item_count"]]
    properties: CartItemCountPropertiesParam


class CartProductParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["cart_product"]]
    properties: CartProductPropertiesParam


class CartValueParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["cart_value"]]
    properties: CartValuePropertiesParam


class ChannelPropertiesParam(TypedDict, total=False):
    channel: Required[Literal["email", "sms"]]


class ChannelParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["channel"]]
    properties: Required[ChannelPropertiesParam]


class CustomJavascriptParam(TypedDict, total=False):
    id: str | None
    properties: Mapping[str, Any]
    type: Required[Literal["custom_javascript"]]


class DelayPropertiesParam(TypedDict, total=False):
    seconds: int


class DelayParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["delay"]]
    properties: DelayPropertiesParam


class DevicePropertiesParam(TypedDict, total=False):
    device: Literal["both", "desktop", "mobile"]


class DeviceParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["device"]]
    properties: DevicePropertiesParam


class ExitIntentParam(TypedDict, total=False):
    id: str | None
    properties: Mapping[str, Any]
    type: Required[Literal["exit_intent"]]


class FormEngagementLookbackParam(TypedDict, total=False):
    value: Required[int]
    unit: Required[Literal["days", "hours", "minutes"]]


class FormEngagementPropertiesParam(TypedDict, total=False):
    engagement: Literal["submitted", "viewed"]
    form_ids: list[str] | tuple[str, ...]
    lookback: FormEngagementLookbackParam | None


class FormEngagementParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["form_engagement"]]
    properties: FormEngagementPropertiesParam


class IdentifiedProfilesParam(TypedDict, total=False):
    id: str | None
    properties: Mapping[str, Any]
    type: Required[Literal["identified_profiles"]]


class ListsAndSegmentsPropertiesParam(TypedDict, total=False):
    allow_list: list[str] | tuple[str, ...] | None
    deny_list: list[str] | tuple[str, ...] | None


class ListsAndSegmentsParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["lists_and_segments"]]
    properties: Required[ListsAndSegmentsPropertiesParam]


class LocationPropertiesParam(TypedDict, total=False):
    allow_list: (
        Sequence[
            Literal[
                "con_AF", "con_AS", "con_EU", "con_EUP", "con_NA", "con_OC", "con_SA"
            ]
            | Literal[
                "AD",
                "AE",
                "AF",
                "AG",
                "AI",
                "AL",
                "AM",
                "AN",
                "AO",
                "AQ",
                "AR",
                "AS",
                "AT",
                "AU",
                "AW",
                "AX",
                "AZ",
                "BA",
                "BB",
                "BD",
                "BE",
                "BF",
                "BG",
                "BH",
                "BI",
                "BJ",
                "BM",
                "BN",
                "BO",
                "BR",
                "BS",
                "BT",
                "BV",
                "BW",
                "BY",
                "BZ",
                "CA",
                "CC",
                "CD",
                "CF",
                "CG",
                "CH",
                "CI",
                "CK",
                "CL",
                "CM",
                "CN",
                "CO",
                "CR",
                "CU",
                "CV",
                "CX",
                "CY",
                "CZ",
                "DE",
                "DJ",
                "DK",
                "DM",
                "DO",
                "DZ",
                "EC",
                "EE",
                "EG",
                "EH",
                "ER",
                "ES",
                "ET",
                "FI",
                "FJ",
                "FK",
                "FM",
                "FO",
                "FR",
                "GA",
                "GB",
                "GD",
                "GE",
                "GF",
                "GG",
                "GH",
                "GI",
                "GL",
                "GM",
                "GN",
                "GP",
                "GQ",
                "GR",
                "GS",
                "GT",
                "GU",
                "GW",
                "GY",
                "HK",
                "HM",
                "HN",
                "HR",
                "HT",
                "HU",
                "ID",
                "IE",
                "IL",
                "IM",
                "IN",
                "IO",
                "IQ",
                "IR",
                "IS",
                "IT",
                "JE",
                "JM",
                "JO",
                "JP",
                "KE",
                "KG",
                "KH",
                "KI",
                "KM",
                "KN",
                "KP",
                "KR",
                "KW",
                "KY",
                "KZ",
                "LA",
                "LB",
                "LC",
                "LI",
                "LK",
                "LR",
                "LS",
                "LT",
                "LU",
                "LV",
                "LY",
                "MA",
                "MC",
                "MD",
                "ME",
                "MG",
                "MH",
                "MK",
                "ML",
                "MM",
                "MN",
                "MO",
                "MP",
                "MQ",
                "MR",
                "MS",
                "MT",
                "MU",
                "MV",
                "MW",
                "MX",
                "MY",
                "MZ",
                "NA",
                "NC",
                "NE",
                "NF",
                "NG",
                "NI",
                "NL",
                "NO",
                "NP",
                "NR",
                "NU",
                "NZ",
                "OM",
                "PA",
                "PE",
                "PF",
                "PG",
                "PH",
                "PK",
                "PL",
                "PM",
                "PN",
                "PR",
                "PS",
                "PT",
                "PW",
                "PY",
                "QA",
                "RE",
                "RO",
                "RS",
                "RU",
                "RW",
                "SA",
                "SB",
                "SC",
                "SD",
                "SE",
                "SG",
                "SH",
                "SI",
                "SJ",
                "SK",
                "SL",
                "SM",
                "SN",
                "SO",
                "SR",
                "ST",
                "SV",
                "SY",
                "SZ",
                "TC",
                "TD",
                "TF",
                "TG",
                "TH",
                "TJ",
                "TK",
                "TL",
                "TM",
                "TN",
                "TO",
                "TR",
                "TT",
                "TV",
                "TW",
                "TZ",
                "UA",
                "UG",
                "UM",
                "US",
                "UY",
                "UZ",
                "VA",
                "VC",
                "VE",
                "VG",
                "VI",
                "VN",
                "VU",
                "WF",
                "WS",
                "YE",
                "YT",
                "ZA",
                "ZM",
                "ZW",
            ]
        ]
        | None
    )
    deny_list: (
        Sequence[
            Literal[
                "con_AF", "con_AS", "con_EU", "con_EUP", "con_NA", "con_OC", "con_SA"
            ]
            | Literal[
                "AD",
                "AE",
                "AF",
                "AG",
                "AI",
                "AL",
                "AM",
                "AN",
                "AO",
                "AQ",
                "AR",
                "AS",
                "AT",
                "AU",
                "AW",
                "AX",
                "AZ",
                "BA",
                "BB",
                "BD",
                "BE",
                "BF",
                "BG",
                "BH",
                "BI",
                "BJ",
                "BM",
                "BN",
                "BO",
                "BR",
                "BS",
                "BT",
                "BV",
                "BW",
                "BY",
                "BZ",
                "CA",
                "CC",
                "CD",
                "CF",
                "CG",
                "CH",
                "CI",
                "CK",
                "CL",
                "CM",
                "CN",
                "CO",
                "CR",
                "CU",
                "CV",
                "CX",
                "CY",
                "CZ",
                "DE",
                "DJ",
                "DK",
                "DM",
                "DO",
                "DZ",
                "EC",
                "EE",
                "EG",
                "EH",
                "ER",
                "ES",
                "ET",
                "FI",
                "FJ",
                "FK",
                "FM",
                "FO",
                "FR",
                "GA",
                "GB",
                "GD",
                "GE",
                "GF",
                "GG",
                "GH",
                "GI",
                "GL",
                "GM",
                "GN",
                "GP",
                "GQ",
                "GR",
                "GS",
                "GT",
                "GU",
                "GW",
                "GY",
                "HK",
                "HM",
                "HN",
                "HR",
                "HT",
                "HU",
                "ID",
                "IE",
                "IL",
                "IM",
                "IN",
                "IO",
                "IQ",
                "IR",
                "IS",
                "IT",
                "JE",
                "JM",
                "JO",
                "JP",
                "KE",
                "KG",
                "KH",
                "KI",
                "KM",
                "KN",
                "KP",
                "KR",
                "KW",
                "KY",
                "KZ",
                "LA",
                "LB",
                "LC",
                "LI",
                "LK",
                "LR",
                "LS",
                "LT",
                "LU",
                "LV",
                "LY",
                "MA",
                "MC",
                "MD",
                "ME",
                "MG",
                "MH",
                "MK",
                "ML",
                "MM",
                "MN",
                "MO",
                "MP",
                "MQ",
                "MR",
                "MS",
                "MT",
                "MU",
                "MV",
                "MW",
                "MX",
                "MY",
                "MZ",
                "NA",
                "NC",
                "NE",
                "NF",
                "NG",
                "NI",
                "NL",
                "NO",
                "NP",
                "NR",
                "NU",
                "NZ",
                "OM",
                "PA",
                "PE",
                "PF",
                "PG",
                "PH",
                "PK",
                "PL",
                "PM",
                "PN",
                "PR",
                "PS",
                "PT",
                "PW",
                "PY",
                "QA",
                "RE",
                "RO",
                "RS",
                "RU",
                "RW",
                "SA",
                "SB",
                "SC",
                "SD",
                "SE",
                "SG",
                "SH",
                "SI",
                "SJ",
                "SK",
                "SL",
                "SM",
                "SN",
                "SO",
                "SR",
                "ST",
                "SV",
                "SY",
                "SZ",
                "TC",
                "TD",
                "TF",
                "TG",
                "TH",
                "TJ",
                "TK",
                "TL",
                "TM",
                "TN",
                "TO",
                "TR",
                "TT",
                "TV",
                "TW",
                "TZ",
                "UA",
                "UG",
                "UM",
                "US",
                "UY",
                "UZ",
                "VA",
                "VC",
                "VE",
                "VG",
                "VI",
                "VN",
                "VU",
                "WF",
                "WS",
                "YE",
                "YT",
                "ZA",
                "ZM",
                "ZW",
            ]
        ]
        | None
    )


class LocationParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["location"]]
    properties: Required[LocationPropertiesParam]


class PageVisitsPropertiesParam(TypedDict, total=False):
    pages: int


class PageVisitsParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["page_visits"]]
    properties: PageVisitsPropertiesParam


class PreviouslySubmittedParam(TypedDict, total=False):
    id: str | None
    properties: Mapping[str, Any]
    type: Required[Literal["previously_submitted"]]


class PropertyFilterParam(TypedDict, total=False):
    property: Required[str]
    value: Required[str]


class ProfileEventTrackedPropertiesParam(TypedDict, total=False):
    metric: str | None
    property_filters: Sequence[PropertyFilterParam] | None
    delay_seconds: int | None


class ProfileEventTrackedParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["profile_event_tracked"]]
    properties: Required[ProfileEventTrackedPropertiesParam]


class ScrollPropertiesParam(TypedDict, total=False):
    percentage: int


class ScrollParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["scroll_percentage"]]
    properties: ScrollPropertiesParam


class UnidentifiedProfilesParam(TypedDict, total=False):
    id: str | None
    properties: Mapping[str, Any]
    type: Required[Literal["unidentified_profiles"]]


class URLPatternsPropertiesParam(TypedDict, total=False):
    allow_list: list[str] | tuple[str, ...] | None
    deny_list: list[str] | tuple[str, ...] | None


class URLPatternsParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["url_patterns"]]
    properties: URLPatternsPropertiesParam


class BackInStockPropertiesParam(TypedDict, total=False):
    tag_allowlist: list[str] | tuple[str, ...]
    tag_blocklist: list[str] | tuple[str, ...]


class BackInStockParam(TypedDict, total=False):
    id: str | None
    type: Required[Literal["back_in_stock"]]
    properties: BackInStockPropertiesParam


class DropShadowParam(TypedDict, total=False):
    enabled: bool
    blur: int
    color: str | None


class MarginParam(TypedDict, total=False):
    left: int
    right: int
    top: int
    bottom: int


class CloseButtonStyleParam(TypedDict, total=False):
    background_color: str
    outline_color: str
    color: str
    stroke: float
    size: int
    margin: MarginParam
    position: Literal["left", "right"] | None


class TeaserStylesParam(TypedDict, total=False):
    background_color: str
    drop_shadow: DropShadowParam
    corner_radius: int
    background_image: BackgroundImageParam | None
    close_button: CloseButtonStyleParam
    margin: MarginParam


class TeaserParam(TypedDict, total=False):
    id: str | None
    content: Required[str]
    display_order: Literal["after", "before", "before_and_after"]
    teaser_type: Literal["circle", "corner", "rectangle"]
    location: Literal[
        "bottom_center",
        "bottom_left",
        "bottom_right",
        "center_left",
        "center_right",
        "top_center",
        "top_left",
        "top_right",
    ]
    size: Literal["custom", "large", "medium", "small"]
    custom_size: int | None
    styles: TeaserStylesParam
    close_button: bool
    device_type: Literal["both", "desktop", "mobile"]


class BackInStockDynamicButtonTextStylesParam(TypedDict, total=False):
    font_family: (
        Literal[
            "Arial Black,Arial",
            "Arial, 'Helvetica Neue', Helvetica, sans-serif",
            "Century Gothic,AppleGothic,Arial",
            "Comic Sans MS,Comic Sans,cursive",
            "Courier",
            "Courier New",
            "Geneva,Arial",
            "Georgia",
            "Helvetica,Arial",
            "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "MS Serif,Georgia",
            "New York,Georgia",
            "Palatino Linotype,Palatino,Georgia",
            "Palatino,Georgia",
            "Tahoma,sans-serif",
            "Times New Roman",
            "Trebuchet MS",
            "Verdana",
        ]
        | str
    )
    font_size: int
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    font_color: str
    font_style: str | None
    text_decoration: str | None
    letter_spacing: int


class BackInStockDynamicButtonBorderStylesParam(TypedDict, total=False):
    enabled: bool
    color: str
    style: Literal["dashed", "dotted", "solid"] | None
    width: int


class BackInStockDynamicButtonDropShadowStylesParam(TypedDict, total=False):
    enabled: bool
    color: str
    blur: int
    x_offset: int
    y_offset: int


class BackInStockDynamicButtonStylesParam(TypedDict, total=False):
    color: str
    border_radius: int
    height: int
    width: Literal["fitToText", "fullWidth"]
    alignment: Literal["center", "left", "right"]
    border: BackInStockDynamicButtonBorderStylesParam
    drop_shadow: BackInStockDynamicButtonDropShadowStylesParam


class BackInStockDynamicButtonDataParam(TypedDict, total=False):
    label: str
    display: Literal["NEXT_TO", "REPLACE"]
    text_styles: BackInStockDynamicButtonTextStylesParam
    button_styles: BackInStockDynamicButtonStylesParam


class DynamicButtonParam(TypedDict, total=False):
    id: str | None
    type: Literal["BACK_IN_STOCK_OPEN"]
    data: Required[BackInStockDynamicButtonDataParam]


class InputStylesParam(TypedDict, total=False):
    text_styles: TextStyleParam
    label_color: str
    text_color: str
    placeholder_color: str
    background_color: str
    border_color: str
    border_focus_color: str
    focus_outline_color: str
    corner_radius: int
    field_height: int


class RichTextMarginParam(TypedDict, total=False):
    left: Literal[0]
    right: Literal[0]
    top: Literal[0]
    bottom: int


class RichTextStyleParam(TypedDict, total=False):
    font_family: (
        Literal[
            "Arial Black,Arial",
            "Arial, 'Helvetica Neue', Helvetica, sans-serif",
            "Century Gothic,AppleGothic,Arial",
            "Comic Sans MS,Comic Sans,cursive",
            "Courier",
            "Courier New",
            "Geneva,Arial",
            "Georgia",
            "Helvetica,Arial",
            "Lucida Grande,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "Lucida,Lucida Sans Unicode,Lucida Sans,Geneva,Verdana,sans-serif",
            "MS Serif,Georgia",
            "New York,Georgia",
            "Palatino Linotype,Palatino,Georgia",
            "Palatino,Georgia",
            "Tahoma,sans-serif",
            "Times New Roman",
            "Trebuchet MS",
            "Verdana",
        ]
        | str
    )
    font_size: int
    font_weight: Literal[100, 200, 300, 400, 500, 600, 700, 800, 900] | None
    text_color: str
    font_style: str | None
    text_decoration: str | None
    line_spacing: float
    character_spacing: int | None
    alignment: Literal["center", "left", "right"]
    margin: RichTextMarginParam


class LinkStylesParam(TypedDict, total=False):
    color: str
    decoration: Literal["underline"]


class RichTextStylesParam(TypedDict, total=False):
    body: RichTextStyleParam
    link: LinkStylesParam
    h1: RichTextStyleParam
    h2: RichTextStyleParam
    h3: RichTextStyleParam
    h4: RichTextStyleParam
    h5: RichTextStyleParam
    h6: RichTextStyleParam


class MobileOverlayParam(TypedDict, total=False):
    color: str | None
    enabled: Literal[False]


class BannerStylesParam(TypedDict, total=False):
    desktop_position: Literal["bottom", "top"]
    mobile_position: Literal["bottom", "top"]
    scroll_with_page: bool


class CustomCssParam(TypedDict, total=False):
    enabled: bool
    css: str


class VersionStylesParam(TypedDict, total=False):
    wrap_content: Literal[False]
    border_styles: BorderStyleParam | None
    close_button: CloseButtonStyleParam
    margin: MarginParam
    padding: PaddingParam
    minimum_height: int
    width: Literal["custom", "full", "large", "medium", "small"]
    custom_width: int | None
    background_image: BackgroundImageParam | None
    background_color: str | None
    input_styles: InputStylesParam
    drop_shadow: DropShadowParam
    overlay_color: str
    rich_text_styles: RichTextStylesParam
    mobile_overlay: MobileOverlayParam | None
    banner_styles: BannerStylesParam | None
    custom_css: CustomCssParam


class SideImageSettingsParam(TypedDict, total=False):
    size: Literal["large", "medium", "small"]
    alignment: Literal["left", "right"]
    device_type: Sequence[Literal["both", "desktop", "mobile"]]


class VersionPropertiesParam(TypedDict, total=False):
    side_image_settings: SideImageSettingsParam | None
    click_outside_to_close: Sequence[Literal["both", "desktop", "mobile"]] | None
    rule_based_trigger_evaluation: Literal["all", "any"] | None
    record_utm_params_on_submit: bool
    show_close_button: bool
    accessible_name: str | None


class VersionParam(TypedDict, total=False):
    id: int | None
    steps: Required[Sequence[StepParam]]
    triggers: Sequence[
        AfterCloseTimeoutParam
        | CartContentParam
        | CartItemCountParam
        | CartProductParam
        | CartValueParam
        | ChannelParam
        | CustomJavascriptParam
        | DelayParam
        | DeviceParam
        | ExitIntentParam
        | FormEngagementParam
        | IdentifiedProfilesParam
        | ListsAndSegmentsParam
        | LocationParam
        | PageVisitsParam
        | PreviouslySubmittedParam
        | ProfileEventTrackedParam
        | ScrollParam
        | UnidentifiedProfilesParam
        | URLPatternsParam
        | BackInStockParam
    ]
    teasers: Sequence[TeaserParam]
    dynamic_button: DynamicButtonParam | None
    name: str | None
    styles: VersionStylesParam
    properties: VersionPropertiesParam
    type: Literal["banner", "embed", "flyout", "full_screen", "popup"]
    location: (
        Literal[
            "bottom_center",
            "bottom_left",
            "bottom_right",
            "center_left",
            "center_right",
            "top_center",
            "top_left",
            "top_right",
        ]
        | None
    )
    status: Literal["draft", "live"]
    ab_test: bool
    specialties: Sequence[Literal["BACK_IN_STOCK"]]
    channel: Literal["WEB"]
    message_priority: int


class WebFormDefinitionParam(TypedDict, total=False):
    type: Required[Literal["web"]]
    versions: Required[Sequence[VersionParam]]


class InAppAppOpenTriggerParam(TypedDict, total=False):
    type: Required[Literal["app_open"]]


class InAppPerformedEventTriggerParam(TypedDict, total=False):
    type: Required[Literal["performed_event"]]
    event_name: Required[str]
    property_filters: Sequence[PropertyFilterParam] | None


class InAppPushNotificationOpenTriggerParam(TypedDict, total=False):
    type: Required[Literal["push_notification_open"]]
    message_title: Required[str]


class InAppTriggersParam(TypedDict, total=False):
    display_trigger: Required[
        InAppAppOpenTriggerParam
        | InAppPerformedEventTriggerParam
        | InAppPushNotificationOpenTriggerParam
    ]
    delay_seconds: int | None
    timeout_days: int | None
    suppress_after_dismiss: bool


class InAppTextBlockParam(TypedDict, total=False):
    type: Required[Literal["text"]]
    content: Required[str]
    styles: HTMLTextStylesParam | None
    id: str | None


class InAppButtonActionParam(TypedDict, total=False):
    type: Required[Literal["close_form", "deeplink_to_screen", "open_url"]]
    deeplink_url: str | None
    deeplink_url_ios: str | None
    deeplink_url_android: str | None
    use_separate_deeplink_urls: bool | None
    web_url: str | None
    id: str | None


class InAppImageBlockParam(TypedDict, total=False):
    type: Required[Literal["image"]]
    image: ImageAssetPropertiesParam | None
    styles: ImageStylesParam | None
    action: InAppButtonActionParam | None
    id: str | None


class InAppButtonBlockStylesParam(TypedDict, total=False):
    background_color: str | None
    padding: PaddingParam | None
    inner_padding: PaddingParam | None
    text_styles: TextStyleParam | None
    color: str | None
    height: int | Literal["auto"] | None
    width: Literal["fill", "fit"] | None
    border_styles: BorderStyleParam | None
    alignment: Literal["center", "left", "right"] | None
    drop_shadow: ButtonDropShadowStylesParam | None


class InAppButtonBlockParam(TypedDict, total=False):
    type: Required[Literal["button"]]
    label: Required[str]
    action: Required[InAppButtonActionParam]
    styles: InAppButtonBlockStylesParam | None
    id: str | None


class InAppCouponBlockParam(TypedDict, total=False):
    type: Required[Literal["coupon"]]
    coupon: Required[StaticCouponConfigParam]
    success_message: str | None
    styles: CouponStylesParam | None
    id: str | None


class InAppCountdownTimerBlockParam(TypedDict, total=False):
    type: Required[Literal["countdown_timer"]]
    configuration: FixedTimerConfigurationParam | VariableTimerConfigurationParam | None
    clock_face: Literal["flip", "simple"]
    animation: Literal["flash", "heartbeat", "pulse"] | None
    label_format: Literal["double_char", "full", "shortened", "single_char"] | None
    styles: CountdownTimerStylesParam | None
    id: str | None


class InAppReviewBlockParam(TypedDict, total=False):
    type: Required[Literal["review"]]
    properties: Required[ReviewPropertiesParam]
    styles: ReviewStylesParam | None
    id: str | None


class InAppCustomHTMLBlockParam(TypedDict, total=False):
    type: Required[Literal["custom_html"]]
    content: Required[str]
    id: str | None


class InAppRowParam(TypedDict, total=False):
    blocks: Required[
        Sequence[
            InAppTextBlockParam
            | InAppImageBlockParam
            | InAppButtonBlockParam
            | InAppCouponBlockParam
            | InAppCountdownTimerBlockParam
            | InAppReviewBlockParam
            | InAppCustomHTMLBlockParam
        ]
    ]
    id: str | None


class InAppColumnParam(TypedDict, total=False):
    rows: Required[Sequence[InAppRowParam]]
    id: str | None


class InAppStepParam(TypedDict, total=False):
    columns: Required[Sequence[InAppColumnParam]]
    id: str | None
    name: str | None


class InAppFormStylesParam(TypedDict, total=False):
    width: Literal["custom", "full", "large", "medium", "small"] | None
    custom_width: int | None
    minimum_height: int | None
    background_color: str | None
    background_image: BackgroundImageParam | None
    overlay_color: str | None
    drop_shadow: DropShadowParam | None
    border_styles: BorderStyleParam | None
    padding: PaddingParam | None
    margin: MarginParam | None
    close_button: CloseButtonStyleParam | None
    custom_css: CustomCssParam | None


class InAppFormVersionParam(TypedDict, total=False):
    form_type: Required[Literal["flyout", "fullscreen", "popup"]]
    triggers: Required[InAppTriggersParam]
    steps: Required[Sequence[InAppStepParam]]
    location: Literal["bottom_center", "top_center"] | None
    targeting: ListsAndSegmentsPropertiesParam | None
    styles: InAppFormStylesParam | None
    ab_test: bool
    name: str | None
    id: int | None
    status: Literal["draft", "live"]


class InAppFormDefinitionParam(TypedDict, total=False):
    type: Required[Literal["in-app"]]
    versions: Required[Sequence[InAppFormVersionParam]]


class CreateFormAttributes(TypedDict, total=False):
    name: Required[str]
    status: Literal["draft"] | None
    ab_test: bool
    definition: Required[WebFormDefinitionParam | InAppFormDefinitionParam]


class PublishFormRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    form: Required[str]


class UnpublishFormRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    form: Required[str]


class UpdateFormAttributes(TypedDict, total=False):
    definition: WebFormDefinitionParam | InAppFormDefinitionParam | None
    name: str | None
