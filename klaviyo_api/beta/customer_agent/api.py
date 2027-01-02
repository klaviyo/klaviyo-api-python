# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, BinaryIO, Generic, Literal, TYPE_CHECKING, cast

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
    AgentKnowledgeCreateRequestRequest,
    AgentKnowledgeCreateRequestRequestDataWrapper,
    AgentKnowledgeResponseData,
    AgentKnowledgeResponseDataListWrapper,
    AgentKnowledgeResponseDataWrapper,
    AgentKnowledgeUpdateRequestRequest,
    AgentKnowledgeUpdateRequestRequestDataWrapper,
    AgentSecretCreateRequestRequest,
    AgentSecretCreateRequestRequestDataWrapper,
    AgentSecretResponseData,
    AgentSecretResponseDataListWrapper,
    AgentSecretResponseDataWrapper,
    AgentSecretResponseIdOnlyData,
    AgentSecretResponseIdOnlyDataListWrapper,
    AgentSecretUpdateRequestRequest,
    AgentSecretUpdateRequestRequestDataWrapper,
    AgentSkillCreateRequestRequest,
    AgentSkillCreateRequestRequestDataWrapper,
    AgentSkillResponseData,
    AgentSkillResponseDataListWrapper,
    AgentSkillResponseDataWrapper,
    AgentSkillResponseIdOnlyData,
    AgentSkillResponseIdOnlyDataListWrapper,
    AgentSkillUpdateRequestRequest,
    AgentSkillUpdateRequestRequestDataWrapper,
    AgentToolCreateRequestRequest,
    AgentToolCreateRequestRequestDataWrapper,
    AgentToolResponseData,
    AgentToolResponseDataListWrapper,
    AgentToolResponseDataWrapper,
    AgentToolResponseIdOnlyData,
    AgentToolResponseIdOnlyDataListWrapper,
    AgentToolUpdateRequestRequest,
    AgentToolUpdateRequestRequestDataWrapper,
    ConversationContextCreateResponseData,
    ConversationContextCreateResponseDataListWrapper,
    ConversationContextCreateResponseDataWrapper,
    ConversationContextCreateResponseIdOnlyData,
    ConversationContextCreateResponseIdOnlyDataListWrapper,
    ConversationCreateRequestRequest,
    ConversationCreateRequestRequestDataWrapper,
    ConversationResponseData,
    ConversationResponseDataListWrapper,
    ConversationResponseDataWrapper,
    ConversationUpdateRequestRequest,
    ConversationUpdateRequestRequestDataWrapper,
    CustomerAgentCreateRequestRequest,
    CustomerAgentCreateRequestRequestDataWrapper,
    CustomerAgentResponse20260415DataListWrapper,
    CustomerAgentResponse20260415DataWrapper,
    CustomerAgentResponseCreateRequestRequest,
    CustomerAgentResponseCreateRequestRequestDataWrapper,
    CustomerAgentResponseCreateResponseDataWrapper,
    CustomerAgentSkillValuesReportQueryRequest,
    CustomerAgentSkillValuesReportQueryRequestDataWrapper,
    CustomerAgentSkillValuesReportResponseDataWrapper,
    CustomerAgentToolValuesReportQueryRequest,
    CustomerAgentToolValuesReportQueryRequestDataWrapper,
    CustomerAgentToolValuesReportResponseDataWrapper,
    CustomerAgentUpdateRequest20260415Request,
    CustomerAgentUpdateRequest20260415RequestDataWrapper,
    CustomerAgentValuesReportQueryRequest,
    CustomerAgentValuesReportQueryRequestDataWrapper,
    CustomerAgentValuesReportResponseDataWrapper,
    MessageResponseData,
    MessageResponseDataListWrapper,
    MessageResponseIdOnlyData,
    MessageResponseIdOnlyDataListWrapper,
    SurveyResponseContextCreateRequestRequest,
    SurveyResponseContextCreateRequestRequestDataWrapper,
)

