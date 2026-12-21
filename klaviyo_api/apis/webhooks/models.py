from __future__ import annotations
from typing import Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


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


class Links(KlaviyoModel):
    self: str


class PatchWebhookResponseAttributes(KlaviyoModel):
    name: Annotated[
        str, Field(description="A name for the webhook.", examples=["My Webhook"])
    ]
    description: Annotated[
        str | None,
        Field(
            description="A description for the webhook.",
            examples=["A webhook for sms events"],
        ),
    ] = None
    endpoint_url: Annotated[
        str,
        Field(
            description="The url to send webhook requests to, truncated for security.",
            examples=["https://www.example.com"],
        ),
    ]
    enabled: Annotated[bool, Field(description="Is the webhook enabled.")]
    created_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the webhook was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T01:23:45+00:00"],
        ),
    ] = None
    updated_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the webhook was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm)",
            examples=["2022-11-08T01:23:45+00:00"],
        ),
    ] = None


class PostWebhookResponseAttributes(PatchWebhookResponseAttributes):
    pass


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class WebhookCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str, Field(description="A name for the webhook.", examples=["My Webhook"])
    ]
    description: Annotated[
        str | None,
        Field(
            description="A description for the webhook.",
            examples=["A webhook for sms events"],
        ),
    ] = None
    endpoint_url: Annotated[
        str,
        Field(
            description="A url to send webhook calls to. Must be https.",
            examples=["https://www.example.com/example/path"],
        ),
    ]
    secret_key: Annotated[
        str,
        Field(
            description="A secret key, that will be used for webhook request signing.",
            examples=["INSERT_SECRET_KEY"],
        ),
    ]


class WebhookPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str | None, Field(description="A name for the webhook.")] = None
    description: Annotated[
        str | None, Field(description="A description for the webhook.")
    ] = None
    endpoint_url: Annotated[
        str | None,
        Field(
            description="A url to send webhook calls to. Must be https.",
            examples=["https://www.example.com/example/path"],
        ),
    ] = None
    secret_key: Annotated[
        str | None,
        Field(
            description="A secret key, that will be used for webhook request signing."
        ),
    ] = None
    enabled: Annotated[bool | None, Field(description="Is the webhook enabled.")] = None


class WebhookResponseAttributes(PatchWebhookResponseAttributes):
    pass


class WebhookTopicEnum(RootModel[Literal["webhook-topic"]]):
    root: Annotated[Literal["webhook-topic"], Field(title="WebhookTopicEnum")]


class WebhookTopicResponseResource(KlaviyoModel):
    type: Annotated[Literal["webhook-topic"], Field(title="WebhookTopicEnum")]
    id: Annotated[
        str,
        Field(
            description="The ID of the webhook topic.",
            examples=["event:klaviyo.sent_sms"],
        ),
    ]
    links: Links


class GetWebhookTopicResponse(KlaviyoModel):
    data: WebhookTopicResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetWebhookTopicResponseCollection(KlaviyoModel):
    data: list[WebhookTopicResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class WebhookTopicResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["webhook-topic"], Field(title="WebhookTopicEnum")] = (
        "webhook-topic"
    )
    id: str


