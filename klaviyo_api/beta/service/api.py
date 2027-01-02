# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _deprecated_alias,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    ServiceMessageCreateRequestRequest,
    ServiceMessageCreateRequestRequestDataWrapper,
    ServiceMessageResponseData,
    ServiceMessageResponseDataListWrapper,
    ServiceMessageResponseDataWrapper,
    ServiceMessageResponseIdOnlyData,
    ServiceMessageResponseIdOnlyDataListWrapper,
    ServiceNoteCreateRequestRequest,
    ServiceNoteCreateRequestRequestDataWrapper,
    ServiceNoteResponseData,
    ServiceNoteResponseDataListWrapper,
    ServiceNoteResponseDataWrapper,
    ServiceNoteResponseIdOnlyData,
    ServiceNoteResponseIdOnlyDataListWrapper,
    ServiceSettingResponseDataWrapper,
    ServiceSettingUpdateRequestRequest,
    ServiceSettingUpdateRequestRequestDataWrapper,
    ServiceTeamResponseData,
    ServiceTeamResponseDataListWrapper,
    ServiceTeamResponseDataWrapper,
    ServiceTicketBulkImportJobCreateRequestRequest,
    ServiceTicketBulkImportJobCreateRequestRequestDataWrapper,
    ServiceTicketBulkImportJobResponseDataWrapper,
    ServiceTicketCSATResponseCreateRequestRequest,
    ServiceTicketCSATResponseCreateRequestRequestDataWrapper,
    ServiceTicketCSATResponseResponseDataWrapper,
    ServiceTicketCSATSurveyResponseDataListWrapper,
    ServiceTicketCSATSurveyResponseDataWrapper,
    ServiceTicketCreateRequestRequest,
    ServiceTicketCreateRequestRequestDataWrapper,
    ServiceTicketResponseData,
    ServiceTicketResponseDataList,
    ServiceTicketResponseDataListWrapper,
    ServiceTicketResponseDocument,
    ServiceTicketResponseIdOnlyData,
    ServiceTicketResponseIdOnlyDataListWrapper,
    ServiceTicketResponseIdOnlyDataWrapper,
    ServiceTicketUpdateRequestRequest,
    ServiceTicketUpdateRequestRequestDataWrapper,
)

