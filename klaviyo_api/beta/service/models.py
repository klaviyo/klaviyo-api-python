from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class CustomerRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        str | None,
        Field(description="Customer's email address.", examples=["jane@example.com"]),
    ] = None
    first_name: Annotated[
        str | None, Field(description="Customer's first name.", examples=["Jane"])
    ] = None
    last_name: Annotated[
        str | None, Field(description="Customer's last name.", examples=["Doe"])
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Customer's phone number in E.164 format.",
            examples=["+15555550123"],
        ),
    ] = None


class Links(KlaviyoModel):
    self: str


class ProfileResourceName(RootModel[Literal["profile"]]):
    root: Annotated[Literal["profile"], Field(title="ProfileResourceName")]


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ServiceMessageAttachmentRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    url: Annotated[
        str,
        Field(
            description="An `https://` URL to fetch the file from. Alternatively, a base64-encoded data URI (`data:<type>;base64,...`).",
            examples=["https://www.example.com/receipt.pdf"],
        ),
    ]


class ServiceMessageAttachmentResponse(KlaviyoModel):
    url: Annotated[
        str,
        Field(
            description="URL to download the file. Expires 10 minutes after it is returned.",
            examples=["https://www.example.com/attachments/01J.../receipt.pdf"],
        ),
    ]
    file_name: Annotated[
        str, Field(description="Name of the file.", examples=["receipt.pdf"])
    ]
    content_type: Annotated[
        str, Field(description="MIME type of the file.", examples=["application/pdf"])
    ]
    file_size: Annotated[
        int | None,
        Field(description="Size of the file in bytes, if known.", examples=[48213]),
    ] = None


class ServiceMessageCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    content: Annotated[
        str, Field(description="The message.", examples=["Your order shipped today."])
    ]
    attachments: Annotated[
        list[ServiceMessageAttachmentRequestRequest] | None,
        Field(
            description="Files to attach, up to 10. A rep's reply can only carry files the ticket's channel can send."
        ),
    ] = None


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileResourceName")] = "profile"
    id: str


class ServiceMessageCreateRequestRequestRelationshipsProfile(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[ProfileResourceIdentifier, Field(title="ProfileResourceIdentifier")]


class ServiceMessageResponseAuthorType(OpenStrEnum):
    """
    Who wrote the message.
    """

    customer = "customer"
    human_agent = "human-agent"
    ai_agent = "ai-agent"
    automation = "automation"


class ServiceMessageResponse(KlaviyoModel):
    author_type: Annotated[
        ServiceMessageResponseAuthorType,
        Field(
            description="Who wrote the message.",
            examples=["human-agent"],
            title="ServiceMessageResponseAuthorType",
        ),
    ]
    channel: Annotated[
        str, Field(description="Channel the message was sent on.", examples=["email"])
    ]
    content: Annotated[
        str,
        Field(description="Message content.", examples=["Your order shipped today."]),
    ]
    text: Annotated[
        str,
        Field(
            description="Message content as plain text, with any HTML or markdown removed.",
            examples=["Your order shipped today."],
        ),
    ]
    attachments: Annotated[
        list[ServiceMessageAttachmentResponse] | None,
        Field(description="Files attached to the message.", validate_default=True),
    ] = []
    created: Annotated[
        AwareDatetime,
        Field(
            description="Date and time when the message was sent.",
            examples=["2026-10-01T12:00:00+00:00"],
        ),
    ]


class ServiceMessageResponseRelationshipsProfile(KlaviyoModel):
    data: Annotated[
        ProfileResourceIdentifier | None, Field(title="ProfileResourceIdentifier")
    ] = None


class ServiceMessageResponseIdOnlyData(KlaviyoModel):
    type: Annotated[
        Literal["service-message"], Field(title="ServiceMessageResourceName")
    ]
    id: Annotated[
        str, Field(description="Service message identifier.", examples=["48213907"])
    ]
    links: Links


class ServiceMessageResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[ServiceMessageResponseIdOnlyData]
    links: CollectionLinks | None = None


class ServiceNoteCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    content: Annotated[
        str, Field(description="Note content.", examples=["Refund approved."])
    ]


class ServiceNoteResponse(KlaviyoModel):
    content: Annotated[
        str, Field(description="Note content.", examples=["Refund approved."])
    ]
    created: Annotated[
        AwareDatetime,
        Field(
            description="Date and time when the note was written.",
            examples=["2026-10-01T12:00:00+00:00"],
        ),
    ]


class ServiceNoteResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["service-note"], Field(title="ServiceNoteResourceName")]
    id: Annotated[str, Field(description="Service note identifier.", examples=["7"])]
    links: Links


class ServiceNoteResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[ServiceNoteResponseIdOnlyData]
    links: CollectionLinks | None = None


class ServiceOfficeHoursInterval(KlaviyoModel):
    start: Annotated[
        str, Field(description="Opening time, as `HH:MM`.", examples=["09:00"])
    ]
    end: Annotated[
        str,
        Field(
            description="Closing time, as `HH:MM`. Must be after `start`.",
            examples=["17:00"],
        ),
    ]


class ServiceOfficeHoursIntervalRequest(ServiceOfficeHoursInterval):
    pass


