# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    GetWebhookResponse,
    GetWebhookResponseCollection,
    GetWebhookTopicResponse,
    GetWebhookTopicResponseCollection,
    PatchWebhookResponse,
    PostWebhookResponse,
    WebhookCreateQuery,
    WebhookCreateQueryAttributes,
    WebhookPartialUpdateQuery,
    WebhookPartialUpdateQueryAttributes,
)

from .params import (
    CreateWebhookAttributes,
    CreateWebhookRelationships,
    UpdateWebhookAttributes,
    UpdateWebhookRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_WebhookFields = Literal[
    "created_at", "description", "enabled", "endpoint_url", "id", "name", "updated_at"
]
_WebhookTopicFields = Literal["id"]


class AsyncWebhooks(Generic[_D]):
    """Klaviyo Webhooks endpoints. Accessed as `client.Webhooks` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_webhook(
        self,
        body: WebhookCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateWebhookAttributes
        | WebhookCreateQueryAttributes
        | None = None,
        relationships: CreateWebhookRelationships | None = None,
        fields_webhook: Annotated[
            list[_WebhookFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostWebhookResponse | _D | None:
        """Create Webhook.

        Create a new Webhook

        Scopes: `webhooks:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/webhooks"
        params: dict[str, Any] = {}
        if fields_webhook is not None:
            params["fields[webhook]"] = ",".join(str(_x) for _x in fields_webhook)
        payload = _build_body(
            WebhookCreateQuery,
            body,
            resource_type="webhook",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "webhook-topics": ("webhook-topics", "webhook-topic", True)
            },
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostWebhookResponse | _D | None",
            _to_response(
                PostWebhookResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_webhook,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/webhooks",
            summary="Create Webhook",
            description="Create a new Webhook",
            scopes=("webhooks:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    async def delete_webhook(
        self,
        id: Annotated[str, Field(description="The ID of the webhook.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Webhook.

        Delete a webhook with the given ID.

        Scopes: `webhooks:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/webhooks/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_webhook,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/webhooks/{id}",
            summary="Delete Webhook",
            description="Delete a webhook with the given ID.",
            scopes=("webhooks:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_webhook(
        self,
        id: Annotated[str, Field(description="The ID of the webhook.")],
        *,
        fields_webhook_topic: Annotated[
            list[_WebhookTopicFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_webhook: Annotated[
            list[_WebhookFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["webhook-topics"]] | None,
            Field(description="Include related webhook-topics."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetWebhookResponse | _D:
        """Get Webhook.

        Get the webhook with the given ID.

        Scopes: `webhooks:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/webhooks/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_webhook_topic is not None:
            params["fields[webhook-topic]"] = ",".join(
                str(_x) for _x in fields_webhook_topic
            )
        if fields_webhook is not None:
            params["fields[webhook]"] = ",".join(str(_x) for _x in fields_webhook)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetWebhookResponse | _D",
            _to_response(
                GetWebhookResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_webhook,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/webhooks/{id}",
            summary="Get Webhook",
            description="Get the webhook with the given ID.",
            scopes=("webhooks:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_webhook_topic(
        self,
        id: Annotated[str, Field(description="The ID of the webhook topic.")],
        *,
        fields_webhook_topic: Annotated[
            list[_WebhookTopicFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetWebhookTopicResponse | _D:
        """Get Webhook Topic.

        Get the webhook topic with the given ID.

        Scopes: `webhooks:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/webhook-topics/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_webhook_topic is not None:
            params["fields[webhook-topic]"] = ",".join(
                str(_x) for _x in fields_webhook_topic
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetWebhookTopicResponse | _D",
            _to_response(
                GetWebhookTopicResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_webhook_topic,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/webhook-topics/{id}",
            summary="Get Webhook Topic",
            description="Get the webhook topic with the given ID.",
            scopes=("webhooks:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_webhook_topics(
        self,
        *,
        fields_webhook_topic: Annotated[
            list[_WebhookTopicFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetWebhookTopicResponseCollection | _D:
        """Get Webhook Topics.

        Get all webhook topics in a Klaviyo account.

        Scopes: `webhooks:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = "/api/webhook-topics"
        params: dict[str, Any] = {}
        if fields_webhook_topic is not None:
            params["fields[webhook-topic]"] = ",".join(
                str(_x) for _x in fields_webhook_topic
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetWebhookTopicResponseCollection | _D",
            _to_response(
                GetWebhookTopicResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_webhook_topics,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/webhook-topics",
            summary="Get Webhook Topics",
            description="Get all webhook topics in a Klaviyo account.",
            scopes=("webhooks:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_webhooks(
        self,
        *,
        fields_webhook_topic: Annotated[
            list[_WebhookTopicFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_webhook: Annotated[
            list[_WebhookFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["webhook-topics"]] | None,
            Field(description="Include related webhook-topics."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetWebhookResponseCollection | _D:
        """Get Webhooks.

        Get all webhooks in an account.

        Scopes: `webhooks:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = "/api/webhooks"
        params: dict[str, Any] = {}
        if fields_webhook_topic is not None:
            params["fields[webhook-topic]"] = ",".join(
                str(_x) for _x in fields_webhook_topic
            )
        if fields_webhook is not None:
            params["fields[webhook]"] = ",".join(str(_x) for _x in fields_webhook)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetWebhookResponseCollection | _D",
            _to_response(
                GetWebhookResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_webhooks,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/webhooks",
            summary="Get Webhooks",
            description="Get all webhooks in an account.",
            scopes=("webhooks:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_webhook(
        self,
        id: Annotated[str, Field(description="The ID of the webhook.")],
        body: WebhookPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateWebhookAttributes
        | WebhookPartialUpdateQueryAttributes
        | None = None,
        relationships: UpdateWebhookRelationships | None = None,
        fields_webhook: Annotated[
            list[_WebhookFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchWebhookResponse | _D | None:
        """Update Webhook.

        Update the webhook with the given ID.

        Scopes: `webhooks:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/webhooks/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_webhook is not None:
            params["fields[webhook]"] = ",".join(str(_x) for _x in fields_webhook)
        payload = _build_body(
            WebhookPartialUpdateQuery,
            body,
            resource_type="webhook",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "webhook-topics": ("webhook-topics", "webhook-topic", True)
            },
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchWebhookResponse | _D | None",
            _to_response(
                PatchWebhookResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_webhook,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/webhooks/{id}",
            summary="Update Webhook",
            description="Update the webhook with the given ID.",
            scopes=("webhooks:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