from .params import (
    BulkImportServiceTicketsAttributes,
    CreateServiceMessageAttributes,
    CreateServiceMessageRelationships,
    CreateServiceNoteAttributes,
    CreateServiceNoteRelationships,
    CreateServiceTicketAttributes,
    CreateServiceTicketCsatResponseAttributes,
    CreateServiceTicketCsatResponseRelationships,
    CreateServiceTicketRelationships,
    UpdateServiceSettingAttributes,
    UpdateServiceTicketAttributes,
    UpdateServiceTicketRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ServiceMessageFields = Literal[
    "attachments", "author_type", "channel", "content", "created", "id", "text"
]
_ServiceNoteFields = Literal["content", "created", "id"]
_ServiceSettingFields = Literal[
    "id",
    "office_hours",
    "office_hours.timezone",
    "office_hours.weekly_hours",
    "office_hours.weekly_hours.friday",
    "office_hours.weekly_hours.monday",
    "office_hours.weekly_hours.saturday",
    "office_hours.weekly_hours.sunday",
    "office_hours.weekly_hours.thursday",
    "office_hours.weekly_hours.tuesday",
    "office_hours.weekly_hours.wednesday",
]
_ServiceTeamFields = Literal["created", "description", "id", "name", "updated"]
_ServiceTicketBulkImportJobFields = Literal[
    "completed_at",
    "completed_count",
    "created_at",
    "failed_attachments",
    "failed_count",
    "id",
    "pending_attachment_count",
    "skipped_tickets",
    "status",
    "total_count",
    "unmatched_agent_emails",
]
_ServiceTicketCsatResponseFields = Literal["answers", "id", "rating", "submitted"]
_ServiceTicketCsatSurveyFields = Literal["enabled", "icon", "id", "questions", "style"]
_ServiceTicketFields = Literal[
    "channel", "created", "id", "skip_outbound_delivery", "status", "updated"
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncService(Generic[_D]):
    """Klaviyo Service endpoints (BETA). Accessed as `client.beta.Service` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def bulk_import_service_tickets(
        self,
        body: ServiceTicketBulkImportJobCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: BulkImportServiceTicketsAttributes
        | ServiceTicketBulkImportJobCreateRequestRequest
        | None = None,
        fields_service_ticket_bulk_import_job: Annotated[
            list[_ServiceTicketBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketBulkImportJobResponseDataWrapper | _D | None:
        """Bulk Import Service Tickets.

        Imports tickets from another helpdesk, with their messages and original dates.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/service-ticket-bulk-import-jobs"
        params: dict[str, Any] = {}
        if fields_service_ticket_bulk_import_job is not None:
            params["fields[service-ticket-bulk-import-job]"] = ",".join(
                str(_x) for _x in fields_service_ticket_bulk_import_job
            )
        payload = _build_body(
            ServiceTicketBulkImportJobCreateRequestRequestDataWrapper,
            body,
            resource_type="service-ticket-bulk-import-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketBulkImportJobResponseDataWrapper | _D | None",
            _to_response(
                ServiceTicketBulkImportJobResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_import_service_tickets,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/service-ticket-bulk-import-jobs",
            summary="Bulk Import Service Tickets",
            description="Imports tickets from another helpdesk, with their messages and original dates.\n\nThe job runs in the background, so poll it until ``status`` is ``complete``. Importing doesn't message customers or send CSAT surveys.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_service_ticket_bulk_import_job = _deprecated_alias(
        "create_service_ticket_bulk_import_job", "bulk_import_service_tickets"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_service_message(
        self,
        body: ServiceMessageCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateServiceMessageAttributes
        | ServiceMessageCreateRequestRequest
        | None = None,
        relationships: CreateServiceMessageRelationships | None = None,
        fields_service_message: Annotated[
            list[_ServiceMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceMessageResponseDataWrapper | _D | None:
        """Create Service Message.

        Sends a support rep's reply, or adds the customer's message, on a Helpdesk ticket.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/service-messages"
        params: dict[str, Any] = {}
        if fields_service_message is not None:
            params["fields[service-message]"] = ",".join(
                str(_x) for _x in fields_service_message
            )
        payload = _build_body(
            ServiceMessageCreateRequestRequestDataWrapper,
            body,
            resource_type="service-message",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "service-ticket": ("service-ticket", "service-ticket", False),
                "user": ("user", "user", False),
                "profile": ("profile", "profile", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceMessageResponseDataWrapper | _D | None",
            _to_response(
                ServiceMessageResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_service_message,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/service-messages",
            summary="Create Service Message",
            description="Sends a support rep's reply, or adds the customer's message, on a Helpdesk ticket.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_service_note(
        self,
        body: ServiceNoteCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateServiceNoteAttributes
        | ServiceNoteCreateRequestRequest
        | None = None,
        relationships: CreateServiceNoteRelationships | None = None,
        fields_service_note: Annotated[
            list[_ServiceNoteFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceNoteResponseDataWrapper | _D | None:
        """Create Service Note.

        Adds a support rep's note to a Helpdesk ticket.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/service-notes"
        params: dict[str, Any] = {}
        if fields_service_note is not None:
            params["fields[service-note]"] = ",".join(
                str(_x) for _x in fields_service_note
            )
        payload = _build_body(
            ServiceNoteCreateRequestRequestDataWrapper,
            body,
            resource_type="service-note",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "service-ticket": ("service-ticket", "service-ticket", False),
                "user": ("user", "user", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceNoteResponseDataWrapper | _D | None",
            _to_response(
                ServiceNoteResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_service_note,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/service-notes",
            summary="Create Service Note",
            description="Adds a support rep's note to a Helpdesk ticket.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_service_ticket(
        self,
        body: ServiceTicketCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateServiceTicketAttributes
        | ServiceTicketCreateRequestRequest
        | None = None,
        relationships: CreateServiceTicketRelationships | None = None,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseDocument | _D | None:
        """Create Service Ticket.

        Creates a Helpdesk ticket from a customer's first message, such as a contact form submission.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/service-tickets"
        params: dict[str, Any] = {}
        if fields_service_ticket is not None:
            params["fields[service-ticket]"] = ",".join(
                str(_x) for _x in fields_service_ticket
            )
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            ServiceTicketCreateRequestRequestDataWrapper,
            body,
            resource_type="service-ticket",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"profile": ("profile", "profile", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseDocument | _D | None",
            _to_response(
                ServiceTicketResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/service-tickets",
            summary="Create Service Ticket",
            description="Creates a Helpdesk ticket from a customer's first message, such as a contact form submission.\n\nThe ticket goes to your support team, not to Customer Agent. Support replies reach the customer by email.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_service_ticket_csat_response(
        self,
        body: ServiceTicketCSATResponseCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateServiceTicketCsatResponseAttributes
        | ServiceTicketCSATResponseCreateRequestRequest
        | None = None,
        relationships: CreateServiceTicketCsatResponseRelationships | None = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketCSATResponseResponseDataWrapper | _D | None:
        """Create Service Ticket Csat Response.

        Records the customer's CSAT response for a closed ticket.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/service-ticket-csat-responses"
        params: dict[str, Any] = {}
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        payload = _build_body(
            ServiceTicketCSATResponseCreateRequestRequestDataWrapper,
            body,
            resource_type="service-ticket-csat-response",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "service-ticket": ("service-ticket", "service-ticket", False)
            },
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketCSATResponseResponseDataWrapper | _D | None",
            _to_response(
                ServiceTicketCSATResponseResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_service_ticket_csat_response,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/service-ticket-csat-responses",
            summary="Create Service Ticket Csat Response",
            description="Records the customer's CSAT response for a closed ticket.\n\nA ticket has at most one CSAT response.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_import_service_tickets_job(
        self,
        id: str,
        *,
        fields_service_ticket_bulk_import_job: Annotated[
            list[_ServiceTicketBulkImportJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketBulkImportJobResponseDataWrapper | _D:
        """Get Bulk Import Service Tickets Job.

        Returns a ticket import job by ``id``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-ticket-bulk-import-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_ticket_bulk_import_job is not None:
            params["fields[service-ticket-bulk-import-job]"] = ",".join(
                str(_x) for _x in fields_service_ticket_bulk_import_job
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketBulkImportJobResponseDataWrapper | _D",
            _to_response(
                ServiceTicketBulkImportJobResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_import_service_tickets_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-ticket-bulk-import-jobs/{id}",
            summary="Get Bulk Import Service Tickets Job",
            description="Returns a ticket import job by ``id``.\n\nPoll until ``status`` is ``complete``, then check ``skipped_tickets`` for tickets that weren't imported. Files can take longer: ``failed_attachments`` is final once ``pending_attachment_count`` is 0.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_ticket_bulk_import_job = _deprecated_alias(
        "get_service_ticket_bulk_import_job", "get_bulk_import_service_tickets_job"
    )

    async def get_message_ids_for_service_ticket(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceMessageResponseIdOnlyDataListWrapper | _D:
        """Get Message IDs for Service Ticket.

        Returns the ticket's messages, oldest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = (
            f"/api/service-tickets/{_path_segment(id)}/relationships/service-messages"
        )
        params: dict[str, Any] = {}
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceMessageResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ServiceMessageResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_message_ids_for_service_ticket(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceMessageResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/service-tickets/{id}/relationships/service-messages`, calling `get_message_ids_for_service_ticket`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_message_ids_for_service_ticket(
                id=id,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_message_ids_for_service_ticket_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceMessageResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/service-tickets/{id}/relationships/service-messages`, across pages: the
        items of each page `iter_message_ids_for_service_ticket` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_message_ids_for_service_ticket`).
        """
        async for page in self.iter_message_ids_for_service_ticket(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_message_ids_for_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-tickets/{id}/relationships/service-messages",
            summary="Get Message IDs for Service Ticket",
            description="Returns the ticket's messages, oldest first.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_ticket_relationships_messages = _deprecated_alias(
        "get_service_ticket_relationships_messages",
        "get_message_ids_for_service_ticket",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_messages_for_service_ticket(
        self,
        id: str,
        *,
        fields_service_message: Annotated[
            list[_ServiceMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceMessageResponseDataListWrapper | _D:
        """Get Messages for Service Ticket.

        Returns the ticket's messages, oldest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-tickets/{_path_segment(id)}/service-messages"
        params: dict[str, Any] = {}
        if fields_service_message is not None:
            params["fields[service-message]"] = ",".join(
                str(_x) for _x in fields_service_message
            )
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceMessageResponseDataListWrapper | _D",
            _to_response(
                ServiceMessageResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_messages_for_service_ticket(
        self,
        id: str,
        *,
        fields_service_message: Annotated[
            list[_ServiceMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceMessageResponseDataListWrapper | _D]:
        """Iterate every page of `/api/service-tickets/{id}/service-messages`, calling `get_messages_for_service_ticket`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_messages_for_service_ticket(
                id=id,
                fields_service_message=fields_service_message,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_messages_for_service_ticket_items(
        self,
        id: str,
        *,
        fields_service_message: Annotated[
            list[_ServiceMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceMessageResponseData | _D]:
        """Iterate every resource of `/api/service-tickets/{id}/service-messages`, across pages: the
        items of each page `iter_messages_for_service_ticket` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_messages_for_service_ticket`).
        """
        async for page in self.iter_messages_for_service_ticket(
            id=id,
            fields_service_message=fields_service_message,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_messages_for_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-tickets/{id}/service-messages",
            summary="Get Messages for Service Ticket",
            description="Returns the ticket's messages, oldest first.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_ticket_messages = _deprecated_alias(
        "get_service_ticket_messages", "get_messages_for_service_ticket"
    )

    async def get_note_ids_for_service_ticket(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceNoteResponseIdOnlyDataListWrapper | _D:
        """Get Note IDs for Service Ticket.

        Returns the ticket's notes, oldest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-tickets/{_path_segment(id)}/relationships/service-notes"
        params: dict[str, Any] = {}
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceNoteResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ServiceNoteResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_note_ids_for_service_ticket(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceNoteResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/service-tickets/{id}/relationships/service-notes`, calling `get_note_ids_for_service_ticket`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_note_ids_for_service_ticket(
                id=id,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_note_ids_for_service_ticket_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceNoteResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/service-tickets/{id}/relationships/service-notes`, across pages: the
        items of each page `iter_note_ids_for_service_ticket` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_note_ids_for_service_ticket`).
        """
        async for page in self.iter_note_ids_for_service_ticket(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_note_ids_for_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-tickets/{id}/relationships/service-notes",
            summary="Get Note IDs for Service Ticket",
            description="Returns the ticket's notes, oldest first.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_ticket_relationships_notes = _deprecated_alias(
        "get_service_ticket_relationships_notes", "get_note_ids_for_service_ticket"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_notes_for_service_ticket(
        self,
        id: str,
        *,
        fields_service_note: Annotated[
            list[_ServiceNoteFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceNoteResponseDataListWrapper | _D:
        """Get Notes for Service Ticket.

        Returns the ticket's notes, oldest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-tickets/{_path_segment(id)}/service-notes"
        params: dict[str, Any] = {}
        if fields_service_note is not None:
            params["fields[service-note]"] = ",".join(
                str(_x) for _x in fields_service_note
            )
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceNoteResponseDataListWrapper | _D",
            _to_response(
                ServiceNoteResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_notes_for_service_ticket(
        self,
        id: str,
        *,
        fields_service_note: Annotated[
            list[_ServiceNoteFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceNoteResponseDataListWrapper | _D]:
        """Iterate every page of `/api/service-tickets/{id}/service-notes`, calling `get_notes_for_service_ticket`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_notes_for_service_ticket(
                id=id,
                fields_service_note=fields_service_note,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_notes_for_service_ticket_items(
        self,
        id: str,
        *,
        fields_service_note: Annotated[
            list[_ServiceNoteFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceNoteResponseData | _D]:
        """Iterate every resource of `/api/service-tickets/{id}/service-notes`, across pages: the
        items of each page `iter_notes_for_service_ticket` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_notes_for_service_ticket`).
        """
        async for page in self.iter_notes_for_service_ticket(
            id=id,
            fields_service_note=fields_service_note,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_notes_for_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-tickets/{id}/service-notes",
            summary="Get Notes for Service Ticket",
            description="Returns the ticket's notes, oldest first.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_ticket_notes = _deprecated_alias(
        "get_service_ticket_notes", "get_notes_for_service_ticket"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_message(
        self,
        id: str,
        *,
        fields_service_message: Annotated[
            list[_ServiceMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceMessageResponseDataWrapper | _D:
        """Get Service Message.

        Returns one Helpdesk ticket message by ``id``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-messages/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_message is not None:
            params["fields[service-message]"] = ",".join(
                str(_x) for _x in fields_service_message
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceMessageResponseDataWrapper | _D",
            _to_response(
                ServiceMessageResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-messages/{id}",
            summary="Get Service Message",
            description="Returns one Helpdesk ticket message by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_note(
        self,
        id: str,
        *,
        fields_service_note: Annotated[
            list[_ServiceNoteFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceNoteResponseDataWrapper | _D:
        """Get Service Note.

        Returns one Helpdesk ticket note by ``id``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-notes/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_note is not None:
            params["fields[service-note]"] = ",".join(
                str(_x) for _x in fields_service_note
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceNoteResponseDataWrapper | _D",
            _to_response(
                ServiceNoteResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_note,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-notes/{id}",
            summary="Get Service Note",
            description="Returns one Helpdesk ticket note by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_setting(
        self,
        id: str,
        *,
        fields_service_setting: Annotated[
            list[_ServiceSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceSettingResponseDataWrapper | _D:
        """Get Service Setting.

        Returns the account's Helpdesk settings by ``id``, which is the account's ID.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-settings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_setting is not None:
            params["fields[service-setting]"] = ",".join(
                str(_x) for _x in fields_service_setting
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceSettingResponseDataWrapper | _D",
            _to_response(
                ServiceSettingResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_setting,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-settings/{id}",
            summary="Get Service Setting",
            description="Returns the account's Helpdesk settings by ``id``, which is the account's ID.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_team(
        self,
        id: str,
        *,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTeamResponseDataWrapper | _D:
        """Get Service Team.

        Returns one Helpdesk support team by ``id``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-teams/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTeamResponseDataWrapper | _D",
            _to_response(
                ServiceTeamResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_team,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-teams/{id}",
            summary="Get Service Team",
            description="Returns one Helpdesk support team by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_teams(
        self,
        *,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTeamResponseDataListWrapper | _D:
        """Get Service Teams.

        Returns the Helpdesk support teams for the calling company, one page at a time.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/service-teams"
        params: dict[str, Any] = {}
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTeamResponseDataListWrapper | _D",
            _to_response(
                ServiceTeamResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_service_teams(
        self,
        *,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTeamResponseDataListWrapper | _D]:
        """Iterate every page of `/api/service-teams`, calling `get_service_teams`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_service_teams(
                fields_service_team=fields_service_team,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_service_teams_items(
        self,
        *,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTeamResponseData | _D]:
        """Iterate every resource of `/api/service-teams`, across pages: the
        items of each page `iter_service_teams` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_service_teams`).
        """
        async for page in self.iter_service_teams(
            fields_service_team=fields_service_team,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_service_teams,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-teams",
            summary="Get Service Teams",
            description="Returns the Helpdesk support teams for the calling company, one page at a time.\n\nFollow ``links.next`` to fetch the next page. Results are sorted by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_ticket(
        self,
        id: str,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseDocument | _D:
        """Get Service Ticket.

        Returns one Helpdesk ticket by ``id``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-tickets/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_ticket is not None:
            params["fields[service-ticket]"] = ",".join(
                str(_x) for _x in fields_service_ticket
            )
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseDocument | _D",
            _to_response(
                ServiceTicketResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-tickets/{id}",
            summary="Get Service Ticket",
            description="Returns one Helpdesk ticket by ``id``.\n\nPass ``include=service-team`` or ``include=service-ticket-csat-response`` to get the related team or CSAT response in the same response.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_ticket_csat_response(
        self,
        id: str,
        *,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketCSATResponseResponseDataWrapper | _D:
        """Get Service Ticket Csat Response.

        Returns one ticket CSAT response by ``id``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-ticket-csat-responses/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketCSATResponseResponseDataWrapper | _D",
            _to_response(
                ServiceTicketCSATResponseResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_ticket_csat_response,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-ticket-csat-responses/{id}",
            summary="Get Service Ticket Csat Response",
            description="Returns one ticket CSAT response by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_ticket_csat_survey(
        self,
        id: str,
        *,
        fields_service_ticket_csat_survey: Annotated[
            list[_ServiceTicketCsatSurveyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketCSATSurveyResponseDataWrapper | _D:
        """Get Service Ticket Csat Survey.

        Returns the account's CSAT survey by ``id``, which is the account's ID.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-ticket-csat-surveys/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_ticket_csat_survey is not None:
            params["fields[service-ticket-csat-survey]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_survey
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketCSATSurveyResponseDataWrapper | _D",
            _to_response(
                ServiceTicketCSATSurveyResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_ticket_csat_survey,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-ticket-csat-surveys/{id}",
            summary="Get Service Ticket Csat Survey",
            description="Returns the account's CSAT survey by ``id``, which is the account's ID.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_ticket_csat_surveys(
        self,
        *,
        fields_service_ticket_csat_survey: Annotated[
            list[_ServiceTicketCsatSurveyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketCSATSurveyResponseDataListWrapper | _D:
        """Get Service Ticket Csat Surveys.

        Returns the account's CSAT survey.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/service-ticket-csat-surveys"
        params: dict[str, Any] = {}
        if fields_service_ticket_csat_survey is not None:
            params["fields[service-ticket-csat-survey]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_survey
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketCSATSurveyResponseDataListWrapper | _D",
            _to_response(
                ServiceTicketCSATSurveyResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_ticket_csat_surveys,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-ticket-csat-surveys",
            summary="Get Service Ticket Csat Surveys",
            description="Returns the account's CSAT survey.\n\nThere is one survey per account. Use its questions to submit a ticket CSAT response.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_ticket_for_customer_agent_conversation(
        self,
        id: str,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseDocument | _D:
        """Get Service Ticket for Customer Agent Conversation.

        Returns the Helpdesk ticket a conversation belongs to, if it has one.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}/service-ticket"
        params: dict[str, Any] = {}
        if fields_service_ticket is not None:
            params["fields[service-ticket]"] = ",".join(
                str(_x) for _x in fields_service_ticket
            )
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseDocument | _D",
            _to_response(
                ServiceTicketResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_ticket_for_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}/service-ticket",
            summary="Get Service Ticket for Customer Agent Conversation",
            description="Returns the Helpdesk ticket a conversation belongs to, if it has one.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_customer_agent_conversation_service_ticket = _deprecated_alias(
        "get_customer_agent_conversation_service_ticket",
        "get_service_ticket_for_customer_agent_conversation",
    )

    async def get_service_ticket_id_for_customer_agent_conversation(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseIdOnlyDataWrapper | _D:
        """Get Service Ticket ID for Customer Agent Conversation.

        Returns the Helpdesk ticket a conversation belongs to, if it has one.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}/relationships/service-ticket"
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
        return cast(
            "ServiceTicketResponseIdOnlyDataWrapper | _D",
            _to_response(
                ServiceTicketResponseIdOnlyDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_service_ticket_id_for_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}/relationships/service-ticket",
            summary="Get Service Ticket ID for Customer Agent Conversation",
            description="Returns the Helpdesk ticket a conversation belongs to, if it has one.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_customer_agent_conversation_relationships_service_ticket = _deprecated_alias(
        "get_customer_agent_conversation_relationships_service_ticket",
        "get_service_ticket_id_for_customer_agent_conversation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_service_tickets(
        self,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile.id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseDataListWrapper | _D:
        """Get Service Tickets.

        Returns Helpdesk tickets, newest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/service-tickets"
        params: dict[str, Any] = {}
        if fields_service_ticket is not None:
            params["fields[service-ticket]"] = ",".join(
                str(_x) for _x in fields_service_ticket
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseDataListWrapper | _D",
            _to_response(
                ServiceTicketResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_service_tickets(
        self,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile.id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTicketResponseDataListWrapper | _D]:
        """Iterate every page of `/api/service-tickets`, calling `get_service_tickets`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_service_tickets(
                fields_service_ticket=fields_service_ticket,
                filter=filter,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_service_tickets_items(
        self,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `profile.id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTicketResponseData | _D]:
        """Iterate every resource of `/api/service-tickets`, across pages: the
        items of each page `iter_service_tickets` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_service_tickets`).
        """
        async for page in self.iter_service_tickets(
            fields_service_ticket=fields_service_ticket,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_service_tickets,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-tickets",
            summary="Get Service Tickets",
            description="Returns Helpdesk tickets, newest first.\n\nFilter by ``profile.id`` to get one customer's tickets.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={"profile.id": {"operators": ["equals"]}},
        ),
    )

    async def get_ticket_ids_for_service_team(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseIdOnlyDataListWrapper | _D:
        """Get Ticket IDs for Service Team.

        Returns the team's tickets, newest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-teams/{_path_segment(id)}/relationships/service-tickets"
        params: dict[str, Any] = {}
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ServiceTicketResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_ticket_ids_for_service_team(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTicketResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/service-teams/{id}/relationships/service-tickets`, calling `get_ticket_ids_for_service_team`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_ticket_ids_for_service_team(
                id=id,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_ticket_ids_for_service_team_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTicketResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/service-teams/{id}/relationships/service-tickets`, across pages: the
        items of each page `iter_ticket_ids_for_service_team` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_ticket_ids_for_service_team`).
        """
        async for page in self.iter_ticket_ids_for_service_team(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_ticket_ids_for_service_team,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-teams/{id}/relationships/service-tickets",
            summary="Get Ticket IDs for Service Team",
            description="Returns the team's tickets, newest first.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_team_relationships_tickets = _deprecated_alias(
        "get_service_team_relationships_tickets", "get_ticket_ids_for_service_team"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tickets_for_service_team(
        self,
        id: str,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseDataList | _D:
        """Get Tickets for Service Team.

        Returns the team's tickets, newest first.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/service-teams/{_path_segment(id)}/service-tickets"
        params: dict[str, Any] = {}
        if fields_service_ticket is not None:
            params["fields[service-ticket]"] = ",".join(
                str(_x) for _x in fields_service_ticket
            )
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_size is not None:
            params["page[size]"] = page_size
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseDataList | _D",
            _to_response(
                ServiceTicketResponseDataList,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_tickets_for_service_team(
        self,
        id: str,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTicketResponseDataList | _D]:
        """Iterate every page of `/api/service-teams/{id}/service-tickets`, calling `get_tickets_for_service_team`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_tickets_for_service_team(
                id=id,
                fields_service_ticket=fields_service_ticket,
                fields_service_team=fields_service_team,
                fields_service_ticket_csat_response=fields_service_ticket_csat_response,
                include=include,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_tickets_for_service_team_items(
        self,
        id: str,
        *,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ServiceTicketResponseData | _D]:
        """Iterate every resource of `/api/service-teams/{id}/service-tickets`, across pages: the
        items of each page `iter_tickets_for_service_team` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_tickets_for_service_team`).
        """
        async for page in self.iter_tickets_for_service_team(
            id=id,
            fields_service_ticket=fields_service_ticket,
            fields_service_team=fields_service_team,
            fields_service_ticket_csat_response=fields_service_ticket_csat_response,
            include=include,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_tickets_for_service_team,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/service-teams/{id}/service-tickets",
            summary="Get Tickets for Service Team",
            description="Returns the team's tickets, newest first.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_service_team_tickets = _deprecated_alias(
        "get_service_team_tickets", "get_tickets_for_service_team"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_service_setting(
        self,
        id: str,
        body: ServiceSettingUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateServiceSettingAttributes
        | ServiceSettingUpdateRequestRequest
        | None = None,
        fields_service_setting: Annotated[
            list[_ServiceSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceSettingResponseDataWrapper | _D | None:
        """Update Service Setting.

        Updates the account's Helpdesk settings.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/service-settings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_setting is not None:
            params["fields[service-setting]"] = ",".join(
                str(_x) for _x in fields_service_setting
            )
        payload = _build_body(
            ServiceSettingUpdateRequestRequestDataWrapper,
            body,
            resource_type="service-setting",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceSettingResponseDataWrapper | _D | None",
            _to_response(
                ServiceSettingResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_service_setting,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/service-settings/{id}",
            summary="Update Service Setting",
            description="Updates the account's Helpdesk settings.\n\nGroups you omit are left unchanged. Sending ``weekly_hours`` replaces the whole week.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_service_ticket(
        self,
        id: str,
        body: ServiceTicketUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateServiceTicketAttributes
        | ServiceTicketUpdateRequestRequest
        | None = None,
        relationships: UpdateServiceTicketRelationships | None = None,
        fields_service_ticket: Annotated[
            list[_ServiceTicketFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_team: Annotated[
            list[_ServiceTeamFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_service_ticket_csat_response: Annotated[
            list[_ServiceTicketCsatResponseFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["service-team", "service-ticket-csat-response"]] | None,
            Field(
                description="Include related service-team or service-ticket-csat-response."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ServiceTicketResponseDocument | _D | None:
        """Update Service Ticket.

        Updates one Helpdesk ticket's status, team or assignee.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/service-tickets/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_service_ticket is not None:
            params["fields[service-ticket]"] = ",".join(
                str(_x) for _x in fields_service_ticket
            )
        if fields_service_team is not None:
            params["fields[service-team]"] = ",".join(
                str(_x) for _x in fields_service_team
            )
        if fields_service_ticket_csat_response is not None:
            params["fields[service-ticket-csat-response]"] = ",".join(
                str(_x) for _x in fields_service_ticket_csat_response
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            ServiceTicketUpdateRequestRequestDataWrapper,
            body,
            resource_type="service-ticket",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "service-team": ("service-team", "service-team", False),
                "assignee": ("assignee", "user", False),
                "tags": ("tags", "tag", True),
            },
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ServiceTicketResponseDocument | _D | None",
            _to_response(
                ServiceTicketResponseDocument,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_service_ticket,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/service-tickets/{id}",
            summary="Update Service Ticket",
            description="Updates one Helpdesk ticket's status, team or assignee.\n\nClosed web chat and Instagram tickets can't be reopened.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