class ServiceTeamResourceName(RootModel[Literal["service-team"]]):
    root: Annotated[Literal["service-team"], Field(title="ServiceTeamResourceName")]


class ServiceTeamResponse(KlaviyoModel):
    name: Annotated[
        str,
        Field(
            description="Team name. Unique within the account.", examples=["Returns"]
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="Optional description of the team.",
            examples=["Handles returns and exchanges."],
        ),
    ] = None
    created: Annotated[
        AwareDatetime,
        Field(
            description="Date and time when the team was created.",
            examples=["2026-10-01T12:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="Date and time when the team was last updated.",
            examples=["2026-10-02T12:00:00+00:00"],
        ),
    ]


class ServiceTicketBulkImportJobResponseStatus(OpenStrEnum):
    """
    Status of the job.
    """

    queued = "queued"
    processing = "processing"
    complete = "complete"


class ServiceTicketCSATAnswer(KlaviyoModel):
    question: Annotated[str, Field(description="The CSAT question.")]
    rating: Annotated[
        int | None, Field(description="Rating the customer gave, if any.")
    ] = None
    answer: Annotated[
        str | None, Field(description="Text the customer wrote, if any.")
    ] = None


class ServiceTicketCSATResponseCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    question: Annotated[
        str,
        Field(
            description="The CSAT question the customer answered.",
            examples=["How did we do?"],
        ),
    ]
    rating: Annotated[
        int, Field(description="The customer's rating, from 1 to 5.", examples=[5])
    ]
    answer: Annotated[
        str | None,
        Field(
            description="The customer's written feedback, if any.", examples=["Great"]
        ),
    ] = None


class ServiceTicketCSATResponseResponse(KlaviyoModel):
    rating: Annotated[
        float, Field(description="Overall rating from 1 to 5.", examples=[4])
    ]
    answers: Annotated[
        list[ServiceTicketCSATAnswer],
        Field(description="Answers to the CSAT questions."),
    ]
    submitted: Annotated[
        AwareDatetime,
        Field(
            description="Date and time when the response was submitted.",
            examples=["2026-10-02T12:00:00+00:00"],
        ),
    ]


class ServiceTicketCSATSurveyQuestionType(OpenStrEnum):
    """
    What the question asks for.
    """

    rating = "rating"
    text = "text"
    text_and_rating = "text_and_rating"


class ServiceTicketCSATSurveyQuestion(KlaviyoModel):
    question: Annotated[str, Field(description="Question shown to the customer.")]
    type: Annotated[
        ServiceTicketCSATSurveyQuestionType,
        Field(
            description="What the question asks for.",
            title="ServiceTicketCSATSurveyQuestionType",
        ),
    ]
    placeholder: Annotated[
        str | None, Field(description="Placeholder text for the answer box, if any.")
    ] = None


class ServiceTicketCSATSurveyResponseStyle(OpenStrEnum):
    """
    How the survey is shown to customers.
    """

    basic = "basic"
    rich = "rich"


class ServiceTicketCSATSurveyResponseIcon(OpenStrEnum):
    """
    Rating icons, for a `rich` survey.
    """

    emoji = "emoji"
    flat = "flat"
    stars = "stars"


class ServiceTicketCSATSurveyResponse(KlaviyoModel):
    enabled: Annotated[
        bool,
        Field(description="Whether customers are sent the survey.", examples=[True]),
    ]
    style: Annotated[
        ServiceTicketCSATSurveyResponseStyle,
        Field(
            description="How the survey is shown to customers.",
            examples=["basic"],
            title="ServiceTicketCSATSurveyResponseStyle",
        ),
    ]
    icon: Annotated[
        ServiceTicketCSATSurveyResponseIcon | None,
        Field(
            description="Rating icons, for a `rich` survey.",
            examples=["stars"],
            title="ServiceTicketCSATSurveyResponseIcon",
        ),
    ] = None
    questions: Annotated[
        list[ServiceTicketCSATSurveyQuestion],
        Field(
            description="The survey's questions. A CSAT response answers each by its `question` text."
        ),
    ]


class ServiceTicketCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    content: Annotated[
        str,
        Field(
            description="The customer's first message, such as a contact form submission. It goes to your support team, not to Customer Agent.",
            examples=["Where is my order?"],
        ),
    ]
    skip_outbound_delivery: Annotated[
        bool,
        Field(
            description="Store the ticket's messages without sending them to the customer, for when you deliver them yourself."
        ),
    ] = False
    customer: Annotated[
        CustomerRequest | None,
        Field(
            description="Contact details for the customer. Support replies reach them by email, so send `email` here or a `profile`.",
            title="ServiceTicketCreateRequestRequestCustomer",
        ),
    ] = None


class ServiceTicketCreateRequestRequestRelationshipsProfile(
    ServiceMessageCreateRequestRequestRelationshipsProfile
):
    pass


class ServiceTicketCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[
        ServiceTicketCreateRequestRequestRelationshipsProfile | None,
        Field(title="ServiceTicketCreateRequestRequestRelationshipsProfile"),
    ] = None


class ServiceTicketImportAttachmentRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    url: Annotated[
        str,
        Field(
            description="An `https://` URL to download the file from. It must work without signing in, and stay valid until the job has downloaded it.",
            examples=["https://www.example.com/receipt.pdf"],
        ),
    ]


class ServiceTicketImportFailedAttachmentReason(OpenStrEnum):
    """
    `download-failed` when the URL couldn't be downloaded, `too-large`, `unsupported-type`, or `error`.
    """

    download_failed = "download-failed"
    too_large = "too-large"
    unsupported_type = "unsupported-type"
    error = "error"


class ServiceTicketImportFailedAttachment(KlaviyoModel):
    ticket_external_id: Annotated[
        str, Field(description="The ticket's `external_id`.", examples=["48213"])
    ]
    message_external_id: Annotated[
        str, Field(description="The message's `external_id`.", examples=["48213-1"])
    ]
    url: Annotated[
        str,
        Field(
            description="The file's URL.",
            examples=["https://www.example.com/receipt.pdf"],
        ),
    ]
    reason: Annotated[
        ServiceTicketImportFailedAttachmentReason,
        Field(
            description="`download-failed` when the URL couldn't be downloaded, `too-large`, `unsupported-type`, or `error`.",
            examples=["download-failed"],
            title="ServiceTicketImportFailedAttachmentReason",
        ),
    ]


class ServiceTicketImportMessageRequestAuthorType(StrEnum):
    """
    `customer` for the customer, `human-agent` for a member of your team.
    """

    customer = "customer"
    human_agent = "human-agent"


class ServiceTicketImportMessageRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="The message's ID in the helpdesk you're importing from, unique within its ticket.",
            examples=["48213-1"],
        ),
    ]
    author_type: Annotated[
        ServiceTicketImportMessageRequestAuthorType,
        Field(
            description="`customer` for the customer, `human-agent` for a member of your team.",
            examples=["customer"],
            title="ServiceTicketImportMessageRequestAuthorType",
        ),
    ]
    author_email: Annotated[
        str | None,
        Field(
            description="Email of the team member who wrote the message. Required for `human-agent` messages. If it isn't a Klaviyo user, the message is kept under this email.",
            examples=["alex@example.com"],
        ),
    ] = None
    content: Annotated[
        str, Field(description="Message text.", examples=["Where is my order?"])
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the message was sent.",
            examples=["2025-03-02T14:10:00+00:00"],
        ),
    ]
    subject: Annotated[
        str | None,
        Field(
            description="Email subject. Only used on email tickets.",
            examples=["Order #1004"],
        ),
    ] = None
    attachments: Annotated[
        list[ServiceTicketImportAttachmentRequest],
        Field(
            description="Files on the message, up to 10. A file that can't be stored doesn't stop its ticket from being imported. Importing the ticket again retries files that couldn't be downloaded.",
            validate_default=True,
        ),
    ] = []


class ServiceTicketImportNoteRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="The note's ID in the helpdesk you're importing from, unique within its ticket.",
            examples=["48213-n1"],
        ),
    ]
    author_email: Annotated[
        str,
        Field(
            description="Email of the team member who wrote the note. If it isn't a Klaviyo user, the note is kept without an author.",
            examples=["alex@example.com"],
        ),
    ]
    content: Annotated[
        str, Field(description="Note text.", examples=["Refund approved."])
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the note was written.",
            examples=["2025-03-03T09:30:00+00:00"],
        ),
    ]


class ServiceTicketImportRequestStatus(StrEnum):
    """
    Status of the ticket.
    """

    open = "open"
    closed = "closed"


class ServiceTicketImportRequestChannel(StrEnum):
    """
    Channel of the ticket.
    """

    email = "email"
    sms = "sms"
    web = "web"


class ServiceTicketImportRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="The ticket's ID in the helpdesk you're importing from. Importing a ticket again with the same `external_id` updates it.",
            examples=["48213"],
        ),
    ]
    status: Annotated[
        ServiceTicketImportRequestStatus,
        Field(
            description="Status of the ticket.",
            examples=["closed"],
            title="ServiceTicketImportRequestStatus",
        ),
    ]
    channel: Annotated[
        ServiceTicketImportRequestChannel,
        Field(
            description="Channel of the ticket.",
            examples=["email"],
            title="ServiceTicketImportRequestChannel",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the ticket was created.",
            examples=["2025-03-02T14:10:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime | None,
        Field(
            description="When the ticket was last updated. Defaults to its last message.",
            examples=["2025-03-04T09:00:00+00:00"],
        ),
    ] = None
    closed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="When the ticket was closed.",
            examples=["2025-03-04T09:00:00+00:00"],
        ),
    ] = None
    customer: Annotated[
        CustomerRequest,
        Field(
            description="Contact details for the customer. Email tickets need `email`. SMS and web tickets need `email` or `phone_number`.",
            title="ServiceTicketImportRequestCustomer",
        ),
    ]
    assignee_email: Annotated[
        str | None,
        Field(
            description="Email of the team member the ticket is assigned to.",
            examples=["alex@example.com"],
        ),
    ] = None
    messages: Annotated[
        list[ServiceTicketImportMessageRequest],
        Field(description="Messages on the ticket."),
    ]
    notes: Annotated[
        list[ServiceTicketImportNoteRequest],
        Field(
            description="Internal notes on the ticket, which only your team sees.",
            validate_default=True,
        ),
    ] = []


