from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class Address(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    street_address_1: Annotated[
        str, Field(description="Street address line 1.", examples=["125 Summer Street"])
    ]
    city: Annotated[str, Field(description="City.", examples=["Boston"])]
    region: Annotated[
        str, Field(description="State, province, or region.", examples=["MA"])
    ]
    postal_code: Annotated[str, Field(description="Postal code.", examples=["02110"])]
    country: Annotated[
        str,
        Field(
            description="ISO 3166-1 alpha-2 country code for the business address.",
            examples=["US"],
        ),
    ]
    street_address_2: Annotated[
        str | None, Field(description="Street address line 2.", examples=["Suite 400"])
    ] = None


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


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class Failure(KlaviyoModel):
    detail: Annotated[
        str, Field(description="Human-readable description of the failure.")
    ]


class Links(KlaviyoModel):
    self: str


class PostTextMessagingConfigurationResponseStatus(OpenStrEnum):
    """
    The lifecycle status of this text messaging configuration.
    """

    active = "active"
    disabled = "disabled"


class PostTextMessagingConfigurationResponseAttributes(KlaviyoModel):
    org_prefix: Annotated[
        str,
        Field(
            description="Branding prefix prepended to outbound messages for sender identification, as saved with any HTML removed. Up to 50 characters.",
            examples=["Acme"],
        ),
    ]
    opt_out_language: Annotated[
        str,
        Field(description="Opt-out instruction text appended to outbound messages."),
    ]
    status: Annotated[
        PostTextMessagingConfigurationResponseStatus,
        Field(
            description="The lifecycle status of this text messaging configuration.",
            title="PostTextMessagingConfigurationResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the configuration was created.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the configuration was last updated.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]


class PostTextMessagingSenderRegistrationResponseStatus(OpenStrEnum):
    """
    The lifecycle status of this sender registration.
    """

    action_required = "action_required"
    approved = "approved"
    in_review = "in_review"
    rejected = "rejected"


class PostTextMessagingSenderRegistrationResponseAttributes(KlaviyoModel):
    status: Annotated[
        PostTextMessagingSenderRegistrationResponseStatus,
        Field(
            description="The lifecycle status of this sender registration.",
            title="PostTextMessagingSenderRegistrationResponseStatus",
        ),
    ]
    failures: Annotated[
        list[Failure], Field(description="Failures recorded against this registration.")
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the registration was created.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the registration was last updated.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    submitted_at: Annotated[
        AwareDatetime | None,
        Field(
            description="ISO8601 timestamp when the registration was submitted. Null until the customer submits the registration.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    decided_at: Annotated[
        AwareDatetime | None,
        Field(
            description="ISO8601 timestamp when the registration was approved or rejected. Null until the carrier returns a decision.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostTextMessagingSenderResponseSenderType(OpenStrEnum):
    """
    The kind of sender (e.g. toll-free, short-code, long-code, alpha).
    """

    alpha = "alpha"
    long_code = "long_code"
    short_code = "short_code"
    toll_free = "toll_free"
    vanity_short_code = "vanity_short_code"


class PostTextMessagingSenderResponseStatus(OpenStrEnum):
    """
    The lifecycle status of this sender.
    """

    active = "active"
    pending_registration = "pending_registration"
    registering = "registering"
    registration_failed = "registration_failed"
    suspended = "suspended"


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class TextMessagingConfigurationCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    org_prefix: Annotated[
        str,
        Field(
            description="Branding prefix prepended to outbound messages for sender identification. Up to 50 characters. HTML is removed before the prefix is saved. A prefix that is empty once HTML is removed, or that contains a link, is rejected with `invalid_org_prefix`, unless the account is approved to use links in its prefix.",
            examples=["Acme"],
        ),
    ]


class TextMessagingConfigurationResponseAttributes(KlaviyoModel):
    org_prefix: Annotated[
        str,
        Field(
            description="Branding prefix prepended to outbound messages for sender identification, as saved with any HTML removed. Up to 50 characters.",
            examples=["Acme"],
        ),
    ]
    opt_out_language: Annotated[
        str,
        Field(description="Opt-out instruction text appended to outbound messages."),
    ]
    status: Annotated[
        PostTextMessagingConfigurationResponseStatus,
        Field(
            description="The lifecycle status of this text messaging configuration.",
            title="TextMessagingConfigurationResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the configuration was created.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the configuration was last updated.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]


class TextMessagingConfigurationResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-configuration"],
        Field(title="TextMessagingConfigurationEnum"),
    ] = "text-messaging-configuration"
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this text messaging configuration."
        ),
    ]
    attributes: Annotated[
        TextMessagingConfigurationResponseAttributes,
        Field(title="TextMessagingConfigurationResponseAttributes"),
    ]
    links: Links


class TextMessagingSenderCreateQuerySenderType(StrEnum):
    """
    The kind of sender to create. Must be `toll_free` in v1.
    """

    alpha = "alpha"
    long_code = "long_code"
    short_code = "short_code"
    toll_free = "toll_free"
    vanity_short_code = "vanity_short_code"


class TextMessagingSenderEnum(RootModel[Literal["text-messaging-sender"]]):
    root: Annotated[
        Literal["text-messaging-sender"], Field(title="TextMessagingSenderEnum")
    ]


class TextMessagingSenderRegistrationCreateQueryBusinessType(StrEnum):
    """
    Legal structure of the business.
    """

    government = "GOVERNMENT"
    non_profit = "NON_PROFIT"
    private_profit = "PRIVATE_PROFIT"
    public_profit = "PUBLIC_PROFIT"
    sole_proprietor = "SOLE_PROPRIETOR"


class TextMessagingSenderRegistrationCreateQueryBusinessRegistrationAuthority(StrEnum):
    """
    Authority that issued the business registration number. Required unless the business is a sole proprietor without a registration number.
    """

    abn = "ABN"
    acn = "ACN"
    brn = "BRN"
    cbn = "CBN"
    cif = "CIF"
    cnpj = "CNPJ"
    crn = "CRN"
    ein = "EIN"
    neq = "NEQ"
    nif = "NIF"
    nzbn = "NZBN"
    other = "OTHER"
    provincial_number = "PROVINCIAL_NUMBER"
    siren = "SIREN"
    siret = "SIRET"
    uid = "UID"
    ust_idnr = "USt-IdNr"
    vat = "VAT"


class TextMessagingSenderRegistrationCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    first_name: Annotated[
        str, Field(description="Contact first name.", examples=["Jane"])
    ]
    last_name: Annotated[str, Field(description="Contact last name.", examples=["Doe"])]
    phone_number: Annotated[
        str,
        Field(
            description="Contact phone number in E.164 format.",
            examples=["+15551234567"],
        ),
    ]
    email: Annotated[
        str, Field(description="Contact email address.", examples=["jane@example.com"])
    ]
    address: Annotated[
        Address, Field(description="Business postal address for the registration.")
    ]
    business_name: Annotated[
        str, Field(description="Legal business name.", examples=["Acme Corp"])
    ]
    business_website: Annotated[
        str,
        Field(
            description="Public website URL for the business.",
            examples=["https://acme.example.com"],
        ),
    ]
    business_type: Annotated[
        TextMessagingSenderRegistrationCreateQueryBusinessType,
        Field(
            description="Legal structure of the business.",
            title="TextMessagingSenderRegistrationCreateQueryBusinessType",
        ),
    ]
    doing_business_as: Annotated[
        str | None,
        Field(description="DBA name if different from the legal business name."),
    ] = None
    business_registration_country: Annotated[
        str | None,
        Field(
            description="ISO 3166-1 alpha-2 country in which the business is registered. Required for all businesses, including a sole proprietor omitting the registration authority and number.",
            examples=["US"],
        ),
    ] = None
    business_registration_authority: Annotated[
        TextMessagingSenderRegistrationCreateQueryBusinessRegistrationAuthority | None,
        Field(
            description="Authority that issued the business registration number. Required unless the business is a sole proprietor without a registration number.",
            title="TextMessagingSenderRegistrationCreateQueryBusinessRegistrationAuthority",
        ),
    ] = None
    business_registration_number: Annotated[
        str | None,
        Field(
            description="Business registration number. Required unless the business is a sole proprietor."
        ),
    ] = None
    privacy_policy_url: Annotated[
        str | None,
        Field(
            description="Public URL of the business's privacy policy. If omitted, the URL saved in the company's SMS disclosure settings is used. The request is rejected when neither is available.",
            examples=["https://acme.example.com/privacy"],
        ),
    ] = None
    terms_of_service_url: Annotated[
        str | None,
        Field(
            description="Public URL of the business's terms of service. If omitted, the URL saved in the company's SMS disclosure settings is used. The request is rejected when neither is available.",
            examples=["https://acme.example.com/terms"],
        ),
    ] = None


class TextMessagingSenderResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-sender"], Field(title="TextMessagingSenderEnum")
    ] = "text-messaging-sender"
    id: str


class TextMessagingSenderRegistrationCreateQueryRelationshipsTextMessagingSender(
    KlaviyoModel
):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        TextMessagingSenderResourceIdentifier,
        Field(title="TextMessagingSenderResourceIdentifier"),
    ]


class TextMessagingSenderRegistrationCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    text_messaging_sender: Annotated[
        TextMessagingSenderRegistrationCreateQueryRelationshipsTextMessagingSender,
        Field(
            alias="text-messaging-sender",
            title="TextMessagingSenderRegistrationCreateQueryRelationshipsTextMessagingSender",
        ),
    ]


class TextMessagingSenderRegistrationEnum(
    RootModel[Literal["text-messaging-sender-registration"]]
):
    root: Annotated[
        Literal["text-messaging-sender-registration"],
        Field(title="TextMessagingSenderRegistrationEnum"),
    ]


class TextMessagingSenderRegistrationResponseAttributes(KlaviyoModel):
    status: Annotated[
        PostTextMessagingSenderRegistrationResponseStatus,
        Field(
            description="The lifecycle status of this sender registration.",
            title="TextMessagingSenderRegistrationResponseStatus",
        ),
    ]
    failures: Annotated[
        list[Failure], Field(description="Failures recorded against this registration.")
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the registration was created.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the registration was last updated.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    submitted_at: Annotated[
        AwareDatetime | None,
        Field(
            description="ISO8601 timestamp when the registration was submitted. Null until the customer submits the registration.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    decided_at: Annotated[
        AwareDatetime | None,
        Field(
            description="ISO8601 timestamp when the registration was approved or rejected. Null until the carrier returns a decision.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class TextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender(
    KlaviyoModel
):
    data: Annotated[
        TextMessagingSenderResponseResource
        | TextMessagingSenderResourceIdentifier
        | None,
        Field(title="TextMessagingSenderResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TextMessagingSenderRegistrationResponseRelationships(KlaviyoModel):
    text_messaging_sender: Annotated[
        TextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender | None,
        Field(
            alias="text-messaging-sender",
            title="TextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender",
        ),
    ] = None


class TextMessagingSenderRegistrationResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-sender-registration"],
        Field(title="TextMessagingSenderRegistrationEnum"),
    ] = "text-messaging-sender-registration"
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this sender registration.",
            examples=["01HX2Z8RG7Y4PWFQK3V0M5N1C8"],
        ),
    ]
    attributes: Annotated[
        TextMessagingSenderRegistrationResponseAttributes,
        Field(title="TextMessagingSenderRegistrationResponseAttributes"),
    ]
    relationships: Annotated[
        TextMessagingSenderRegistrationResponseRelationships | None,
        Field(title="TextMessagingSenderRegistrationResponseRelationships"),
    ] = None
    links: Links


class TextMessagingSenderRegistrationResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-sender-registration"],
        Field(title="TextMessagingSenderRegistrationEnum"),
    ]
    id: str


class TextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration(
    KlaviyoModel
):
    data: Annotated[
        TextMessagingSenderRegistrationResponseResource
        | TextMessagingSenderRegistrationResourceIdentifier
        | None,
        Field(title="TextMessagingSenderRegistrationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TextMessagingSenderResponseRelationships(KlaviyoModel):
    text_messaging_sender_registration: Annotated[
        TextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration | None,
        Field(
            alias="text-messaging-sender-registration",
            title="TextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration",
        ),
    ] = None


class TollFreeRegistrationDetailsAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    first_name: Annotated[
        str, Field(description="Contact first name.", examples=["Jane"])
    ]
    last_name: Annotated[str, Field(description="Contact last name.", examples=["Doe"])]
    phone_number: Annotated[
        str,
        Field(
            description="Contact phone number in E.164 format.",
            examples=["+15551234567"],
        ),
    ]
    email: Annotated[
        str, Field(description="Contact email address.", examples=["jane@example.com"])
    ]
    address: Annotated[
        Address, Field(description="Business postal address for the registration.")
    ]
    business_type: Annotated[
        TextMessagingSenderRegistrationCreateQueryBusinessType,
        Field(
            description="Legal structure of the business.",
            title="TollFreeRegistrationDetailsBusinessType",
        ),
    ]
    business_name: Annotated[
        str, Field(description="Legal business name.", examples=["Acme Corp"])
    ]
    business_website: Annotated[
        str,
        Field(
            description="Public website URL for the business.",
            examples=["https://acme.example.com"],
        ),
    ]
    doing_business_as: Annotated[
        str | None,
        Field(description="DBA name if different from the legal business name."),
    ] = None
    business_registration_country: Annotated[
        str | None,
        Field(
            description="ISO 3166-1 alpha-2 country in which the business is registered. Required for all businesses, including a sole proprietor omitting the registration authority and number.",
            examples=["US"],
        ),
    ] = None
    business_registration_authority: Annotated[
        TextMessagingSenderRegistrationCreateQueryBusinessRegistrationAuthority | None,
        Field(
            description="Authority that issued the business registration number. Required unless the business is a sole proprietor without a registration number.",
            title="TollFreeRegistrationDetailsBusinessRegistrationAuthority",
        ),
    ] = None
    business_registration_number: Annotated[
        str | None,
        Field(
            description="Business registration number. Required unless the business is a sole proprietor."
        ),
    ] = None
    privacy_policy_url: Annotated[
        str | None,
        Field(
            description="Public URL of the business's privacy policy. If omitted, the URL saved in the company's SMS disclosure settings is used. The request is rejected when neither is available.",
            examples=["https://acme.example.com/privacy"],
        ),
    ] = None
    terms_of_service_url: Annotated[
        str | None,
        Field(
            description="Public URL of the business's terms of service. If omitted, the URL saved in the company's SMS disclosure settings is used. The request is rejected when neither is available.",
            examples=["https://acme.example.com/terms"],
        ),
    ] = None


class TollFreeRegistrationDetailsResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["text-messaging-sender-registration"],
        Field(title="TextMessagingSenderRegistrationEnum"),
    ] = "text-messaging-sender-registration"
    attributes: Annotated[
        TollFreeRegistrationDetailsAttributes,
        Field(title="TollFreeRegistrationDetailsAttributes"),
    ]


class TollFreeSenderDetailsCountry(StrEnum):
    """
    ISO 3166-1 alpha-2 country code for the sender. Supported values: `US` and `CA`.
    """

    ca = "CA"
    us = "US"


class TollFreeSenderDetails(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    country: Annotated[
        TollFreeSenderDetailsCountry,
        Field(
            description="ISO 3166-1 alpha-2 country code for the sender. Supported values: `US` and `CA`.",
            examples=["US"],
            title="TollFreeSenderDetailsCountry",
        ),
    ]


class TollFreeSenderResponseDetails(KlaviyoModel):
    country: Annotated[
        str,
        Field(
            description="ISO 3166-1 alpha-2 country code the sender is provisioned in.",
            examples=["US"],
        ),
    ]


class GetTextMessagingConfigurationResponse(KlaviyoModel):
    data: TextMessagingConfigurationResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTextMessagingSenderMessagingSenderRegistrationRelationshipResponse(
    KlaviyoModel
):
    data: Annotated[
        TextMessagingSenderRegistrationResourceIdentifier,
        Field(title="TextMessagingSenderRegistrationResourceIdentifier"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTextMessagingConfigurationResponseData(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-configuration"],
        Field(title="TextMessagingConfigurationEnum"),
    ] = "text-messaging-configuration"
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this text messaging configuration."
        ),
    ]
    attributes: Annotated[
        PostTextMessagingConfigurationResponseAttributes,
        Field(title="PostTextMessagingConfigurationResponseAttributes"),
    ]
    links: Links


class PostTextMessagingConfigurationResponse(KlaviyoModel):
    data: Annotated[
        PostTextMessagingConfigurationResponseData,
        Field(title="PostTextMessagingConfigurationResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender(
    TextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender
):
    pass


class PostTextMessagingSenderRegistrationResponseRelationships(KlaviyoModel):
    text_messaging_sender: Annotated[
        PostTextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender
        | None,
        Field(
            alias="text-messaging-sender",
            title="PostTextMessagingSenderRegistrationResponseRelationshipsTextMessagingSender",
        ),
    ] = None


class PostTextMessagingSenderRegistrationResponseData(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-sender-registration"],
        Field(title="TextMessagingSenderRegistrationEnum"),
    ] = "text-messaging-sender-registration"
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this sender registration.",
            examples=["01HX2Z8RG7Y4PWFQK3V0M5N1C8"],
        ),
    ]
    attributes: Annotated[
        PostTextMessagingSenderRegistrationResponseAttributes,
        Field(title="PostTextMessagingSenderRegistrationResponseAttributes"),
    ]
    relationships: Annotated[
        PostTextMessagingSenderRegistrationResponseRelationships | None,
        Field(title="PostTextMessagingSenderRegistrationResponseRelationships"),
    ] = None
    links: Links


class PostTextMessagingSenderResponseAttributes(KlaviyoModel):
    sender_type: Annotated[
        PostTextMessagingSenderResponseSenderType,
        Field(
            description="The kind of sender (e.g. toll-free, short-code, long-code, alpha).",
            title="PostTextMessagingSenderResponseSenderType",
        ),
    ]
    sender_details: Annotated[
        TollFreeSenderResponseDetails,
        Field(description="Attributes specific to the sender's type."),
    ]
    status: Annotated[
        PostTextMessagingSenderResponseStatus,
        Field(
            description="The lifecycle status of this sender.",
            title="PostTextMessagingSenderResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the sender was created.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    forwarding_number: Annotated[
        str | None,
        Field(
            description="E.164 phone number inbound voice calls are forwarded to. Null when no forwarding is configured."
        ),
    ] = None
    sender_identifier: Annotated[
        str | None,
        Field(
            description="The sender's outbound address — E.164 phone number for phone-number senders. Null while the sender is still pending registration.",
            examples=["+18005551234"],
        ),
    ] = None


class PostTextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration(
    TextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration
):
    pass


class PostTextMessagingSenderResponseRelationships(KlaviyoModel):
    text_messaging_sender_registration: Annotated[
        PostTextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration
        | None,
        Field(
            alias="text-messaging-sender-registration",
            title="PostTextMessagingSenderResponseRelationshipsTextMessagingSenderRegistration",
        ),
    ] = None


class PostTextMessagingSenderResponseData(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-sender"], Field(title="TextMessagingSenderEnum")
    ] = "text-messaging-sender"
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this text-messaging sender.",
            examples=["01HX2Z8RG7Y4PWFQK3V0M5N1B7"],
        ),
    ]
    attributes: Annotated[
        PostTextMessagingSenderResponseAttributes,
        Field(title="PostTextMessagingSenderResponseAttributes"),
    ]
    relationships: Annotated[
        PostTextMessagingSenderResponseRelationships | None,
        Field(title="PostTextMessagingSenderResponseRelationships"),
    ] = None
    links: Links


class PostTextMessagingSenderResponse(KlaviyoModel):
    data: Annotated[
        PostTextMessagingSenderResponseData,
        Field(title="PostTextMessagingSenderResponseData"),
    ]
    included: list[TextMessagingSenderRegistrationResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class TextMessagingConfigurationCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["text-messaging-configuration"],
        Field(title="TextMessagingConfigurationEnum"),
    ] = "text-messaging-configuration"
    attributes: Annotated[
        TextMessagingConfigurationCreateQueryAttributes,
        Field(title="TextMessagingConfigurationCreateQueryAttributes"),
    ]


class TextMessagingSenderCreateQueryTextMessagingSenderRegistration(KlaviyoModel):
    """
    Toll-free verification submitted with the new sender.
    """

    model_config = ConfigDict(extra="forbid")
    data: TollFreeRegistrationDetailsResource


class TextMessagingSenderCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    sender_type: Annotated[
        TextMessagingSenderCreateQuerySenderType,
        Field(
            description="The kind of sender to create. Must be `toll_free` in v1.",
            title="TextMessagingSenderCreateQuerySenderType",
        ),
    ]
    sender_details: Annotated[
        TollFreeSenderDetails,
        Field(description="Attributes specific to the requested `sender_type`."),
    ]
    text_messaging_sender_registration: Annotated[
        TextMessagingSenderCreateQueryTextMessagingSenderRegistration,
        Field(
            alias="text-messaging-sender-registration",
            description="Toll-free verification submitted with the new sender.",
            title="TextMessagingSenderCreateQueryTextMessagingSenderRegistration",
        ),
    ]
    forwarding_number: Annotated[
        str | None,
        Field(
            description="E.164 phone number to forward inbound voice calls to. Optional.",
            examples=["+15557654321"],
        ),
    ] = None


class TextMessagingSenderCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["text-messaging-sender"], Field(title="TextMessagingSenderEnum")
    ] = "text-messaging-sender"
    attributes: Annotated[
        TextMessagingSenderCreateQueryAttributes,
        Field(title="TextMessagingSenderCreateQueryAttributes"),
    ]


class TextMessagingSenderRegistrationCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["text-messaging-sender-registration"],
        Field(title="TextMessagingSenderRegistrationEnum"),
    ] = "text-messaging-sender-registration"
    attributes: Annotated[
        TextMessagingSenderRegistrationCreateQueryAttributes,
        Field(title="TextMessagingSenderRegistrationCreateQueryAttributes"),
    ]
    relationships: Annotated[
        TextMessagingSenderRegistrationCreateQueryRelationships,
        Field(title="TextMessagingSenderRegistrationCreateQueryRelationships"),
    ]


class TextMessagingSenderResponseAttributes(KlaviyoModel):
    sender_type: Annotated[
        PostTextMessagingSenderResponseSenderType,
        Field(
            description="The kind of sender (e.g. toll-free, short-code, long-code, alpha).",
            title="TextMessagingSenderResponseSenderType",
        ),
    ]
    sender_details: Annotated[
        TollFreeSenderResponseDetails,
        Field(description="Attributes specific to the sender's type."),
    ]
    status: Annotated[
        PostTextMessagingSenderResponseStatus,
        Field(
            description="The lifecycle status of this sender.",
            title="TextMessagingSenderResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO8601 timestamp when the sender was created.",
            examples=["2026-05-19T14:30:00Z"],
        ),
    ]
    forwarding_number: Annotated[
        str | None,
        Field(
            description="E.164 phone number inbound voice calls are forwarded to. Null when no forwarding is configured."
        ),
    ] = None
    sender_identifier: Annotated[
        str | None,
        Field(
            description="The sender's outbound address — E.164 phone number for phone-number senders. Null while the sender is still pending registration.",
            examples=["+18005551234"],
        ),
    ] = None


class TextMessagingSenderResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["text-messaging-sender"], Field(title="TextMessagingSenderEnum")
    ] = "text-messaging-sender"
    id: Annotated[
        str,
        Field(
            description="The unique identifier for this text-messaging sender.",
            examples=["01HX2Z8RG7Y4PWFQK3V0M5N1B7"],
        ),
    ]
    attributes: Annotated[
        TextMessagingSenderResponseAttributes,
        Field(title="TextMessagingSenderResponseAttributes"),
    ]
    relationships: Annotated[
        TextMessagingSenderResponseRelationships | None,
        Field(title="TextMessagingSenderResponseRelationships"),
    ] = None
    links: Links


class GetTextMessagingSenderRegistrationResponse(KlaviyoModel):
    data: TextMessagingSenderRegistrationResponseResource
    included: list[TextMessagingSenderResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTextMessagingSenderResponseCollection(KlaviyoModel):
    data: list[TextMessagingSenderResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[TextMessagingSenderRegistrationResponseResource] | None = None


class GetTextMessagingSenderResponse(KlaviyoModel):
    data: TextMessagingSenderResponseResource
    included: list[TextMessagingSenderRegistrationResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTextMessagingSenderRegistrationResponse(KlaviyoModel):
    data: Annotated[
        PostTextMessagingSenderRegistrationResponseData,
        Field(title="PostTextMessagingSenderRegistrationResponseData"),
    ]
    included: list[TextMessagingSenderResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class TextMessagingConfigurationCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TextMessagingConfigurationCreateQueryResource


class TextMessagingSenderCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TextMessagingSenderCreateQueryResource


class TextMessagingSenderRegistrationCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TextMessagingSenderRegistrationCreateQueryResource
