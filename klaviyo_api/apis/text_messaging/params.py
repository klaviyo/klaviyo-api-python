# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class CreateTextMessagingConfigurationAttributes(TypedDict, total=False):
    org_prefix: Required[str]


class TollFreeSenderDetailsParam(TypedDict, total=False):
    country: Required[Literal["CA", "US"]]


class AddressParam(TypedDict, total=False):
    street_address_1: Required[str]
    city: Required[str]
    region: Required[str]
    postal_code: Required[str]
    country: Required[str]
    street_address_2: str | None


class TollFreeRegistrationDetailsAttributesParam(TypedDict, total=False):
    first_name: Required[str]
    last_name: Required[str]
    phone_number: Required[str]
    email: Required[str]
    address: Required[AddressParam]
    business_type: Required[
        Literal[
            "GOVERNMENT",
            "NON_PROFIT",
            "PRIVATE_PROFIT",
            "PUBLIC_PROFIT",
            "SOLE_PROPRIETOR",
        ]
    ]
    business_name: Required[str]
    business_website: Required[str]
    doing_business_as: str | None
    business_registration_country: str | None
    business_registration_authority: (
        Literal[
            "ABN",
            "ACN",
            "BRN",
            "CBN",
            "CIF",
            "CNPJ",
            "CRN",
            "EIN",
            "NEQ",
            "NIF",
            "NZBN",
            "OTHER",
            "PROVINCIAL_NUMBER",
            "SIREN",
            "SIRET",
            "UID",
            "USt-IdNr",
            "VAT",
        ]
        | None
    )
    business_registration_number: str | None
    privacy_policy_url: str | None
    terms_of_service_url: str | None


class TollFreeRegistrationDetailsResourceObjectParam(TypedDict, total=False):
    type: Literal["text-messaging-sender-registration"]
    attributes: Required[TollFreeRegistrationDetailsAttributesParam]


class TextMessagingSenderCreateQueryTextMessagingSenderRegistrationParam(
    TypedDict, total=False
):
    """Toll-free verification submitted with the new sender."""

    data: Required[TollFreeRegistrationDetailsResourceObjectParam]


CreateTextMessagingSenderAttributes = TypedDict(
    "CreateTextMessagingSenderAttributes",
    {
        "sender_type": "Required[Literal['alpha', 'long_code', 'short_code', 'toll_free', 'vanity_short_code']]",
        "sender_details": "Required[TollFreeSenderDetailsParam]",
        "text-messaging-sender-registration": "Required[TextMessagingSenderCreateQueryTextMessagingSenderRegistrationParam]",
        "forwarding_number": "str | None",
    },
    total=False,
)


class CreateTextMessagingSenderRegistrationAttributes(TypedDict, total=False):
    first_name: Required[str]
    last_name: Required[str]
    phone_number: Required[str]
    email: Required[str]
    address: Required[AddressParam]
    business_name: Required[str]
    business_website: Required[str]
    business_type: Required[
        Literal[
            "GOVERNMENT",
            "NON_PROFIT",
            "PRIVATE_PROFIT",
            "PUBLIC_PROFIT",
            "SOLE_PROPRIETOR",
        ]
    ]
    doing_business_as: str | None
    business_registration_country: str | None
    business_registration_authority: (
        Literal[
            "ABN",
            "ACN",
            "BRN",
            "CBN",
            "CIF",
            "CNPJ",
            "CRN",
            "EIN",
            "NEQ",
            "NIF",
            "NZBN",
            "OTHER",
            "PROVINCIAL_NUMBER",
            "SIREN",
            "SIRET",
            "UID",
            "USt-IdNr",
            "VAT",
        ]
        | None
    )
    business_registration_number: str | None
    privacy_policy_url: str | None
    terms_of_service_url: str | None


CreateTextMessagingSenderRegistrationRelationships = TypedDict(
    "CreateTextMessagingSenderRegistrationRelationships",
    {"text-messaging-sender": "Required[str]"},
    total=False,
)