class ServiceTicketImportSkippedTicketReason(OpenStrEnum):
    """
    `invalid` when the ticket is missing details it needs, `conflict` when the customer already has a ticket on that SMS or web thread, `unsupported-channel`, or `error`.
    """

    invalid = "invalid"
    conflict = "conflict"
    unsupported_channel = "unsupported-channel"
    error = "error"


class ServiceTicketImportSkippedTicket(KlaviyoModel):
    external_id: Annotated[
        str, Field(description="The ticket's `external_id`.", examples=["48213"])
    ]
    reason: Annotated[
        ServiceTicketImportSkippedTicketReason,
        Field(
            description="`invalid` when the ticket is missing details it needs, `conflict` when the customer already has a ticket on that SMS or web thread, `unsupported-channel`, or `error`.",
            examples=["conflict"],
            title="ServiceTicketImportSkippedTicketReason",
        ),
    ]


class ServiceTicketResourceName(RootModel[Literal["service-ticket"]]):
    root: Annotated[Literal["service-ticket"], Field(title="ServiceTicketResourceName")]


class ServiceTicketResponseStatus(OpenStrEnum):
    """
    Current status of the ticket. A snoozed ticket is out of the inbox until its snooze ends. A blocked ticket was blocked in Helpdesk and can't be replied to.
    """

    open = "open"
    snoozed = "snoozed"
    blocked = "blocked"
    closed = "closed"


class ServiceTicketResponse(KlaviyoModel):
    status: Annotated[
        ServiceTicketResponseStatus,
        Field(
            description="Current status of the ticket. A snoozed ticket is out of the inbox until its snooze ends. A blocked ticket was blocked in Helpdesk and can't be replied to.",
            examples=["open"],
            title="ServiceTicketResponseStatus",
        ),
    ]
    channel: Annotated[
        str | None,
        Field(
            description="Channel of the ticket's latest message, if it has any messages.",
            examples=["email"],
        ),
    ] = None
    created: Annotated[
        AwareDatetime,
        Field(
            description="Date and time when the ticket was created.",
            examples=["2026-10-01T12:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the ticket was last updated.",
            examples=["2026-10-02T12:00:00+00:00"],
        ),
    ] = None
    skip_outbound_delivery: Annotated[
        bool | None,
        Field(
            description="Whether Klaviyo skips sending the ticket's messages to the customer."
        ),
    ] = False


class ServiceTeamResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["service-team"], Field(title="ServiceTeamResourceName")] = (
        "service-team"
    )
    id: str


class ServiceTicketResponseRelationshipsServiceTeam(KlaviyoModel):
    data: Annotated[
        ServiceTeamResponseData | ServiceTeamResourceIdentifier | None,
        Field(title="ServiceTeamResourceIdentifier"),
    ] = None


class ServiceTicketResponseRelationshipsProfile(
    ServiceMessageResponseRelationshipsProfile
):
    pass


class ServiceTicketCsatResponseResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["service-ticket-csat-response"],
        Field(title="ServiceTicketCsatResponseResourceName"),
    ]
    id: str


class ServiceTicketResponseRelationshipsServiceTicketCsatResponse(KlaviyoModel):
    data: Annotated[
        ServiceTicketCSATResponseResponseData
        | ServiceTicketCsatResponseResourceIdentifier
        | None,
        Field(title="ServiceTicketCsatResponseResourceIdentifier"),
    ] = None


class ServiceTicketResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["service-ticket"], Field(title="ServiceTicketResourceName")]
    id: Annotated[
        str,
        Field(
            description="Service ticket identifier.",
            examples=["01JABCDEFGHJKMNPQRSTVWXYZ0"],
        ),
    ]
    links: Links


class ServiceTicketResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[ServiceTicketResponseIdOnlyData]
    links: CollectionLinks | None = None


class ServiceTicketResponseIdOnlyDataWrapper(KlaviyoModel):
    data: ServiceTicketResponseIdOnlyData
    links: Links | None = None


class ServiceTicketUpdateRequestRequestStatus(StrEnum):
    """
    New status of the ticket. Closing sends the customer the CSAT survey, if CSAT is on.
    """

    open = "open"
    closed = "closed"


class ServiceTicketUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    status: Annotated[
        ServiceTicketUpdateRequestRequestStatus | None,
        Field(
            description="New status of the ticket. Closing sends the customer the CSAT survey, if CSAT is on.",
            examples=["closed"],
            title="ServiceTicketUpdateRequestRequestStatus",
        ),
    ] = None


class ServiceTicketUpdateRequestRequestRelationshipsServiceTeam(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        ServiceTeamResourceIdentifier, Field(title="ServiceTeamResourceIdentifier")
    ]


