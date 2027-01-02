# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CustomerRequestParam(TypedDict, total=False):
    email: str | None
    first_name: str | None
    last_name: str | None
    phone_number: str | None


class ServiceTicketImportAttachmentRequestParam(TypedDict, total=False):
    url: Required[str]


class ServiceTicketImportMessageRequestParam(TypedDict, total=False):
    external_id: Required[str]
    author_type: Required[Literal["customer", "human-agent"]]
    author_email: str | None
    content: Required[str]
    created_at: Required[str | datetime]
    subject: str | None
    attachments: Sequence[ServiceTicketImportAttachmentRequestParam]


class ServiceTicketImportNoteRequestParam(TypedDict, total=False):
    external_id: Required[str]
    author_email: Required[str]
    content: Required[str]
    created_at: Required[str | datetime]


class ServiceTicketImportRequestParam(TypedDict, total=False):
    external_id: Required[str]
    status: Required[Literal["open", "closed"]]
    channel: Required[Literal["email", "sms", "web"]]
    created_at: Required[str | datetime]
    updated_at: str | datetime | None
    closed_at: str | datetime | None
    customer: Required[CustomerRequestParam]
    assignee_email: str | None
    messages: Required[Sequence[ServiceTicketImportMessageRequestParam]]
    notes: Sequence[ServiceTicketImportNoteRequestParam]


class BulkImportServiceTicketsAttributes(TypedDict, total=False):
    tickets: Required[Sequence[ServiceTicketImportRequestParam]]


class ServiceMessageAttachmentRequestRequestParam(TypedDict, total=False):
    url: Required[str]


class CreateServiceMessageAttributes(TypedDict, total=False):
    content: Required[str]
    attachments: Sequence[ServiceMessageAttachmentRequestRequestParam] | None


CreateServiceMessageRelationships = TypedDict(
    "CreateServiceMessageRelationships",
    {"service-ticket": "Required[str]", "user": "str", "profile": "str"},
    total=False,
)


class CreateServiceNoteAttributes(TypedDict, total=False):
    content: Required[str]


CreateServiceNoteRelationships = TypedDict(
    "CreateServiceNoteRelationships",
    {"service-ticket": "Required[str]", "user": "Required[str]"},
    total=False,
)


class CreateServiceTicketAttributes(TypedDict, total=False):
    content: Required[str]
    skip_outbound_delivery: bool
    customer: CustomerRequestParam | None


class CreateServiceTicketRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    profile: str


class CreateServiceTicketCsatResponseAttributes(TypedDict, total=False):
    question: Required[str]
    rating: Required[int]
    answer: str | None


CreateServiceTicketCsatResponseRelationships = TypedDict(
    "CreateServiceTicketCsatResponseRelationships",
    {"service-ticket": "Required[str]"},
    total=False,
)


class ServiceOfficeHoursIntervalRequestParam(TypedDict, total=False):
    start: Required[str]
    end: Required[str]


class ServiceWeeklyHoursRequestParam(TypedDict, total=False):
    monday: Sequence[ServiceOfficeHoursIntervalRequestParam]
    tuesday: Sequence[ServiceOfficeHoursIntervalRequestParam]
    wednesday: Sequence[ServiceOfficeHoursIntervalRequestParam]
    thursday: Sequence[ServiceOfficeHoursIntervalRequestParam]
    friday: Sequence[ServiceOfficeHoursIntervalRequestParam]
    saturday: Sequence[ServiceOfficeHoursIntervalRequestParam]
    sunday: Sequence[ServiceOfficeHoursIntervalRequestParam]


class ServiceOfficeHoursUpdateRequestParam(TypedDict, total=False):
    timezone: str | None
    weekly_hours: ServiceWeeklyHoursRequestParam | None


class UpdateServiceSettingAttributes(TypedDict, total=False):
    office_hours: ServiceOfficeHoursUpdateRequestParam | None


class UpdateServiceTicketAttributes(TypedDict, total=False):
    status: Literal["open", "closed"] | None


UpdateServiceTicketRelationships = TypedDict(
    "UpdateServiceTicketRelationships",
    {"service-team": "str", "assignee": "str", "tags": "list[str] | tuple[str, ...]"},
    total=False,
)
