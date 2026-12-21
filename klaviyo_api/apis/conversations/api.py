# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import _build_body, _to_response
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    ConversationMessageCreateQuery,
    ConversationMessageCreateQueryAttributes,
)

from .params import (
    CreateConversationMessageAttributes,
    CreateConversationMessageRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport


class AsyncConversations(Generic[_D]):
    """Klaviyo Conversations endpoints. Accessed as `client.Conversations` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def create_conversation_message(
        self,
        body: ConversationMessageCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateConversationMessageAttributes
        | ConversationMessageCreateQueryAttributes
        | None = None,
        relationships: CreateConversationMessageRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create Conversation Message.

        Send an outbound message to a conversation.

        Scopes: `conversations:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/conversation-messages"
        payload = _build_body(
            ConversationMessageCreateQuery,
            body,
            resource_type="conversation-message",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"conversation": ("conversation", "conversation", False)},
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_conversation_message,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/conversation-messages",
            summary="Create Conversation Message",
            description="Send an outbound message to a conversation.\n\nRequires account-level enablement. To request access, reach out in the [developer community](https://community.klaviyo.com/groups/developer-group-64).",
            scopes=("conversations:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