class ServiceWeeklyHours(KlaviyoModel):
    monday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    tuesday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    wednesday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    thursday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    friday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    saturday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    sunday: Annotated[
        list[ServiceOfficeHoursInterval] | None,
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []


class ServiceWeeklyHoursRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    monday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    tuesday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    wednesday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    thursday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    friday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    saturday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []
    sunday: Annotated[
        list[ServiceOfficeHoursIntervalRequest],
        Field(
            description="Open intervals for the day. Empty means closed.",
            validate_default=True,
        ),
    ] = []


class TagResourceName(RootModel[Literal["tag"]]):
    root: Annotated[Literal["tag"], Field(title="TagResourceName")]


class UserResourceName(RootModel[Literal["user"]]):
    root: Annotated[Literal["user"], Field(title="UserResourceName")]


class ServiceTicketResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["service-ticket"], Field(title="ServiceTicketResourceName")
    ] = "service-ticket"
    id: str


class ServiceMessageCreateRequestRequestRelationshipsServiceTicket(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        ServiceTicketResourceIdentifier, Field(title="ServiceTicketResourceIdentifier")
    ]


class UserResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["user"], Field(title="UserResourceName")] = "user"
    id: str


class ServiceMessageCreateRequestRequestRelationshipsUser(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[UserResourceIdentifier, Field(title="UserResourceIdentifier")]


class ServiceMessageCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    service_ticket: Annotated[
        ServiceMessageCreateRequestRequestRelationshipsServiceTicket,
        Field(
            alias="service-ticket",
            title="ServiceMessageCreateRequestRequestRelationshipsServiceTicket",
        ),
    ]
    user: Annotated[
        ServiceMessageCreateRequestRequestRelationshipsUser | None,
        Field(title="ServiceMessageCreateRequestRequestRelationshipsUser"),
    ] = None
    profile: Annotated[
        ServiceMessageCreateRequestRequestRelationshipsProfile | None,
        Field(title="ServiceMessageCreateRequestRequestRelationshipsProfile"),
    ] = None


class ServiceMessageCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["service-message"], Field(title="ServiceMessageResourceName")
    ] = "service-message"
    attributes: ServiceMessageCreateRequestRequest
    relationships: Annotated[
        ServiceMessageCreateRequestRequestRelationships,
        Field(title="ServiceMessageCreateRequestRequestRelationships"),
    ]


class ServiceMessageCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceMessageCreateRequestRequestData


class ServiceMessageResponseRelationshipsServiceTicket(KlaviyoModel):
    data: Annotated[
        ServiceTicketResourceIdentifier | None,
        Field(title="ServiceTicketResourceIdentifier"),
    ] = None


class ServiceMessageResponseRelationshipsUser(KlaviyoModel):
    data: Annotated[
        UserResourceIdentifier | None, Field(title="UserResourceIdentifier")
    ] = None


class ServiceMessageResponseRelationships(KlaviyoModel):
    service_ticket: Annotated[
        ServiceMessageResponseRelationshipsServiceTicket,
        Field(
            alias="service-ticket",
            title="ServiceMessageResponseRelationshipsServiceTicket",
        ),
    ]
    profile: Annotated[
        ServiceMessageResponseRelationshipsProfile | None,
        Field(title="ServiceMessageResponseRelationshipsProfile"),
    ] = None
    user: Annotated[
        ServiceMessageResponseRelationshipsUser | None,
        Field(title="ServiceMessageResponseRelationshipsUser"),
    ] = None


class ServiceMessageResponseData(KlaviyoModel):
    type: Annotated[
        Literal["service-message"], Field(title="ServiceMessageResourceName")
    ] = "service-message"
    id: Annotated[
        str, Field(description="Service message identifier.", examples=["48213907"])
    ]
    attributes: ServiceMessageResponse
    relationships: Annotated[
        ServiceMessageResponseRelationships,
        Field(title="ServiceMessageResponseRelationships"),
    ]
    links: Links


class ServiceMessageResponseDataListWrapper(KlaviyoModel):
    data: list[ServiceMessageResponseData]
    links: CollectionLinks | None = None


class ServiceMessageResponseDataWrapper(KlaviyoModel):
    data: ServiceMessageResponseData
    links: Links | None = None


class ServiceNoteCreateRequestRequestRelationshipsServiceTicket(
    ServiceMessageCreateRequestRequestRelationshipsServiceTicket
):
    pass


class ServiceNoteCreateRequestRequestRelationshipsUser(
    ServiceMessageCreateRequestRequestRelationshipsUser
):
    pass


class ServiceNoteCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    service_ticket: Annotated[
        ServiceNoteCreateRequestRequestRelationshipsServiceTicket,
        Field(
            alias="service-ticket",
            title="ServiceNoteCreateRequestRequestRelationshipsServiceTicket",
        ),
    ]
    user: Annotated[
        ServiceNoteCreateRequestRequestRelationshipsUser,
        Field(title="ServiceNoteCreateRequestRequestRelationshipsUser"),
    ]


class ServiceNoteCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["service-note"], Field(title="ServiceNoteResourceName")] = (
        "service-note"
    )
    attributes: ServiceNoteCreateRequestRequest
    relationships: Annotated[
        ServiceNoteCreateRequestRequestRelationships,
        Field(title="ServiceNoteCreateRequestRequestRelationships"),
    ]


class ServiceNoteCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceNoteCreateRequestRequestData


class ServiceNoteResponseRelationshipsServiceTicket(
    ServiceMessageResponseRelationshipsServiceTicket
):
    pass


