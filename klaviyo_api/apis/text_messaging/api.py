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

from .models import (
    GetTextMessagingConfigurationResponse,
    GetTextMessagingSenderMessagingSenderRegistrationRelationshipResponse,
    GetTextMessagingSenderRegistrationResponse,
    GetTextMessagingSenderResponse,
    GetTextMessagingSenderResponseCollection,
    PostTextMessagingConfigurationResponse,
    PostTextMessagingSenderRegistrationResponse,
    PostTextMessagingSenderResponse,
    TextMessagingConfigurationCreateQuery,
    TextMessagingConfigurationCreateQueryAttributes,
    TextMessagingSenderCreateQuery,
    TextMessagingSenderCreateQueryAttributes,
    TextMessagingSenderRegistrationCreateQuery,
    TextMessagingSenderRegistrationCreateQueryAttributes,
    TextMessagingSenderResponseResource,
)

from .params import (
    CreateTextMessagingConfigurationAttributes,
    CreateTextMessagingSenderAttributes,
    CreateTextMessagingSenderRegistrationAttributes,
    CreateTextMessagingSenderRegistrationRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_TextMessagingConfigurationFields = Literal[
    "created_at", "id", "opt_out_language", "org_prefix", "status", "updated_at"
]
_TextMessagingSenderFields = Literal[
    "created_at",
    "forwarding_number",
    "id",
    "sender_details",
    "sender_details.country",
    "sender_identifier",
    "sender_type",
    "status",
]
_TextMessagingSenderRegistrationFields = Literal[
    "created_at", "decided_at", "failures", "id", "status", "submitted_at", "updated_at"
]


class AsyncTextMessaging(Generic[_D]):
    """Klaviyo TextMessaging endpoints. Accessed as `client.TextMessaging` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_text_messaging_configuration(
        self,
        body: TextMessagingConfigurationCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTextMessagingConfigurationAttributes
        | TextMessagingConfigurationCreateQueryAttributes
        | None = None,
        fields_text_messaging_configuration: Annotated[
            list[_TextMessagingConfigurationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTextMessagingConfigurationResponse | _D | None:
        """Create Text Messaging Configuration.

        Create the SMS account for the calling company.

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/text-messaging-configurations"
        params: dict[str, Any] = {}
        if fields_text_messaging_configuration is not None:
            params["fields[text-messaging-configuration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_configuration
            )
        payload = _build_body(
            TextMessagingConfigurationCreateQuery,
            body,
            resource_type="text-messaging-configuration",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTextMessagingConfigurationResponse | _D | None",
            _to_response(
                PostTextMessagingConfigurationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_text_messaging_configuration,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/text-messaging-configurations",
            summary="Create Text Messaging Configuration",
            description="Create the SMS account for the calling company.",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_text_messaging_sender(
        self,
        body: TextMessagingSenderCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTextMessagingSenderAttributes
        | TextMessagingSenderCreateQueryAttributes
        | None = None,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender-registration"]] | None,
            Field(description="Include related text-messaging-sender-registration."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTextMessagingSenderResponse | _D | None:
        """Create Text Messaging Sender.

        Create a sender and submit its initial registration.

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/text-messaging-senders"
        params: dict[str, Any] = {}
        if fields_text_messaging_sender_registration is not None:
            params["fields[text-messaging-sender-registration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender_registration
            )
        if fields_text_messaging_sender is not None:
            params["fields[text-messaging-sender]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            TextMessagingSenderCreateQuery,
            body,
            resource_type="text-messaging-sender",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTextMessagingSenderResponse | _D | None",
            _to_response(
                PostTextMessagingSenderResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_text_messaging_sender,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/text-messaging-senders",
            summary="Create Text Messaging Sender",
            description="Create a sender and submit its initial registration.\n\nA toll-free number is provisioned in all supported regions (US + CA), so the response is the sender for the requested country and the sibling-region sender also appears in list/retrieve.",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_text_messaging_sender_registration(
        self,
        body: TextMessagingSenderRegistrationCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTextMessagingSenderRegistrationAttributes
        | TextMessagingSenderRegistrationCreateQueryAttributes
        | None = None,
        relationships: CreateTextMessagingSenderRegistrationRelationships | None = None,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender"]] | None,
            Field(description="Include related text-messaging-sender."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTextMessagingSenderRegistrationResponse | _D | None:
        """Create Text Messaging Sender Registration.

        Submit a new registration for an existing sender (resubmission).

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/text-messaging-sender-registrations"
        params: dict[str, Any] = {}
        if fields_text_messaging_sender_registration is not None:
            params["fields[text-messaging-sender-registration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender_registration
            )
        if fields_text_messaging_sender is not None:
            params["fields[text-messaging-sender]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            TextMessagingSenderRegistrationCreateQuery,
            body,
            resource_type="text-messaging-sender-registration",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "text-messaging-sender": (
                    "text-messaging-sender",
                    "text-messaging-sender",
                    False,
                )
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTextMessagingSenderRegistrationResponse | _D | None",
            _to_response(
                PostTextMessagingSenderRegistrationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_text_messaging_sender_registration,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/text-messaging-sender-registrations",
            summary="Create Text Messaging Sender Registration",
            description="Submit a new registration for an existing sender (resubmission).",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_messaging_sender_registration_for_text_messaging_sender(
        self,
        id: Annotated[
            str,
            Field(description="The unique identifier of the text-messaging sender."),
        ],
        *,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTextMessagingSenderRegistrationResponse | _D | None:
        """Get Messaging Sender Registration for Text Messaging Sender.

        Return the most-recent registration for the given sender.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/text-messaging-senders/{_path_segment(id)}/text-messaging-sender-registration"
        params: dict[str, Any] = {}
        if fields_text_messaging_sender_registration is not None:
            params["fields[text-messaging-sender-registration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender_registration
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTextMessagingSenderRegistrationResponse | _D | None",
            _to_response(
                GetTextMessagingSenderRegistrationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_messaging_sender_registration_for_text_messaging_sender,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/text-messaging-senders/{id}/text-messaging-sender-registration",
            summary="Get Messaging Sender Registration for Text Messaging Sender",
            description="Return the most-recent registration for the given sender.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_text_messaging_sender_messaging_sender_registration = _deprecated_alias(
        "get_text_messaging_sender_messaging_sender_registration",
        "get_messaging_sender_registration_for_text_messaging_sender",
    )

    async def get_messaging_sender_registration_id_for_text_messaging_sender(
        self,
        id: Annotated[
            str,
            Field(description="The unique identifier of the text-messaging sender."),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> (
        GetTextMessagingSenderMessagingSenderRegistrationRelationshipResponse
        | _D
        | None
    ):
        """Get Messaging Sender Registration ID for Text Messaging Sender.

        Return the most-recent registration for the given sender.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/text-messaging-senders/{_path_segment(id)}/relationships/text-messaging-sender-registration"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTextMessagingSenderMessagingSenderRegistrationRelationshipResponse | _D | None",
            _to_response(
                GetTextMessagingSenderMessagingSenderRegistrationRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_messaging_sender_registration_id_for_text_messaging_sender,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/text-messaging-senders/{id}/relationships/text-messaging-sender-registration",
            summary="Get Messaging Sender Registration ID for Text Messaging Sender",
            description="Return the most-recent registration for the given sender.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_text_messaging_sender_relationships_messaging_sender_registration = (
        _deprecated_alias(
            "get_text_messaging_sender_relationships_messaging_sender_registration",
            "get_messaging_sender_registration_id_for_text_messaging_sender",
        )
    )

    @requires_dict_responses_for_sparse_fields
    async def get_text_messaging_configuration(
        self,
        id: Annotated[
            str,
            Field(
                description="The unique identifier for this text messaging configuration (must equal the caller's company id)."
            ),
        ],
        *,
        fields_text_messaging_configuration: Annotated[
            list[_TextMessagingConfigurationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTextMessagingConfigurationResponse | _D:
        """Get Text Messaging Configuration.

        Retrieve the SMS account for the calling company.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/text-messaging-configurations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_text_messaging_configuration is not None:
            params["fields[text-messaging-configuration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_configuration
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTextMessagingConfigurationResponse | _D",
            _to_response(
                GetTextMessagingConfigurationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_text_messaging_configuration,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/text-messaging-configurations/{id}",
            summary="Get Text Messaging Configuration",
            description="Retrieve the SMS account for the calling company.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_text_messaging_sender(
        self,
        id: Annotated[
            str,
            Field(description="The unique identifier for the text-messaging sender."),
        ],
        *,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender-registration"]] | None,
            Field(description="Include related text-messaging-sender-registration."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTextMessagingSenderResponse | _D:
        """Get Text Messaging Sender.

        Retrieve a single text-messaging sender by ID.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/text-messaging-senders/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_text_messaging_sender_registration is not None:
            params["fields[text-messaging-sender-registration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender_registration
            )
        if fields_text_messaging_sender is not None:
            params["fields[text-messaging-sender]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTextMessagingSenderResponse | _D",
            _to_response(
                GetTextMessagingSenderResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_text_messaging_sender,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/text-messaging-senders/{id}",
            summary="Get Text Messaging Sender",
            description="Retrieve a single text-messaging sender by ID.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_text_messaging_sender_registration(
        self,
        id: Annotated[
            str, Field(description="The unique identifier of the sender registration.")
        ],
        *,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender"]] | None,
            Field(description="Include related text-messaging-sender."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTextMessagingSenderRegistrationResponse | _D:
        """Get Text Messaging Sender Registration.

        Retrieve a sender registration by ID.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/text-messaging-sender-registrations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_text_messaging_sender_registration is not None:
            params["fields[text-messaging-sender-registration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender_registration
            )
        if fields_text_messaging_sender is not None:
            params["fields[text-messaging-sender]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTextMessagingSenderRegistrationResponse | _D",
            _to_response(
                GetTextMessagingSenderRegistrationResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_text_messaging_sender_registration,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/text-messaging-sender-registrations/{id}",
            summary="Get Text Messaging Sender Registration",
            description="Retrieve a sender registration by ID.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_text_messaging_senders(
        self,
        *,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender-registration"]] | None,
            Field(description="Include related text-messaging-sender-registration."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 20.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTextMessagingSenderResponseCollection | _D:
        """Get Text Messaging Senders.

        List the calling company's text-messaging senders.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/text-messaging-senders"
        params: dict[str, Any] = {}
        if fields_text_messaging_sender_registration is not None:
            params["fields[text-messaging-sender-registration]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender_registration
            )
        if fields_text_messaging_sender is not None:
            params["fields[text-messaging-sender]"] = ",".join(
                str(_x) for _x in fields_text_messaging_sender
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTextMessagingSenderResponseCollection | _D",
            _to_response(
                GetTextMessagingSenderResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_text_messaging_senders(
        self,
        *,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender-registration"]] | None,
            Field(description="Include related text-messaging-sender-registration."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 20.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTextMessagingSenderResponseCollection | _D]:
        """Iterate every page of `/api/text-messaging-senders`, calling `get_text_messaging_senders`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_text_messaging_senders(
                fields_text_messaging_sender_registration=fields_text_messaging_sender_registration,
                fields_text_messaging_sender=fields_text_messaging_sender,
                include=include,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_text_messaging_senders_items(
        self,
        *,
        fields_text_messaging_sender_registration: Annotated[
            list[_TextMessagingSenderRegistrationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_text_messaging_sender: Annotated[
            list[_TextMessagingSenderFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["text-messaging-sender-registration"]] | None,
            Field(description="Include related text-messaging-sender-registration."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 20.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[TextMessagingSenderResponseResource | _D]:
        """Iterate every resource of `/api/text-messaging-senders`, across pages: the
        items of each page `iter_text_messaging_senders` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_text_messaging_senders`).
        """
        async for page in self.iter_text_messaging_senders(
            fields_text_messaging_sender_registration=fields_text_messaging_sender_registration,
            fields_text_messaging_sender=fields_text_messaging_sender,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_text_messaging_senders,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/text-messaging-senders",
            summary="Get Text Messaging Senders",
            description="List the calling company's text-messaging senders.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