from .params import (
    CreateAgentKnowledgeItemAttributes,
    CreateAgentKnowledgeItemRelationships,
    CreateAgentSecretAttributes,
    CreateAgentSkillAttributes,
    CreateAgentSkillRelationships,
    CreateAgentToolAttributes,
    CreateCustomerAgentAttributes,
    CreateCustomerAgentConversationAttributes,
    CreateCustomerAgentConversationContextAttributes,
    CreateCustomerAgentConversationContextRelationships,
    CreateCustomerAgentConversationRelationships,
    CreateCustomerAgentResponseAttributes,
    CreateCustomerAgentResponseRelationships,
    QueryCustomerAgentSkillValuesAttributes,
    QueryCustomerAgentToolValuesAttributes,
    QueryCustomerAgentValuesAttributes,
    UpdateAgentKnowledgeItemAttributes,
    UpdateAgentSecretAttributes,
    UpdateAgentSkillAttributes,
    UpdateAgentSkillRelationships,
    UpdateAgentToolAttributes,
    UpdateCustomerAgentAttributes,
    UpdateCustomerAgentConversationAttributes,
    UpdateCustomerAgentConversationRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_AgentKnowledgeItemFields = Literal[
    "countries",
    "created",
    "error",
    "id",
    "indexed",
    "source",
    "source.answer",
    "source.auto_reindex",
    "source.child_count",
    "source.content",
    "source.exclude_prefixes",
    "source.indexed_child_count",
    "source.pending_child_count",
    "source.question",
    "source.scope",
    "source.source_type",
    "source.title",
    "source.url",
    "status",
    "updated",
]
_AgentSecretFields = Literal["created", "id", "mask", "name", "updated"]
_AgentSkillFields = Literal[
    "countries",
    "created",
    "description",
    "display_name",
    "handoff",
    "id",
    "instructions",
    "name",
    "references",
    "references.tools",
    "source",
    "status",
    "updated",
]
_AgentToolFields = Literal[
    "created",
    "details",
    "details.config_params",
    "details.max_retries",
    "details.protocol",
    "details.request_template",
    "details.timeout_seconds",
    "details.type",
    "details.variables",
    "id",
    "name",
    "public_description",
    "public_name",
    "updated",
]
_CustomerAgentConversationContextFields = Literal["entries", "event_type", "id"]
_CustomerAgentConversationFields = Literal[
    "channel",
    "created",
    "customer",
    "customer.email",
    "customer.first_name",
    "customer.last_name",
    "customer.phone_number",
    "id",
    "mode",
    "status",
    "updated",
]
_CustomerAgentFields = Literal[
    "channels",
    "channels.email",
    "channels.email.blockers",
    "channels.email.enabled",
    "channels.sms",
    "channels.sms.blockers",
    "channels.sms.enabled",
    "channels.web_chat",
    "channels.web_chat.blockers",
    "channels.web_chat.enabled",
    "channels.whatsapp",
    "channels.whatsapp.blockers",
    "channels.whatsapp.enabled",
    "communication_styles",
    "escalation_rules",
    "handoff",
    "handoff.email_address",
    "handoff.fallback_message",
    "handoff.handoff_message",
    "handoff.include_ticket_id",
    "handoff.mechanism",
    "id",
    "name",
    "tone_of_voice",
    "tone_of_voice.custom_instruction",
    "tone_of_voice.preset",
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncCustomerAgent(Generic[_D]):
    """Klaviyo CustomerAgent endpoints (BETA). Accessed as `client.beta.CustomerAgent` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_agent_knowledge_file(
        self,
        *,
        title: Annotated[
            str,
            Field(
                description="Human-readable title for the file-backed knowledge item."
            ),
        ],
        file: Annotated[
            bytes | BinaryIO,
            Field(description="File to upload and index as Agent Knowledge."),
        ],
        parent_id: Annotated[
            str | None,
            Field(
                description="Folder to create the item in. Omit to create it at the top level."
            ),
        ] = None,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentKnowledgeResponseDataWrapper | _D | None:
        """Create Agent Knowledge File.

        Uploads a file (PDF, DOCX, TXT, etc.) and indexes its contents as Agent Knowledge with ``source_type: file``.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/agent-knowledge-files"
        params: dict[str, Any] = {}
        if fields_agent_knowledge_item is not None:
            params["fields[agent-knowledge-item]"] = ",".join(
                str(_x) for _x in fields_agent_knowledge_item
            )
        form_data: dict[str, Any] = {}
        form_files: dict[str, Any] = {}
        form_data["title"] = title
        if isinstance(file, str):
            raise TypeError(
                'file takes bytes or a binary file, not a path: pass open(path, "rb")'
            )
        form_files["file"] = file
        if parent_id is not None:
            form_data["parent_id"] = parent_id
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            data=form_data or None,
            files=form_files or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "AgentKnowledgeResponseDataWrapper | _D | None",
            _to_response(
                AgentKnowledgeResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_agent_knowledge_file,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/agent-knowledge-files",
            summary="Create Agent Knowledge File",
            description="Uploads a file (PDF, DOCX, TXT, etc.) and indexes its contents as Agent Knowledge with ``source_type: file``.\n\nReturns the new Agent Knowledge resource immediately; clients can poll its ``status`` until indexing completes.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_agent_knowledge_item(
        self,
        body: AgentKnowledgeCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateAgentKnowledgeItemAttributes
        | AgentKnowledgeCreateRequestRequest
        | None = None,
        relationships: CreateAgentKnowledgeItemRelationships | None = None,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentKnowledgeResponseDataWrapper | _D | None:
        """Create Agent Knowledge Item.

        Adds an Agent Knowledge item from a text snippet (``source.source_type: snippet``, requires ``title`` and ``content``), a single URL (``source.source_type: webpage``, requires ``url``), a Q&A pair (``source.source_type: qa``, requires ``question`` and ``answer``), or a folder (``source.source_type: folder``, requires ``title``). Set the ``parent`` relationship to create the item inside a folder.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/agent-knowledge-items"
        params: dict[str, Any] = {}
        if fields_agent_knowledge_item is not None:
            params["fields[agent-knowledge-item]"] = ",".join(
                str(_x) for _x in fields_agent_knowledge_item
            )
        payload = _build_body(
            AgentKnowledgeCreateRequestRequestDataWrapper,
            body,
            resource_type="agent-knowledge-item",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"parent": ("parent", "agent-knowledge-item", False)},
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
            "AgentKnowledgeResponseDataWrapper | _D | None",
            _to_response(
                AgentKnowledgeResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_agent_knowledge_item,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/agent-knowledge-items",
            summary="Create Agent Knowledge Item",
            description="Adds an Agent Knowledge item from a text snippet (``source.source_type: snippet``, requires ``title`` and ``content``), a single URL (``source.source_type: webpage``, requires ``url``), a Q&A pair (``source.source_type: qa``, requires ``question`` and ``answer``), or a folder (``source.source_type: folder``, requires ``title``). Set the ``parent`` relationship to create the item inside a folder.\n\nTitles are unique across every knowledge type; a webpage's title is its normalized URL and a Q&A item's title is its question. Returns ``409 Conflict`` if the title is already in use, if an ``entire-site`` webpage overlaps an existing one, or if the company has reached its knowledge item limit. The resource is fetchable immediately; clients can poll its ``status`` until indexing completes. For files, use ``POST /agent-knowledge-files``.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_agent_secret(
        self,
        body: AgentSecretCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateAgentSecretAttributes
        | AgentSecretCreateRequestRequest
        | None = None,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSecretResponseDataWrapper | _D | None:
        """Create Agent Secret.

        Creates a secret for use by one or more Customer Agent tools.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/agent-secrets"
        params: dict[str, Any] = {}
        if fields_agent_secret is not None:
            params["fields[agent-secret]"] = ",".join(
                str(_x) for _x in fields_agent_secret
            )
        payload = _build_body(
            AgentSecretCreateRequestRequestDataWrapper,
            body,
            resource_type="agent-secret",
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
            "AgentSecretResponseDataWrapper | _D | None",
            _to_response(
                AgentSecretResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_agent_secret,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/agent-secrets",
            summary="Create Agent Secret",
            description="Creates a secret for use by one or more Customer Agent tools.\n\nThe provided plaintext ``value`` is encrypted before persistence and is never exposed after creation. Subsequent responses return only the ``mask`` (last 3 characters) and non-sensitive metadata. Secret names are trimmed of leading and trailing whitespace before validation, and both the resulting ``name`` and provided ``value`` must be non-empty. If another secret already exists with the same name for the calling company, the API returns ``409 Conflict``.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_agent_skill(
        self,
        body: AgentSkillCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateAgentSkillAttributes
        | AgentSkillCreateRequestRequest
        | None = None,
        relationships: CreateAgentSkillRelationships | None = None,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSkillResponseDataWrapper | _D | None:
        """Create Agent Skill.

        Adds a skill to Customer Agent.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/agent-skills"
        params: dict[str, Any] = {}
        if fields_agent_skill is not None:
            params["fields[agent-skill]"] = ",".join(
                str(_x) for _x in fields_agent_skill
            )
        payload = _build_body(
            AgentSkillCreateRequestRequestDataWrapper,
            body,
            resource_type="agent-skill",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"agent-tools": ("agent-tools", "agent-tool", True)},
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
            "AgentSkillResponseDataWrapper | _D | None",
            _to_response(
                AgentSkillResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_agent_skill,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/agent-skills",
            summary="Create Agent Skill",
            description="Adds a skill to Customer Agent.\n\nCustomer Agent will invoke this skill when the customer message matches its ``description``. Provide ``display_name``, ``description`` (summary of the skill's capabilities and when it should be used), ``instructions`` (the system prompt the skill uses to handle a turn), optional ``handoff`` (escalation behavior), optional ``references`` for named tools used as ``{{tool ref=<name>}}`` in instructions, optional ``agent-tools`` relationship data, optional ``countries`` to limit the skill to specific countries, and ``status``. Set ``status: draft`` to stage without going live, ``live`` to activate immediately. Customer Agent generates the skill name and returns its ``id`` plus the generated ``name`` attribute.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_agent_tool(
        self,
        body: AgentToolCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateAgentToolAttributes
        | AgentToolCreateRequestRequest
        | None = None,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentToolResponseDataWrapper | _D | None:
        """Create Agent Tool.

        Adds a new external HTTP tool Customer Agent skills can call.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/agent-tools"
        params: dict[str, Any] = {}
        if fields_agent_tool is not None:
            params["fields[agent-tool]"] = ",".join(str(_x) for _x in fields_agent_tool)
        payload = _build_body(
            AgentToolCreateRequestRequestDataWrapper,
            body,
            resource_type="agent-tool",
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
            "AgentToolResponseDataWrapper | _D | None",
            _to_response(
                AgentToolResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/agent-tools",
            summary="Create Agent Tool",
            description="Adds a new external HTTP tool Customer Agent skills can call.\n\nProvide protocol details (method, URL, query parameter, header, and body templates using Jinja-style ``{{variable_name}}`` syntax) and declare the variables those templates reference. The runtime uses ``variables`` to determine which values are supplied at call time. To reference a secret, include a variable with ``source: secret`` and ``value`` set to the ``agent-secret`` id. The tool isn't directly callable until bound to a skill with ``PATCH /agent-skills/{id}``.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_customer_agent(
        self,
        body: CustomerAgentCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateCustomerAgentAttributes
        | CustomerAgentCreateRequestRequest
        | None = None,
        fields_customer_agent: Annotated[
            list[_CustomerAgentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentResponse20260415DataWrapper | _D | None:
        """Create Customer Agent.

        Creates the Customer Agent for the calling company.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agents"
        params: dict[str, Any] = {}
        if fields_customer_agent is not None:
            params["fields[customer-agent]"] = ",".join(
                str(_x) for _x in fields_customer_agent
            )
        payload = _build_body(
            CustomerAgentCreateRequestRequestDataWrapper,
            body,
            resource_type="customer-agent",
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
            "CustomerAgentResponse20260415DataWrapper | _D | None",
            _to_response(
                CustomerAgentResponse20260415DataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_customer_agent,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agents",
            summary="Create Customer Agent",
            description="Creates the Customer Agent for the calling company.\n\nReturns ``201 Created`` when the Customer Agent is created, and ``200 OK`` with the existing Customer Agent when the account already has one. ``storefront_url`` is used only when the agent is first created; if omitted then, the URL of the account's Shopify integration, or else its contact-information URL, is used. Without a usable URL, the agent's knowledge base starts empty.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_customer_agent_conversation(
        self,
        body: ConversationCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateCustomerAgentConversationAttributes
        | ConversationCreateRequestRequest
        | None = None,
        relationships: CreateCustomerAgentConversationRelationships | None = None,
        fields_customer_agent_conversation: Annotated[
            list[_CustomerAgentConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationResponseDataWrapper | _D | None:
        """Create Conversation.

        Create a new Customer Agent conversation with no messages.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agent-conversations"
        params: dict[str, Any] = {}
        if fields_customer_agent_conversation is not None:
            params["fields[customer-agent-conversation]"] = ",".join(
                str(_x) for _x in fields_customer_agent_conversation
            )
        payload = _build_body(
            ConversationCreateRequestRequestDataWrapper,
            body,
            resource_type="customer-agent-conversation",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "profile": ("profile", "profile", False),
                "service-ticket": ("service-ticket", "service-ticket", False),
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
            "ConversationResponseDataWrapper | _D | None",
            _to_response(
                ConversationResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agent-conversations",
            summary="Create Conversation",
            description="Create a new Customer Agent conversation with no messages.\n\nContinue this conversation using ``POST /api/customer-agent-responses`` with the returned conversation attached.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_customer_agent_conversation_context(
        self,
        body: SurveyResponseContextCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateCustomerAgentConversationContextAttributes
        | SurveyResponseContextCreateRequestRequest
        | None = None,
        relationships: CreateCustomerAgentConversationContextRelationships
        | None = None,
        fields_customer_agent_conversation_context: Annotated[
            list[_CustomerAgentConversationContextFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationContextCreateResponseDataWrapper | _D | None:
        """Create Conversation Context.

        Attach background the caller already has to an existing conversation.

        Scopes: `agents:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agent-conversation-contexts"
        params: dict[str, Any] = {}
        if fields_customer_agent_conversation_context is not None:
            params["fields[customer-agent-conversation-context]"] = ",".join(
                str(_x) for _x in fields_customer_agent_conversation_context
            )
        payload = _build_body(
            SurveyResponseContextCreateRequestRequestDataWrapper,
            body,
            resource_type="customer-agent-conversation-context",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "conversation": ("conversation", "customer-agent-conversation", False)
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
            "ConversationContextCreateResponseDataWrapper | _D | None",
            _to_response(
                ConversationContextCreateResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_customer_agent_conversation_context,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agent-conversation-contexts",
            summary="Create Conversation Context",
            description="Attach background the caller already has to an existing conversation.\n\nUnlike `POST /api/customer-agent-responses`, this never runs the agent or produces a reply -- it only records the context. Requires an open `conversation`.",
            scopes=("agents:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_customer_agent_response(
        self,
        body: CustomerAgentResponseCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateCustomerAgentResponseAttributes
        | CustomerAgentResponseCreateRequestRequest
        | None = None,
        relationships: CreateCustomerAgentResponseRelationships | None = None,
        fields_customer_agent_response: Annotated[
            list[Literal["events", "id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentResponseCreateResponseDataWrapper | _D | None:
        """Generate Customer Agent Response.

        Sends one or more messages to Customer Agent and returns every public event it emits in response, including structured data such as orders and products.

        Scopes: `agents:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agent-responses"
        params: dict[str, Any] = {}
        if fields_customer_agent_response is not None:
            params["fields[customer-agent-response]"] = ",".join(
                str(_x) for _x in fields_customer_agent_response
            )
        payload = _build_body(
            CustomerAgentResponseCreateRequestRequestDataWrapper,
            body,
            resource_type="customer-agent-response",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "conversation": ("conversation", "customer-agent-conversation", False)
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
            "CustomerAgentResponseCreateResponseDataWrapper | _D | None",
            _to_response(
                CustomerAgentResponseCreateResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_customer_agent_response,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agent-responses",
            summary="Generate Customer Agent Response",
            description="Sends one or more messages to Customer Agent and returns every public event it emits in response, including structured data such as orders and products.\n\nMultiple messages can be attached, if the user has sent multiple or another agent's response should be included. The response is non-streaming; the entire event list is returned at once.\n\nImages the customer sent can be attached to the final message as `https://` URLs or base64 data URIs for the agent to take into account.\n\nRequires an open `conversation`, created via `POST /api/customer-agent-conversations`. Conversations can only be interacted with that were created via the API. A closed or unknown conversation is also rejected. A hard or silent handoff moves the conversation to `routed-to-team`, after which it no longer accepts responses.",
            scopes=("agents:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_agent_knowledge_item(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Agent Knowledge Item.

        Permanently removes the Agent Knowledge item and its indexed content.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/agent-knowledge-items/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_agent_knowledge_item,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/agent-knowledge-items/{id}",
            summary="Delete Agent Knowledge Item",
            description="Permanently removes the Agent Knowledge item and its indexed content.\n\nThe agent will stop retrieving from it on the next turn. Conversations that previously cited this item remain unchanged.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_agent_secret(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Agent Secret.

        Permanently removes the secret.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/agent-secrets/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_agent_secret,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/agent-secrets/{id}",
            summary="Delete Agent Secret",
            description="Permanently removes the secret.\n\nTools that reference this secret by alias will fail to authenticate on their next call until the alias is rebound to a different secret.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_agent_skill(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Agent Skill.

        Permanently removes the skill from Customer Agent.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/agent-skills/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_agent_skill,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/agent-skills/{id}",
            summary="Delete Agent Skill",
            description="Permanently removes the skill from Customer Agent.\n\nPast conversations routed to this skill are unchanged; future conversations cannot route to it. To disable without deletion, use ``PATCH /agent-skills/{id}`` with ``status: draft``.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_agent_tool(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Agent Tool.

        Deletes the tool.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/agent-tools/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/agent-tools/{id}",
            summary="Delete Agent Tool",
            description="Deletes the tool.\n\nA tool that a live skill uses can't be deleted. Remove it from those skills first.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def get_agent_conversation_context_ids_for_customer_agent_conversation(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationContextCreateResponseIdOnlyDataListWrapper | _D:
        """Get Agent Conversation Context IDs for Customer Agent Conversation.

        List conversation-context resources attached to a conversation, oldest first, one page at a time.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}/relationships/customer-agent-conversation-contexts"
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
            "ConversationContextCreateResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ConversationContextCreateResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_conversation_context_ids_for_customer_agent_conversation(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ConversationContextCreateResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/customer-agent-conversations/{id}/relationships/customer-agent-conversation-contexts`, calling `get_agent_conversation_context_ids_for_customer_agent_conversation`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_conversation_context_ids_for_customer_agent_conversation(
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

    async def iter_agent_conversation_context_ids_for_customer_agent_conversation_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ConversationContextCreateResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/customer-agent-conversations/{id}/relationships/customer-agent-conversation-contexts`, across pages: the
        items of each page `iter_agent_conversation_context_ids_for_customer_agent_conversation` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_conversation_context_ids_for_customer_agent_conversation`).
        """
        async for (
            page
        ) in self.iter_agent_conversation_context_ids_for_customer_agent_conversation(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_conversation_context_ids_for_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}/relationships/customer-agent-conversation-contexts",
            summary="Get Agent Conversation Context IDs for Customer Agent Conversation",
            description="List conversation-context resources attached to a conversation, oldest first, one page at a time.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_customer_agent_conversation_relationships_agent_conversation_contexts = (
        _deprecated_alias(
            "get_customer_agent_conversation_relationships_agent_conversation_contexts",
            "get_agent_conversation_context_ids_for_customer_agent_conversation",
        )
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_conversation_contexts_for_customer_agent_conversation(
        self,
        id: str,
        *,
        fields_customer_agent_conversation_context: Annotated[
            list[_CustomerAgentConversationContextFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationContextCreateResponseDataListWrapper | _D:
        """Get Agent Conversation Contexts for Customer Agent Conversation.

        List conversation-context resources attached to a conversation, oldest first, one page at a time.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}/customer-agent-conversation-contexts"
        params: dict[str, Any] = {}
        if fields_customer_agent_conversation_context is not None:
            params["fields[customer-agent-conversation-context]"] = ",".join(
                str(_x) for _x in fields_customer_agent_conversation_context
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
            "ConversationContextCreateResponseDataListWrapper | _D",
            _to_response(
                ConversationContextCreateResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_conversation_contexts_for_customer_agent_conversation(
        self,
        id: str,
        *,
        fields_customer_agent_conversation_context: Annotated[
            list[_CustomerAgentConversationContextFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ConversationContextCreateResponseDataListWrapper | _D]:
        """Iterate every page of `/api/customer-agent-conversations/{id}/customer-agent-conversation-contexts`, calling `get_agent_conversation_contexts_for_customer_agent_conversation`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_conversation_contexts_for_customer_agent_conversation(
                id=id,
                fields_customer_agent_conversation_context=fields_customer_agent_conversation_context,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_agent_conversation_contexts_for_customer_agent_conversation_items(
        self,
        id: str,
        *,
        fields_customer_agent_conversation_context: Annotated[
            list[_CustomerAgentConversationContextFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ConversationContextCreateResponseData | _D]:
        """Iterate every resource of `/api/customer-agent-conversations/{id}/customer-agent-conversation-contexts`, across pages: the
        items of each page `iter_agent_conversation_contexts_for_customer_agent_conversation` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_conversation_contexts_for_customer_agent_conversation`).
        """
        async for (
            page
        ) in self.iter_agent_conversation_contexts_for_customer_agent_conversation(
            id=id,
            fields_customer_agent_conversation_context=fields_customer_agent_conversation_context,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_conversation_contexts_for_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}/customer-agent-conversation-contexts",
            summary="Get Agent Conversation Contexts for Customer Agent Conversation",
            description="List conversation-context resources attached to a conversation, oldest first, one page at a time.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_customer_agent_conversation_agent_conversation_contexts = _deprecated_alias(
        "get_customer_agent_conversation_agent_conversation_contexts",
        "get_agent_conversation_contexts_for_customer_agent_conversation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_knowledge_item(
        self,
        id: str,
        *,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentKnowledgeResponseDataWrapper | _D:
        """Get Agent Knowledge Item.

        Returns one Agent Knowledge resource by id.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-knowledge-items/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_knowledge_item is not None:
            params["fields[agent-knowledge-item]"] = ",".join(
                str(_x) for _x in fields_agent_knowledge_item
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "AgentKnowledgeResponseDataWrapper | _D",
            _to_response(
                AgentKnowledgeResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_agent_knowledge_item,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-knowledge-items/{id}",
            summary="Get Agent Knowledge Item",
            description="Returns one Agent Knowledge resource by id.\n\nResources are fetchable immediately after creation, including while pending, indexing, failed, or rejected.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_agent_message_ids_for_customer_agent_conversation(
        self,
        id: str,
        *,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> MessageResponseIdOnlyDataListWrapper | _D:
        """Get Agent Message IDs for Customer Agent Conversation.

        List message linkage or full message resources for a conversation.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}/relationships/customer-agent-messages"
        params: dict[str, Any] = {}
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
            "MessageResponseIdOnlyDataListWrapper | _D",
            _to_response(
                MessageResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_message_ids_for_customer_agent_conversation(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/customer-agent-conversations/{id}/relationships/customer-agent-messages`, calling `get_agent_message_ids_for_customer_agent_conversation`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_message_ids_for_customer_agent_conversation(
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

    async def iter_agent_message_ids_for_customer_agent_conversation_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/customer-agent-conversations/{id}/relationships/customer-agent-messages`, across pages: the
        items of each page `iter_agent_message_ids_for_customer_agent_conversation` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_message_ids_for_customer_agent_conversation`).
        """
        async for page in self.iter_agent_message_ids_for_customer_agent_conversation(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_message_ids_for_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}/relationships/customer-agent-messages",
            summary="Get Agent Message IDs for Customer Agent Conversation",
            description="List message linkage or full message resources for a conversation.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_customer_agent_conversation_relationships_agent_messages = _deprecated_alias(
        "get_customer_agent_conversation_relationships_agent_messages",
        "get_agent_message_ids_for_customer_agent_conversation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_messages_for_customer_agent_conversation(
        self,
        id: str,
        *,
        fields_customer_agent_message: Annotated[
            list[Literal["content", "created", "id", "images", "role", "updated"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> MessageResponseDataListWrapper | _D:
        """Get Agent Messages for Customer Agent Conversation.

        List message linkage or full message resources for a conversation.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}/customer-agent-messages"
        params: dict[str, Any] = {}
        if fields_customer_agent_message is not None:
            params["fields[customer-agent-message]"] = ",".join(
                str(_x) for _x in fields_customer_agent_message
            )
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
            "MessageResponseDataListWrapper | _D",
            _to_response(
                MessageResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_messages_for_customer_agent_conversation(
        self,
        id: str,
        *,
        fields_customer_agent_message: Annotated[
            list[Literal["content", "created", "id", "images", "role", "updated"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseDataListWrapper | _D]:
        """Iterate every page of `/api/customer-agent-conversations/{id}/customer-agent-messages`, calling `get_agent_messages_for_customer_agent_conversation`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_messages_for_customer_agent_conversation(
                id=id,
                fields_customer_agent_message=fields_customer_agent_message,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_agent_messages_for_customer_agent_conversation_items(
        self,
        id: str,
        *,
        fields_customer_agent_message: Annotated[
            list[Literal["content", "created", "id", "images", "role", "updated"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MessageResponseData | _D]:
        """Iterate every resource of `/api/customer-agent-conversations/{id}/customer-agent-messages`, across pages: the
        items of each page `iter_agent_messages_for_customer_agent_conversation` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_messages_for_customer_agent_conversation`).
        """
        async for page in self.iter_agent_messages_for_customer_agent_conversation(
            id=id,
            fields_customer_agent_message=fields_customer_agent_message,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_messages_for_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}/customer-agent-messages",
            summary="Get Agent Messages for Customer Agent Conversation",
            description="List message linkage or full message resources for a conversation.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_customer_agent_conversation_agent_messages = _deprecated_alias(
        "get_customer_agent_conversation_agent_messages",
        "get_agent_messages_for_customer_agent_conversation",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_secret(
        self,
        id: str,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSecretResponseDataWrapper | _D:
        """Get Agent Secret.

        Returns metadata for one secret: name, mask, and timestamps.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-secrets/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_secret is not None:
            params["fields[agent-secret]"] = ",".join(
                str(_x) for _x in fields_agent_secret
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "AgentSecretResponseDataWrapper | _D",
            _to_response(
                AgentSecretResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_agent_secret,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-secrets/{id}",
            summary="Get Agent Secret",
            description="Returns metadata for one secret: name, mask, and timestamps.\n\nThe plaintext value is never returned.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_secrets(
        self,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSecretResponseDataListWrapper | _D:
        """Get Agent Secrets.

        Lists the secrets configured for the calling company, one page at a time.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/agent-secrets"
        params: dict[str, Any] = {}
        if fields_agent_secret is not None:
            params["fields[agent-secret]"] = ",".join(
                str(_x) for _x in fields_agent_secret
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
            "AgentSecretResponseDataListWrapper | _D",
            _to_response(
                AgentSecretResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_secrets(
        self,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSecretResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-secrets`, calling `get_agent_secrets`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_secrets(
                fields_agent_secret=fields_agent_secret,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_agent_secrets_items(
        self,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSecretResponseData | _D]:
        """Iterate every resource of `/api/agent-secrets`, across pages: the
        items of each page `iter_agent_secrets` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_secrets`).
        """
        async for page in self.iter_agent_secrets(
            fields_agent_secret=fields_agent_secret,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_secrets,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-secrets",
            summary="Get Agent Secrets",
            description="Lists the secrets configured for the calling company, one page at a time.\n\nReturns secret metadata (name, mask, timestamps) and never the plaintext value, which cannot be read back after creation. Follow ``links.next`` to fetch the next page. Results are sorted by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_skill(
        self,
        id: str,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSkillResponseDataWrapper | _D:
        """Get Agent Skill.

        Returns full detail for a single skill: ``name``, ``display_name``, ``description``, ``instructions``, bound ``agent-tools`` relationship data, ``status``, ``handoff``, and ``countries``.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-skills/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_skill is not None:
            params["fields[agent-skill]"] = ",".join(
                str(_x) for _x in fields_agent_skill
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "AgentSkillResponseDataWrapper | _D",
            _to_response(
                AgentSkillResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_agent_skill,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-skills/{id}",
            summary="Get Agent Skill",
            description="Returns full detail for a single skill: ``name``, ``display_name``, ``description``, ``instructions``, bound ``agent-tools`` relationship data, ``status``, ``handoff``, and ``countries``.\n\nTo list all skills, use ``GET /agent-skills``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_skills(
        self,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSkillResponseDataListWrapper | _D:
        """Get Agent Skills.

        Returns the skills configured for the calling company's Customer Agent, one page at a time.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/agent-skills"
        params: dict[str, Any] = {}
        if fields_agent_skill is not None:
            params["fields[agent-skill]"] = ",".join(
                str(_x) for _x in fields_agent_skill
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
            "AgentSkillResponseDataListWrapper | _D",
            _to_response(
                AgentSkillResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_skills(
        self,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSkillResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-skills`, calling `get_agent_skills`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_skills(
                fields_agent_skill=fields_agent_skill,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_agent_skills_items(
        self,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSkillResponseData | _D]:
        """Iterate every resource of `/api/agent-skills`, across pages: the
        items of each page `iter_agent_skills` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_skills`).
        """
        async for page in self.iter_agent_skills(
            fields_agent_skill=fields_agent_skill,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_skills,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-skills",
            summary="Get Agent Skills",
            description="Returns the skills configured for the calling company's Customer Agent, one page at a time.\n\nUse this to inspect Customer Agent's current skills before adding or modifying a custom skill. Each item carries an ``id``, ``source``, ``name``, ``display_name``, ``description``, ``instructions``, bound ``agent-tools`` relationship data, ``status``, ``handoff``, and ``countries``. Use retrieve to inspect any one skill in detail. Follow ``links.next`` to fetch the next page. Results are sorted by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_tool(
        self,
        id: str,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentToolResponseDataWrapper | _D:
        """Get Agent Tool.

        Returns full configuration for a single tool: protocol, templated request configuration, variables, and referenced secrets.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-tools/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_tool is not None:
            params["fields[agent-tool]"] = ",".join(str(_x) for _x in fields_agent_tool)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "AgentToolResponseDataWrapper | _D",
            _to_response(
                AgentToolResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-tools/{id}",
            summary="Get Agent Tool",
            description="Returns full configuration for a single tool: protocol, templated request configuration, variables, and referenced secrets.\n\nUse to inspect a tool's setup before referencing it from a skill or modifying its config.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_agent_tools(
        self,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `details.type`: `equals` (allowed values: `'internal'`, `'custom'`) `created`: `equals`, `greater-or-equal`, `less-or-equal` (date-time) `updated`: `equals`, `greater-or-equal`, `less-or-equal` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentToolResponseDataListWrapper | _D:
        """Get Agent Tools.

        Returns every external tool (HTTP API endpoint) Customer Agent skills can call.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/agent-tools"
        params: dict[str, Any] = {}
        if fields_agent_tool is not None:
            params["fields[agent-tool]"] = ",".join(str(_x) for _x in fields_agent_tool)
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "AgentToolResponseDataListWrapper | _D",
            _to_response(
                AgentToolResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_agent_tools(
        self,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `details.type`: `equals` (allowed values: `'internal'`, `'custom'`) `created`: `equals`, `greater-or-equal`, `less-or-equal` (date-time) `updated`: `equals`, `greater-or-equal`, `less-or-equal` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentToolResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-tools`, calling `get_agent_tools`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_agent_tools(
                fields_agent_tool=fields_agent_tool,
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

    async def iter_agent_tools_items(
        self,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `details.type`: `equals` (allowed values: `'internal'`, `'custom'`) `created`: `equals`, `greater-or-equal`, `less-or-equal` (date-time) `updated`: `equals`, `greater-or-equal`, `less-or-equal` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentToolResponseData | _D]:
        """Iterate every resource of `/api/agent-tools`, across pages: the
        items of each page `iter_agent_tools` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_agent_tools`).
        """
        async for page in self.iter_agent_tools(
            fields_agent_tool=fields_agent_tool,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_agent_tools,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-tools",
            summary="Get Agent Tools",
            description="Returns every external tool (HTTP API endpoint) Customer Agent skills can call.\n\nEach tool has an id, display name, protocol details (method, URL template), authentication setup, and any referenced secrets. Use this before creating a new tool to avoid duplicates, or before binding a tool to a skill to confirm the tool exists. Results are sorted by ``id``.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "name": {"operators": ["contains"]},
                "details.type": {
                    "operators": ["equals"],
                    "enum": ["internal", "custom"],
                },
                "created": {
                    "operators": ["equals", "greater-or-equal", "less-or-equal"],
                    "type": "datetime",
                },
                "updated": {
                    "operators": ["equals", "greater-or-equal", "less-or-equal"],
                    "type": "datetime",
                },
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_customer_agent(
        self,
        id: str,
        *,
        fields_customer_agent: Annotated[
            list[_CustomerAgentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentResponse20260415DataWrapper | _D:
        """Get Customer Agent.

        Returns the Customer Agent resource for the calling company.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/customer-agents/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_customer_agent is not None:
            params["fields[customer-agent]"] = ",".join(
                str(_x) for _x in fields_customer_agent
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "CustomerAgentResponse20260415DataWrapper | _D",
            _to_response(
                CustomerAgentResponse20260415DataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_customer_agent,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agents/{id}",
            summary="Get Customer Agent",
            description="Returns the Customer Agent resource for the calling company.\n\nIncludes ``name``, ``tone_of_voice`` with preset and optional custom instruction, ``escalation_rules``, ``communication_styles``, the account-wide default ``handoff`` configuration, and ``channels``. Each channel reports whether it is ``enabled`` and the ``blockers`` that stop it from being enabled. There is one Customer Agent per company; its ``id`` is the account's ID, which Get Customer Agents returns.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_customer_agents(
        self,
        *,
        fields_customer_agent: Annotated[
            list[_CustomerAgentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentResponse20260415DataListWrapper | _D:
        """Get Customer Agents.

        Returns the Customer Agent for the calling company.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/customer-agents"
        params: dict[str, Any] = {}
        if fields_customer_agent is not None:
            params["fields[customer-agent]"] = ",".join(
                str(_x) for _x in fields_customer_agent
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "CustomerAgentResponse20260415DataListWrapper | _D",
            _to_response(
                CustomerAgentResponse20260415DataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_customer_agents,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agents",
            summary="Get Customer Agents",
            description="Returns the Customer Agent for the calling company.\n\nThere is at most one Customer Agent per company, so the array holds one Customer Agent, or is empty if Customer Agent isn't set up for the account. Use this to look up the Customer Agent's ``id`` before calling Get or Update Customer Agent.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def get_secret_ids_for_agent_tool(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSecretResponseIdOnlyDataListWrapper | _D:
        """Get Secret IDs for Agent Tool.

        List Agent Secrets referenced by an Agent Tool.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-tools/{_path_segment(id)}/relationships/agent-secrets"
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
            "AgentSecretResponseIdOnlyDataListWrapper | _D",
            _to_response(
                AgentSecretResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_secret_ids_for_agent_tool(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSecretResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/agent-tools/{id}/relationships/agent-secrets`, calling `get_secret_ids_for_agent_tool`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_secret_ids_for_agent_tool(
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

    async def iter_secret_ids_for_agent_tool_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSecretResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/agent-tools/{id}/relationships/agent-secrets`, across pages: the
        items of each page `iter_secret_ids_for_agent_tool` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_secret_ids_for_agent_tool`).
        """
        async for page in self.iter_secret_ids_for_agent_tool(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_secret_ids_for_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-tools/{id}/relationships/agent-secrets",
            summary="Get Secret IDs for Agent Tool",
            description="List Agent Secrets referenced by an Agent Tool.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_agent_tool_relationships_secrets = _deprecated_alias(
        "get_agent_tool_relationships_secrets", "get_secret_ids_for_agent_tool"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_secrets_for_agent_tool(
        self,
        id: str,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSecretResponseDataListWrapper | _D:
        """Get Secrets for Agent Tool.

        List Agent Secrets referenced by an Agent Tool.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-tools/{_path_segment(id)}/agent-secrets"
        params: dict[str, Any] = {}
        if fields_agent_secret is not None:
            params["fields[agent-secret]"] = ",".join(
                str(_x) for _x in fields_agent_secret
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
            "AgentSecretResponseDataListWrapper | _D",
            _to_response(
                AgentSecretResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_secrets_for_agent_tool(
        self,
        id: str,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSecretResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-tools/{id}/agent-secrets`, calling `get_secrets_for_agent_tool`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_secrets_for_agent_tool(
                id=id,
                fields_agent_secret=fields_agent_secret,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_secrets_for_agent_tool_items(
        self,
        id: str,
        *,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSecretResponseData | _D]:
        """Iterate every resource of `/api/agent-tools/{id}/agent-secrets`, across pages: the
        items of each page `iter_secrets_for_agent_tool` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_secrets_for_agent_tool`).
        """
        async for page in self.iter_secrets_for_agent_tool(
            id=id,
            fields_agent_secret=fields_agent_secret,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_secrets_for_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-tools/{id}/agent-secrets",
            summary="Get Secrets for Agent Tool",
            description="List Agent Secrets referenced by an Agent Tool.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_agent_tool_secrets = _deprecated_alias(
        "get_agent_tool_secrets", "get_secrets_for_agent_tool"
    )

    async def get_skill_ids_for_agent_tool(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSkillResponseIdOnlyDataListWrapper | _D:
        """Get Skill IDs for Agent Tool.

        List Agent Skill resources that can call this Agent Tool.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-tools/{_path_segment(id)}/relationships/agent-skills"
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
            "AgentSkillResponseIdOnlyDataListWrapper | _D",
            _to_response(
                AgentSkillResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_skill_ids_for_agent_tool(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSkillResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/agent-tools/{id}/relationships/agent-skills`, calling `get_skill_ids_for_agent_tool`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_skill_ids_for_agent_tool(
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

    async def iter_skill_ids_for_agent_tool_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSkillResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/agent-tools/{id}/relationships/agent-skills`, across pages: the
        items of each page `iter_skill_ids_for_agent_tool` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_skill_ids_for_agent_tool`).
        """
        async for page in self.iter_skill_ids_for_agent_tool(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_skill_ids_for_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-tools/{id}/relationships/agent-skills",
            summary="Get Skill IDs for Agent Tool",
            description="List Agent Skill resources that can call this Agent Tool.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_agent_tool_relationships_skills = _deprecated_alias(
        "get_agent_tool_relationships_skills", "get_skill_ids_for_agent_tool"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_skills_for_agent_tool(
        self,
        id: str,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSkillResponseDataListWrapper | _D:
        """Get Skills for Agent Tool.

        List Agent Skill resources that can call this Agent Tool.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-tools/{_path_segment(id)}/agent-skills"
        params: dict[str, Any] = {}
        if fields_agent_skill is not None:
            params["fields[agent-skill]"] = ",".join(
                str(_x) for _x in fields_agent_skill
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
            "AgentSkillResponseDataListWrapper | _D",
            _to_response(
                AgentSkillResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_skills_for_agent_tool(
        self,
        id: str,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSkillResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-tools/{id}/agent-skills`, calling `get_skills_for_agent_tool`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_skills_for_agent_tool(
                id=id,
                fields_agent_skill=fields_agent_skill,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_skills_for_agent_tool_items(
        self,
        id: str,
        *,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentSkillResponseData | _D]:
        """Iterate every resource of `/api/agent-tools/{id}/agent-skills`, across pages: the
        items of each page `iter_skills_for_agent_tool` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_skills_for_agent_tool`).
        """
        async for page in self.iter_skills_for_agent_tool(
            id=id,
            fields_agent_skill=fields_agent_skill,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_skills_for_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-tools/{id}/agent-skills",
            summary="Get Skills for Agent Tool",
            description="List Agent Skill resources that can call this Agent Tool.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_agent_tool_skills = _deprecated_alias(
        "get_agent_tool_skills", "get_skills_for_agent_tool"
    )

    async def get_tool_ids_for_agent_secret(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentToolResponseIdOnlyDataListWrapper | _D:
        """Get Tool IDs for Agent Secret.

        List agent tool resource identifiers or full resources for a secret.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-secrets/{_path_segment(id)}/relationships/agent-tools"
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
            "AgentToolResponseIdOnlyDataListWrapper | _D",
            _to_response(
                AgentToolResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_tool_ids_for_agent_secret(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentToolResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/agent-secrets/{id}/relationships/agent-tools`, calling `get_tool_ids_for_agent_secret`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_tool_ids_for_agent_secret(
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

    async def iter_tool_ids_for_agent_secret_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentToolResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/agent-secrets/{id}/relationships/agent-tools`, across pages: the
        items of each page `iter_tool_ids_for_agent_secret` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_tool_ids_for_agent_secret`).
        """
        async for page in self.iter_tool_ids_for_agent_secret(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_tool_ids_for_agent_secret,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-secrets/{id}/relationships/agent-tools",
            summary="Get Tool IDs for Agent Secret",
            description="List agent tool resource identifiers or full resources for a secret.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_agent_secret_relationships_tools = _deprecated_alias(
        "get_agent_secret_relationships_tools", "get_tool_ids_for_agent_secret"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tools_for_agent_secret(
        self,
        id: str,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentToolResponseDataListWrapper | _D:
        """Get Tools for Agent Secret.

        List agent tool resource identifiers or full resources for a secret.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/agent-secrets/{_path_segment(id)}/agent-tools"
        params: dict[str, Any] = {}
        if fields_agent_tool is not None:
            params["fields[agent-tool]"] = ",".join(str(_x) for _x in fields_agent_tool)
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
            "AgentToolResponseDataListWrapper | _D",
            _to_response(
                AgentToolResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_tools_for_agent_secret(
        self,
        id: str,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentToolResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-secrets/{id}/agent-tools`, calling `get_tools_for_agent_secret`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_tools_for_agent_secret(
                id=id,
                fields_agent_tool=fields_agent_tool,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_tools_for_agent_secret_items(
        self,
        id: str,
        *,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentToolResponseData | _D]:
        """Iterate every resource of `/api/agent-secrets/{id}/agent-tools`, across pages: the
        items of each page `iter_tools_for_agent_secret` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_tools_for_agent_secret`).
        """
        async for page in self.iter_tools_for_agent_secret(
            id=id,
            fields_agent_tool=fields_agent_tool,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_tools_for_agent_secret,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-secrets/{id}/agent-tools",
            summary="Get Tools for Agent Secret",
            description="List agent tool resource identifiers or full resources for a secret.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_agent_secret_tools = _deprecated_alias(
        "get_agent_secret_tools", "get_tools_for_agent_secret"
    )

    @requires_dict_responses_for_sparse_fields
    async def list_agent_knowledge(
        self,
        *,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `parent.id`: `equals` (string) `source.source_type`: `any`, `equals` (allowed values: `'snippet'`, `'file'`, `'webpage'`, `'folder'`, `'qa'`) `created`: `greater-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        sort: Literal["-created", "-id"] | None = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentKnowledgeResponseDataListWrapper | _D:
        """List Agent Knowledge.

        Returns every Agent Knowledge item for the calling company, including items that are pending, indexing, indexed, failed, or rejected.

        Scopes: `agents:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/agent-knowledge-items"
        params: dict[str, Any] = {}
        if fields_agent_knowledge_item is not None:
            params["fields[agent-knowledge-item]"] = ",".join(
                str(_x) for _x in fields_agent_knowledge_item
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if sort is not None:
            params["sort"] = sort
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
            "AgentKnowledgeResponseDataListWrapper | _D",
            _to_response(
                AgentKnowledgeResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_list_agent_knowledge(
        self,
        *,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `parent.id`: `equals` (string) `source.source_type`: `any`, `equals` (allowed values: `'snippet'`, `'file'`, `'webpage'`, `'folder'`, `'qa'`) `created`: `greater-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        sort: Literal["-created", "-id"] | None = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentKnowledgeResponseDataListWrapper | _D]:
        """Iterate every page of `/api/agent-knowledge-items`, calling `list_agent_knowledge`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.list_agent_knowledge(
                fields_agent_knowledge_item=fields_agent_knowledge_item,
                filter=filter,
                sort=sort,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_list_agent_knowledge_items(
        self,
        *,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `parent.id`: `equals` (string) `source.source_type`: `any`, `equals` (allowed values: `'snippet'`, `'file'`, `'webpage'`, `'folder'`, `'qa'`) `created`: `greater-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        sort: Literal["-created", "-id"] | None = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AgentKnowledgeResponseData | _D]:
        """Iterate every resource of `/api/agent-knowledge-items`, across pages: the
        items of each page `iter_list_agent_knowledge` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_list_agent_knowledge`).
        """
        async for page in self.iter_list_agent_knowledge(
            fields_agent_knowledge_item=fields_agent_knowledge_item,
            filter=filter,
            sort=sort,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        list_agent_knowledge,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/agent-knowledge-items",
            summary="List Agent Knowledge",
            description="Returns every Agent Knowledge item for the calling company, including items that are pending, indexing, indexed, failed, or rejected.\n\nReturns only top-level items by default. Filter by ``parent.id`` to instead list one folder's immediate contents (one level deep, not recursive). Also filters by ``source.source_type`` and by ``created`` and ``updated`` time windows.\n\nTo add a snippet, webpage, or Q&A pair, POST to this endpoint with the appropriate nested ``source.source_type``; upload files with the file upload endpoint.",
            scopes=("agents:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "parent.id": {"operators": ["equals"]},
                "source.source_type": {
                    "operators": ["equals"],
                    "enum": ["snippet", "file", "webpage", "folder", "qa"],
                },
                "created": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
                "updated": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
            },
        ),
    )

    get_agent_knowledge_items = _deprecated_alias(
        "get_agent_knowledge_items", "list_agent_knowledge"
    )

    @requires_dict_responses_for_sparse_fields
    async def list_customer_agent_conversations(
        self,
        *,
        fields_customer_agent_conversation: Annotated[
            list[_CustomerAgentConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `less-than` (date-time) `channel`: `any`, `equals` (allowed values: `'web-chat'`, `'sms'`, `'email'`, `'whatsapp'`, `'instagram'`, `'voice'`, `'personal-agent'`) `profile.id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'open'`, `'routed-to-team'`, `'resolved-by-ai'`, `'closed'`) `mode`: `any`, `equals` (allowed values: `'preview'`, `'live'`)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationResponseDataListWrapper | _D:
        """List Conversations.

        Returns all Customer Agent conversations.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/customer-agent-conversations"
        params: dict[str, Any] = {}
        if fields_customer_agent_conversation is not None:
            params["fields[customer-agent-conversation]"] = ",".join(
                str(_x) for _x in fields_customer_agent_conversation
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
            "ConversationResponseDataListWrapper | _D",
            _to_response(
                ConversationResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_list_customer_agent_conversations(
        self,
        *,
        fields_customer_agent_conversation: Annotated[
            list[_CustomerAgentConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `less-than` (date-time) `channel`: `any`, `equals` (allowed values: `'web-chat'`, `'sms'`, `'email'`, `'whatsapp'`, `'instagram'`, `'voice'`, `'personal-agent'`) `profile.id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'open'`, `'routed-to-team'`, `'resolved-by-ai'`, `'closed'`) `mode`: `any`, `equals` (allowed values: `'preview'`, `'live'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ConversationResponseDataListWrapper | _D]:
        """Iterate every page of `/api/customer-agent-conversations`, calling `list_customer_agent_conversations`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.list_customer_agent_conversations(
                fields_customer_agent_conversation=fields_customer_agent_conversation,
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

    async def iter_list_customer_agent_conversations_items(
        self,
        *,
        fields_customer_agent_conversation: Annotated[
            list[_CustomerAgentConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `less-than` (date-time) `channel`: `any`, `equals` (allowed values: `'web-chat'`, `'sms'`, `'email'`, `'whatsapp'`, `'instagram'`, `'voice'`, `'personal-agent'`) `profile.id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'open'`, `'routed-to-team'`, `'resolved-by-ai'`, `'closed'`) `mode`: `any`, `equals` (allowed values: `'preview'`, `'live'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ConversationResponseData | _D]:
        """Iterate every resource of `/api/customer-agent-conversations`, across pages: the
        items of each page `iter_list_customer_agent_conversations` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_list_customer_agent_conversations`).
        """
        async for page in self.iter_list_customer_agent_conversations(
            fields_customer_agent_conversation=fields_customer_agent_conversation,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        list_customer_agent_conversations,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations",
            summary="List Conversations",
            description="Returns all Customer Agent conversations.\n\nResults are ordered by newest conversations first. Supports filters by ``status``, ``mode``, ``channel``, ``profile.id``, and ``created`` and ``updated`` time windows, plus cursor pagination for large conversations. ``updated`` changes when the conversation's own fields change, such as its status.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "created": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
                "updated": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
                "channel": {
                    "operators": ["equals"],
                    "enum": [
                        "web-chat",
                        "sms",
                        "email",
                        "whatsapp",
                        "instagram",
                        "voice",
                        "personal-agent",
                    ],
                },
                "profile.id": {"operators": ["equals"]},
                "status": {
                    "operators": ["equals"],
                    "enum": ["open", "routed-to-team", "resolved-by-ai", "closed"],
                },
                "mode": {"operators": ["equals"], "enum": ["preview", "live"]},
            },
        ),
    )

    get_customer_agent_conversations = _deprecated_alias(
        "get_customer_agent_conversations", "list_customer_agent_conversations"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_customer_agent_skill_values(
        self,
        body: CustomerAgentSkillValuesReportQueryRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: QueryCustomerAgentSkillValuesAttributes
        | CustomerAgentSkillValuesReportQueryRequest
        | None = None,
        fields_customer_agent_skill_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentSkillValuesReportResponseDataWrapper | _D | None:
        """Query Customer Agent Skill Values.

        Returns per-skill aggregates across the requested timeframe.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agent-skill-values-reports"
        params: dict[str, Any] = {}
        if fields_customer_agent_skill_values_report is not None:
            params["fields[customer-agent-skill-values-report]"] = ",".join(
                str(_x) for _x in fields_customer_agent_skill_values_report
            )
        payload = _build_body(
            CustomerAgentSkillValuesReportQueryRequestDataWrapper,
            body,
            resource_type="customer-agent-skill-values-report",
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
            "CustomerAgentSkillValuesReportResponseDataWrapper | _D | None",
            _to_response(
                CustomerAgentSkillValuesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_customer_agent_skill_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agent-skill-values-reports",
            summary="Query Customer Agent Skill Values",
            description="Returns per-skill aggregates across the requested timeframe.\n\nEach row of ``results`` is one skill bucket with a computed ``volume`` statistic. Counts are at the invocation level: one conversation that runs multiple skills contributes to multiple buckets.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_customer_agent_skill_values_report = _deprecated_alias(
        "create_customer_agent_skill_values_report", "query_customer_agent_skill_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_customer_agent_tool_values(
        self,
        body: CustomerAgentToolValuesReportQueryRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: QueryCustomerAgentToolValuesAttributes
        | CustomerAgentToolValuesReportQueryRequest
        | None = None,
        fields_customer_agent_tool_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentToolValuesReportResponseDataWrapper | _D | None:
        """Query Customer Agent Tool Values.

        Returns per-tool aggregates across the requested timeframe.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agent-tool-values-reports"
        params: dict[str, Any] = {}
        if fields_customer_agent_tool_values_report is not None:
            params["fields[customer-agent-tool-values-report]"] = ",".join(
                str(_x) for _x in fields_customer_agent_tool_values_report
            )
        payload = _build_body(
            CustomerAgentToolValuesReportQueryRequestDataWrapper,
            body,
            resource_type="customer-agent-tool-values-report",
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
            "CustomerAgentToolValuesReportResponseDataWrapper | _D | None",
            _to_response(
                CustomerAgentToolValuesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_customer_agent_tool_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agent-tool-values-reports",
            summary="Query Customer Agent Tool Values",
            description="Returns per-tool aggregates across the requested timeframe.\n\nEach row of ``results`` is one tool bucket with the requested statistics. Counts are at the invocation level: one conversation that calls a tool multiple times contributes multiple invocations to that tool's bucket.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_customer_agent_tool_values_report = _deprecated_alias(
        "create_customer_agent_tool_values_report", "query_customer_agent_tool_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_customer_agent_values(
        self,
        body: CustomerAgentValuesReportQueryRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: QueryCustomerAgentValuesAttributes
        | CustomerAgentValuesReportQueryRequest
        | None = None,
        fields_customer_agent_values_report: Annotated[
            list[Literal["id", "results"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentValuesReportResponseDataWrapper | _D | None:
        """Query Customer Agent Conversation Metrics.

        Returns conversation-level aggregates across the requested timeframe.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/customer-agent-values-reports"
        params: dict[str, Any] = {}
        if fields_customer_agent_values_report is not None:
            params["fields[customer-agent-values-report]"] = ",".join(
                str(_x) for _x in fields_customer_agent_values_report
            )
        payload = _build_body(
            CustomerAgentValuesReportQueryRequestDataWrapper,
            body,
            resource_type="customer-agent-values-report",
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
            "CustomerAgentValuesReportResponseDataWrapper | _D | None",
            _to_response(
                CustomerAgentValuesReportResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_customer_agent_values,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/customer-agent-values-reports",
            summary="Query Customer Agent Conversation Metrics",
            description="Returns conversation-level aggregates across the requested timeframe.\n\nA single call may request multiple ``statistics`` (``volume`` and/or ``resolution_rate``); each row of ``results`` carries the bucket-identifying ``groupings`` values and computed ``statistics`` for that bucket. Optionally group by ``channel`` or ``status``, or omit ``groupings`` for a single overall row.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_customer_agent_values_report = _deprecated_alias(
        "create_customer_agent_values_report", "query_customer_agent_values"
    )

    @requires_dict_responses_for_sparse_fields
    async def retrieve_customer_agent_conversation(
        self,
        id: str,
        *,
        fields_customer_agent_conversation: Annotated[
            list[_CustomerAgentConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationResponseDataWrapper | _D:
        """Retrieve Conversation.

        Returns one Customer Agent conversation with its status and message turns.

        Scopes: `agents:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_customer_agent_conversation is not None:
            params["fields[customer-agent-conversation]"] = ",".join(
                str(_x) for _x in fields_customer_agent_conversation
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ConversationResponseDataWrapper | _D",
            _to_response(
                ConversationResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        retrieve_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/customer-agent-conversations/{id}",
            summary="Retrieve Conversation",
            description="Returns one Customer Agent conversation with its status and message turns.",
            scopes=("agents:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_customer_agent_conversation = _deprecated_alias(
        "get_customer_agent_conversation", "retrieve_customer_agent_conversation"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_agent_knowledge_item(
        self,
        id: str,
        body: AgentKnowledgeUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateAgentKnowledgeItemAttributes
        | AgentKnowledgeUpdateRequestRequest
        | None = None,
        fields_agent_knowledge_item: Annotated[
            list[_AgentKnowledgeItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentKnowledgeResponseDataWrapper | _D | None:
        """Update Agent Knowledge Item.

        Patches editable fields on an Agent Knowledge item.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/agent-knowledge-items/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_knowledge_item is not None:
            params["fields[agent-knowledge-item]"] = ",".join(
                str(_x) for _x in fields_agent_knowledge_item
            )
        payload = _build_body(
            AgentKnowledgeUpdateRequestRequestDataWrapper,
            body,
            resource_type="agent-knowledge-item",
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
            "AgentKnowledgeResponseDataWrapper | _D | None",
            _to_response(
                AgentKnowledgeResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_agent_knowledge_item,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/agent-knowledge-items/{id}",
            summary="Update Agent Knowledge Item",
            description="Patches editable fields on an Agent Knowledge item.\n\nFor snippets, update ``title`` and/or ``content``. For Q&A pairs, update ``question`` and/or ``answer``. Re-indexing on content or answer change is automatic.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_agent_secret(
        self,
        id: str,
        body: AgentSecretUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateAgentSecretAttributes
        | AgentSecretUpdateRequestRequest
        | None = None,
        fields_agent_secret: Annotated[
            list[_AgentSecretFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSecretResponseDataWrapper | _D | None:
        """Update Agent Secret.

        Renames the secret and/or rotates its ``value``.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/agent-secrets/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_secret is not None:
            params["fields[agent-secret]"] = ",".join(
                str(_x) for _x in fields_agent_secret
            )
        payload = _build_body(
            AgentSecretUpdateRequestRequestDataWrapper,
            body,
            resource_type="agent-secret",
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
            "AgentSecretResponseDataWrapper | _D | None",
            _to_response(
                AgentSecretResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_agent_secret,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/agent-secrets/{id}",
            summary="Update Agent Secret",
            description="Renames the secret and/or rotates its ``value``.\n\nRotating the value re-encrypts the secret at rest; every tool that references this secret picks up the new value automatically without per-tool reconfiguration.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_agent_skill(
        self,
        id: str,
        body: AgentSkillUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateAgentSkillAttributes
        | AgentSkillUpdateRequestRequest
        | None = None,
        relationships: UpdateAgentSkillRelationships | None = None,
        fields_agent_skill: Annotated[
            list[_AgentSkillFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentSkillResponseDataWrapper | _D | None:
        """Update Agent Skill.

        Patches one or more fields on an existing skill: ``display_name``, ``description``, ``instructions``, ``status``, ``handoff``, ``countries``, and the ``agent-tools`` relationship or named ``references`` used as ``{{tool ref=}}`` in instructions.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/agent-skills/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_skill is not None:
            params["fields[agent-skill]"] = ",".join(
                str(_x) for _x in fields_agent_skill
            )
        payload = _build_body(
            AgentSkillUpdateRequestRequestDataWrapper,
            body,
            resource_type="agent-skill",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"agent-tools": ("agent-tools", "agent-tool", True)},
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
            "AgentSkillResponseDataWrapper | _D | None",
            _to_response(
                AgentSkillResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_agent_skill,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/agent-skills/{id}",
            summary="Update Agent Skill",
            description="Patches one or more fields on an existing skill: ``display_name``, ``description``, ``instructions``, ``status``, ``handoff``, ``countries``, and the ``agent-tools`` relationship or named ``references`` used as ``{{tool ref=<name>}}`` in instructions.\n\nSend ``instructions`` and ``references`` together when changing either one. They form one replacement document and are validated together. To rebind tools, send a new ``agent-tools`` relationship list; this is a full replacement, not merged. Use ``status: draft`` to pause a custom skill.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_agent_tool(
        self,
        id: str,
        body: AgentToolUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateAgentToolAttributes
        | AgentToolUpdateRequestRequest
        | None = None,
        fields_agent_tool: Annotated[
            list[_AgentToolFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AgentToolResponseDataWrapper | _D | None:
        """Update Agent Tool.

        Patches the tool's config in place: protocol, templated request configuration, variables, and referenced secrets.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/agent-tools/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_agent_tool is not None:
            params["fields[agent-tool]"] = ",".join(str(_x) for _x in fields_agent_tool)
        payload = _build_body(
            AgentToolUpdateRequestRequestDataWrapper,
            body,
            resource_type="agent-tool",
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
            "AgentToolResponseDataWrapper | _D | None",
            _to_response(
                AgentToolResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_agent_tool,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/agent-tools/{id}",
            summary="Update Agent Tool",
            description="Patches the tool's config in place: protocol, templated request configuration, variables, and referenced secrets.\n\nAll skills bound to this tool pick up the new behavior immediately on next call.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_customer_agent(
        self,
        id: str,
        body: CustomerAgentUpdateRequest20260415RequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateCustomerAgentAttributes
        | CustomerAgentUpdateRequest20260415Request
        | None = None,
        fields_customer_agent: Annotated[
            list[_CustomerAgentFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> CustomerAgentResponse20260415DataWrapper | _D | None:
        """Update Customer Agent.

        Patches the Customer Agent resource for the calling company.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/customer-agents/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_customer_agent is not None:
            params["fields[customer-agent]"] = ",".join(
                str(_x) for _x in fields_customer_agent
            )
        payload = _build_body(
            CustomerAgentUpdateRequest20260415RequestDataWrapper,
            body,
            resource_type="customer-agent",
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
            "CustomerAgentResponse20260415DataWrapper | _D | None",
            _to_response(
                CustomerAgentResponse20260415DataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_customer_agent,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/customer-agents/{id}",
            summary="Update Customer Agent",
            description='Patches the Customer Agent resource for the calling company.\n\nThe request body ``data.id`` must match the path parameter. Supports ``name``, ``tone_of_voice``, ``escalation_rules``, ``communication_styles``, ``handoff``, and ``channels``. For tone, provide ``tone_of_voice.preset`` from the supported enum, or ``preset: "custom"`` together with ``custom_instruction``. For ``escalation_rules`` and ``communication_styles``, the supplied array replaces the existing list; omit the field to leave the existing list unchanged. ``handoff`` is merged into the stored default handoff configuration: fields you omit are unchanged, and selecting a helpdesk that is not connected is rejected. In ``channels``, set ``enabled`` to turn a channel on or off. Enabling a channel that has ``blockers`` is rejected, and ``sms`` and ``whatsapp`` cannot be changed through the API. Takes effect on the next turn.',
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_customer_agent_conversation(
        self,
        id: str,
        body: ConversationUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateCustomerAgentConversationAttributes
        | ConversationUpdateRequestRequest
        | None = None,
        relationships: UpdateCustomerAgentConversationRelationships | None = None,
        fields_customer_agent_conversation: Annotated[
            list[_CustomerAgentConversationFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ConversationResponseDataWrapper | _D | None:
        """Update Conversation.

        Update a Customer Agent conversation.

        Scopes: `agents:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/customer-agent-conversations/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_customer_agent_conversation is not None:
            params["fields[customer-agent-conversation]"] = ",".join(
                str(_x) for _x in fields_customer_agent_conversation
            )
        payload = _build_body(
            ConversationUpdateRequestRequestDataWrapper,
            body,
            resource_type="customer-agent-conversation",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"profile": ("profile", "profile", False)},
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
            "ConversationResponseDataWrapper | _D | None",
            _to_response(
                ConversationResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_customer_agent_conversation,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/customer-agent-conversations/{id}",
            summary="Update Conversation",
            description="Update a Customer Agent conversation.\n\n``status``, ``customer``, and ``profile`` are the only updatable fields, and at least one must be provided. Only ``status: closed`` is accepted. ``customer`` can only be set once. ``profile`` can be added once, including to a conversation that already has ``customer``, to sign the customer in.",
            scopes=("agents:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