class ServiceNoteResponseRelationshipsUser(ServiceMessageResponseRelationshipsUser):
    pass


class ServiceNoteResponseRelationships(KlaviyoModel):
    service_ticket: Annotated[
        ServiceNoteResponseRelationshipsServiceTicket,
        Field(
            alias="service-ticket",
            title="ServiceNoteResponseRelationshipsServiceTicket",
        ),
    ]
    user: Annotated[
        ServiceNoteResponseRelationshipsUser | None,
        Field(title="ServiceNoteResponseRelationshipsUser"),
    ] = None


class ServiceNoteResponseData(KlaviyoModel):
    type: Annotated[Literal["service-note"], Field(title="ServiceNoteResourceName")] = (
        "service-note"
    )
    id: Annotated[str, Field(description="Service note identifier.", examples=["7"])]
    attributes: ServiceNoteResponse
    relationships: Annotated[
        ServiceNoteResponseRelationships,
        Field(title="ServiceNoteResponseRelationships"),
    ]
    links: Links


class ServiceNoteResponseDataListWrapper(KlaviyoModel):
    data: list[ServiceNoteResponseData]
    links: CollectionLinks | None = None


class ServiceNoteResponseDataWrapper(KlaviyoModel):
    data: ServiceNoteResponseData
    links: Links | None = None


class ServiceOfficeHours(KlaviyoModel):
    timezone: Annotated[
        str, Field(description="IANA timezone name.", examples=["America/New_York"])
    ]
    weekly_hours: Annotated[
        ServiceWeeklyHours,
        Field(
            description="Open intervals for each day. If every day is empty, the account is always open.",
            title="ServiceOfficeHoursWeeklyHours",
        ),
    ]


class ServiceOfficeHoursUpdateRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    timezone: Annotated[
        str | None,
        Field(
            description="IANA timezone name. Omit to keep the current timezone.",
            examples=["America/New_York"],
        ),
    ] = None
    weekly_hours: Annotated[
        ServiceWeeklyHoursRequest | None,
        Field(
            description="Replaces the whole week. A day you leave out is closed. Omit to keep the current hours.",
            title="ServiceOfficeHoursUpdateRequestWeeklyHours",
        ),
    ] = None


class ServiceSettingResponse(KlaviyoModel):
    office_hours: Annotated[
        ServiceOfficeHours,
        Field(
            description="When the Helpdesk is open.",
            title="ServiceSettingResponseOfficeHours",
        ),
    ]


class ServiceSettingResponseData(KlaviyoModel):
    type: Annotated[
        Literal["service-setting"], Field(title="ServiceSettingResourceName")
    ] = "service-setting"
    id: Annotated[str, Field(description="The account's ID.", examples=["AbC123"])]
    attributes: ServiceSettingResponse
    links: Links


class ServiceSettingResponseDataWrapper(KlaviyoModel):
    data: ServiceSettingResponseData
    links: Links | None = None


class ServiceSettingUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    office_hours: Annotated[
        ServiceOfficeHoursUpdateRequest | None,
        Field(
            description="When the Helpdesk is open. Fields you omit are left unchanged.",
            title="ServiceSettingUpdateRequestRequestOfficeHours",
        ),
    ] = None


class ServiceSettingUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["service-setting"], Field(title="ServiceSettingResourceName")
    ] = "service-setting"
    id: Annotated[
        str | None,
        Field(
            description="The account's ID. Must match the `id` path parameter.",
            examples=["AbC123"],
        ),
    ] = None
    attributes: ServiceSettingUpdateRequestRequest


class ServiceSettingUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceSettingUpdateRequestRequestData


class ServiceTeamResponseRelationshipsServiceTickets(KlaviyoModel):
    data: list[ServiceTicketResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class ServiceTeamResponseRelationships(KlaviyoModel):
    service_tickets: Annotated[
        ServiceTeamResponseRelationshipsServiceTickets | None,
        Field(
            alias="service-tickets",
            title="ServiceTeamResponseRelationshipsServiceTickets",
        ),
    ] = None


class ServiceTeamResponseData(KlaviyoModel):
    type: Annotated[Literal["service-team"], Field(title="ServiceTeamResourceName")] = (
        "service-team"
    )
    id: Annotated[
        str,
        Field(
            description="Service team identifier.",
            examples=["01JABCDEFGHJKMNPQRSTVWXYZ0"],
        ),
    ]
    attributes: ServiceTeamResponse
    relationships: Annotated[
        ServiceTeamResponseRelationships | None,
        Field(title="ServiceTeamResponseRelationships"),
    ] = None
    links: Links


class ServiceTeamResponseDataListWrapper(KlaviyoModel):
    data: list[ServiceTeamResponseData]
    links: CollectionLinks | None = None


class ServiceTeamResponseDataWrapper(KlaviyoModel):
    data: ServiceTeamResponseData
    links: Links | None = None


class ServiceTicketBulkImportJobCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    tickets: Annotated[
        list[ServiceTicketImportRequest],
        Field(description="Tickets to import, up to 100."),
    ]


class ServiceTicketBulkImportJobCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["service-ticket-bulk-import-job"],
        Field(title="ServiceTicketBulkImportJobResourceName"),
    ] = "service-ticket-bulk-import-job"
    attributes: ServiceTicketBulkImportJobCreateRequestRequest


class ServiceTicketBulkImportJobCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceTicketBulkImportJobCreateRequestRequestData


class ServiceTicketBulkImportJobResponse(KlaviyoModel):
    status: Annotated[
        ServiceTicketBulkImportJobResponseStatus,
        Field(
            description="Status of the job.",
            examples=["complete"],
            title="ServiceTicketBulkImportJobResponseStatus",
        ),
    ]
    total_count: Annotated[
        int, Field(description="Number of tickets in the job.", examples=[100])
    ]
    completed_count: Annotated[
        int, Field(description="Number of tickets imported.", examples=[98])
    ]
    failed_count: Annotated[
        int, Field(description="Number of tickets not imported.", examples=[2])
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the job was created.",
            examples=["2026-11-20T12:00:00+00:00"],
        ),
    ]
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="When the job finished.", examples=["2026-11-20T12:01:00+00:00"]
        ),
    ] = None
    skipped_tickets: Annotated[
        list[ServiceTicketImportSkippedTicket] | None,
        Field(
            description="Tickets that weren't imported, and why.", validate_default=True
        ),
    ] = []
    unmatched_agent_emails: Annotated[
        list[str] | None,
        Field(
            description="Team member emails that aren't Klaviyo users. Their messages are kept."
        ),
    ] = []
    pending_attachment_count: Annotated[
        int | None,
        Field(
            description="Number of files still being downloaded or scanned. This can be above zero after `status` is `complete`."
        ),
    ] = 0
    failed_attachments: Annotated[
        list[ServiceTicketImportFailedAttachment] | None,
        Field(
            description="Files that weren't stored, and why. Their tickets are kept.",
            validate_default=True,
        ),
    ] = []


class ServiceTicketBulkImportJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["service-ticket-bulk-import-job"],
        Field(title="ServiceTicketBulkImportJobResourceName"),
    ] = "service-ticket-bulk-import-job"
    id: Annotated[
        str, Field(description="Ticket import job identifier.", examples=["1042"])
    ]
    attributes: ServiceTicketBulkImportJobResponse
    links: Links


class ServiceTicketBulkImportJobResponseDataWrapper(KlaviyoModel):
    data: ServiceTicketBulkImportJobResponseData
    links: Links | None = None


class ServiceTicketCSATResponseCreateRequestRequestRelationshipsServiceTicket(
    ServiceMessageCreateRequestRequestRelationshipsServiceTicket
):
    pass


class ServiceTicketCSATResponseCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    service_ticket: Annotated[
        ServiceTicketCSATResponseCreateRequestRequestRelationshipsServiceTicket,
        Field(
            alias="service-ticket",
            title="ServiceTicketCSATResponseCreateRequestRequestRelationshipsServiceTicket",
        ),
    ]


class ServiceTicketCSATResponseCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["service-ticket-csat-response"],
        Field(title="ServiceTicketCsatResponseResourceName"),
    ] = "service-ticket-csat-response"
    attributes: ServiceTicketCSATResponseCreateRequestRequest
    relationships: Annotated[
        ServiceTicketCSATResponseCreateRequestRequestRelationships,
        Field(title="ServiceTicketCSATResponseCreateRequestRequestRelationships"),
    ]


class ServiceTicketCSATResponseCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceTicketCSATResponseCreateRequestRequestData


class ServiceTicketCSATResponseResponseRelationshipsServiceTicket(
    ServiceMessageResponseRelationshipsServiceTicket
):
    pass


class ServiceTicketCSATResponseResponseRelationships(KlaviyoModel):
    service_ticket: Annotated[
        ServiceTicketCSATResponseResponseRelationshipsServiceTicket,
        Field(
            alias="service-ticket",
            title="ServiceTicketCSATResponseResponseRelationshipsServiceTicket",
        ),
    ]


class ServiceTicketCSATResponseResponseData(KlaviyoModel):
    type: Annotated[
        Literal["service-ticket-csat-response"],
        Field(title="ServiceTicketCsatResponseResourceName"),
    ] = "service-ticket-csat-response"
    id: Annotated[
        str,
        Field(
            description="Service ticket CSAT response identifier.",
            examples=["01JABCDEFGHJKMNPQRSTVWXYZ0"],
        ),
    ]
    attributes: ServiceTicketCSATResponseResponse
    relationships: Annotated[
        ServiceTicketCSATResponseResponseRelationships,
        Field(title="ServiceTicketCSATResponseResponseRelationships"),
    ]
    links: Links


class ServiceTicketCSATResponseResponseDataWrapper(KlaviyoModel):
    data: ServiceTicketCSATResponseResponseData
    links: Links | None = None


class ServiceTicketCSATSurveyResponseData(KlaviyoModel):
    type: Annotated[
        Literal["service-ticket-csat-survey"],
        Field(title="ServiceTicketCsatSurveyResourceName"),
    ] = "service-ticket-csat-survey"
    id: Annotated[str, Field(description="The account's ID.", examples=["AbC123"])]
    attributes: ServiceTicketCSATSurveyResponse
    links: Links