class PatchWebhookResponseRelationshipsWebhookTopics(KlaviyoModel):
    data: list[WebhookTopicResponseResource | WebhookTopicResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class PatchWebhookResponseRelationships(KlaviyoModel):
    webhook_topics: Annotated[
        PatchWebhookResponseRelationshipsWebhookTopics | None,
        Field(
            alias="webhook-topics",
            title="PatchWebhookResponseRelationshipsWebhookTopics",
        ),
    ] = None


class PatchWebhookResponseData(KlaviyoModel):
    type: Annotated[Literal["webhook"], Field(title="WebhookEnum")] = "webhook"
    id: Annotated[
        str,
        Field(
            description="The ID of the webhook.",
            examples=["01HF7AYTK76RHR4F17G6DGTRGF"],
        ),
    ]
    attributes: Annotated[
        PatchWebhookResponseAttributes, Field(title="PatchWebhookResponseAttributes")
    ]
    relationships: Annotated[
        PatchWebhookResponseRelationships | None,
        Field(title="PatchWebhookResponseRelationships"),
    ] = None
    links: Links


class PatchWebhookResponse(KlaviyoModel):
    data: Annotated[PatchWebhookResponseData, Field(title="PatchWebhookResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostWebhookResponseRelationshipsWebhookTopics(
    PatchWebhookResponseRelationshipsWebhookTopics
):
    pass


class PostWebhookResponseRelationships(KlaviyoModel):
    webhook_topics: Annotated[
        PostWebhookResponseRelationshipsWebhookTopics | None,
        Field(
            alias="webhook-topics",
            title="PostWebhookResponseRelationshipsWebhookTopics",
        ),
    ] = None


class PostWebhookResponseData(KlaviyoModel):
    type: Annotated[Literal["webhook"], Field(title="WebhookEnum")] = "webhook"
    id: Annotated[
        str,
        Field(
            description="The ID of the webhook.",
            examples=["01HF7AYTK76RHR4F17G6DGTRGF"],
        ),
    ]
    attributes: Annotated[
        PostWebhookResponseAttributes, Field(title="PostWebhookResponseAttributes")
    ]
    relationships: Annotated[
        PostWebhookResponseRelationships | None,
        Field(title="PostWebhookResponseRelationships"),
    ] = None
    links: Links


class PostWebhookResponse(KlaviyoModel):
    data: Annotated[PostWebhookResponseData, Field(title="PostWebhookResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class WebhookCreateQueryRelationshipsWebhookTopics(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[WebhookTopicResourceIdentifier]


class WebhookCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    webhook_topics: Annotated[
        WebhookCreateQueryRelationshipsWebhookTopics,
        Field(
            alias="webhook-topics", title="WebhookCreateQueryRelationshipsWebhookTopics"
        ),
    ]


class WebhookCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["webhook"], Field(title="WebhookEnum")] = "webhook"
    attributes: Annotated[
        WebhookCreateQueryAttributes, Field(title="WebhookCreateQueryAttributes")
    ]
    relationships: Annotated[
        WebhookCreateQueryRelationships, Field(title="WebhookCreateQueryRelationships")
    ]


class WebhookPartialUpdateQueryRelationshipsWebhookTopics(
    WebhookCreateQueryRelationshipsWebhookTopics
):
    pass


class WebhookPartialUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    webhook_topics: Annotated[
        WebhookPartialUpdateQueryRelationshipsWebhookTopics | None,
        Field(
            alias="webhook-topics",
            title="WebhookPartialUpdateQueryRelationshipsWebhookTopics",
        ),
    ] = None


class WebhookPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["webhook"], Field(title="WebhookEnum")] = "webhook"
    id: Annotated[str | None, Field(description="The ID of the webhook.")] = None
    attributes: Annotated[
        WebhookPartialUpdateQueryAttributes,
        Field(title="WebhookPartialUpdateQueryAttributes"),
    ]
    relationships: Annotated[
        WebhookPartialUpdateQueryRelationships | None,
        Field(title="WebhookPartialUpdateQueryRelationships"),
    ] = None


class WebhookResponseRelationshipsWebhookTopics(
    PatchWebhookResponseRelationshipsWebhookTopics
):
    pass


class WebhookResponseRelationships(KlaviyoModel):
    webhook_topics: Annotated[
        WebhookResponseRelationshipsWebhookTopics | None,
        Field(
            alias="webhook-topics", title="WebhookResponseRelationshipsWebhookTopics"
        ),
    ] = None


class WebhookResponseResource(KlaviyoModel):
    type: Annotated[Literal["webhook"], Field(title="WebhookEnum")] = "webhook"
    id: Annotated[
        str,
        Field(
            description="The ID of the webhook.",
            examples=["01HF7AYTK76RHR4F17G6DGTRGF"],
        ),
    ]
    attributes: Annotated[
        WebhookResponseAttributes, Field(title="WebhookResponseAttributes")
    ]
    relationships: Annotated[
        WebhookResponseRelationships | None, Field(title="WebhookResponseRelationships")
    ] = None
    links: Links


class GetWebhookResponseCollection(KlaviyoModel):
    data: list[WebhookResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[WebhookTopicResponseResource] | None = None


class GetWebhookResponse(KlaviyoModel):
    data: WebhookResponseResource
    included: list[WebhookTopicResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class WebhookCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: WebhookCreateQueryResource


class WebhookPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: WebhookPartialUpdateQueryResource