class ServiceTicketCSATSurveyResponseDataListWrapper(KlaviyoModel):
    data: list[ServiceTicketCSATSurveyResponseData]
    links: CollectionLinks | None = None


class ServiceTicketCSATSurveyResponseDataWrapper(KlaviyoModel):
    data: ServiceTicketCSATSurveyResponseData
    links: Links | None = None


class ServiceTicketCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["service-ticket"], Field(title="ServiceTicketResourceName")
    ] = "service-ticket"
    attributes: ServiceTicketCreateRequestRequest
    relationships: Annotated[
        ServiceTicketCreateRequestRequestRelationships | None,
        Field(title="ServiceTicketCreateRequestRequestRelationships"),
    ] = None


class ServiceTicketCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceTicketCreateRequestRequestData


class ServiceTicketResponseRelationshipsAssignee(
    ServiceMessageResponseRelationshipsUser
):
    pass


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagResourceName")] = "tag"
    id: str


class ServiceTicketResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResourceIdentifier] | None = None


class ServiceTicketResponseRelationships(KlaviyoModel):
    service_team: Annotated[
        ServiceTicketResponseRelationshipsServiceTeam | None,
        Field(
            alias="service-team", title="ServiceTicketResponseRelationshipsServiceTeam"
        ),
    ] = None
    profile: Annotated[
        ServiceTicketResponseRelationshipsProfile | None,
        Field(title="ServiceTicketResponseRelationshipsProfile"),
    ] = None
    assignee: Annotated[
        ServiceTicketResponseRelationshipsAssignee | None,
        Field(title="ServiceTicketResponseRelationshipsAssignee"),
    ] = None
    service_ticket_csat_response: Annotated[
        ServiceTicketResponseRelationshipsServiceTicketCsatResponse | None,
        Field(
            alias="service-ticket-csat-response",
            title="ServiceTicketResponseRelationshipsServiceTicketCsatResponse",
        ),
    ] = None
    tags: Annotated[
        ServiceTicketResponseRelationshipsTags,
        Field(title="ServiceTicketResponseRelationshipsTags"),
    ]


class ServiceTicketResponseData(KlaviyoModel):
    type: Annotated[
        Literal["service-ticket"], Field(title="ServiceTicketResourceName")
    ] = "service-ticket"
    id: Annotated[
        str,
        Field(
            description="Service ticket identifier.",
            examples=["01JABCDEFGHJKMNPQRSTVWXYZ0"],
        ),
    ]
    attributes: ServiceTicketResponse
    relationships: Annotated[
        ServiceTicketResponseRelationships,
        Field(title="ServiceTicketResponseRelationships"),
    ]
    links: Links


class ServiceTicketResponseDataList(KlaviyoModel):
    data: list[ServiceTicketResponseData]
    links: CollectionLinks | None = None
    included: (
        list[
            Annotated[
                ServiceTeamResponseData | ServiceTicketCSATResponseResponseData,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "service-team", "service-ticket-csat-response"),
            ]
        ]
        | None
    ) = None


class ServiceTicketResponseDataListWrapper(KlaviyoModel):
    data: list[ServiceTicketResponseData]
    links: CollectionLinks | None = None


class ServiceTicketUpdateRequestRequestRelationshipsAssignee(
    ServiceMessageCreateRequestRequestRelationshipsUser
):
    pass


class ServiceTicketUpdateRequestRequestRelationshipsTags(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[TagResourceIdentifier]


class ServiceTicketUpdateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    service_team: Annotated[
        ServiceTicketUpdateRequestRequestRelationshipsServiceTeam | None,
        Field(
            alias="service-team",
            title="ServiceTicketUpdateRequestRequestRelationshipsServiceTeam",
        ),
    ] = None
    assignee: Annotated[
        ServiceTicketUpdateRequestRequestRelationshipsAssignee | None,
        Field(title="ServiceTicketUpdateRequestRequestRelationshipsAssignee"),
    ] = None
    tags: Annotated[
        ServiceTicketUpdateRequestRequestRelationshipsTags | None,
        Field(title="ServiceTicketUpdateRequestRequestRelationshipsTags"),
    ] = None


class ServiceTicketUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["service-ticket"], Field(title="ServiceTicketResourceName")
    ] = "service-ticket"
    id: Annotated[
        str | None,
        Field(
            description="Service ticket identifier. Must match the `id` path parameter.",
            examples=["01JABCDEFGHJKMNPQRSTVWXYZ0"],
        ),
    ] = None
    attributes: ServiceTicketUpdateRequestRequest
    relationships: Annotated[
        ServiceTicketUpdateRequestRequestRelationships | None,
        Field(title="ServiceTicketUpdateRequestRequestRelationships"),
    ] = None


class ServiceTicketUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServiceTicketUpdateRequestRequestData


class ServiceTicketResponseDocument(KlaviyoModel):
    data: ServiceTicketResponseData
    links: Links | None = None
    included: (
        list[
            Annotated[
                ServiceTeamResponseData | ServiceTicketCSATResponseResponseData,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds("type", "service-team", "service-ticket-csat-response"),
            ]
        ]
        | None
    ) = None
