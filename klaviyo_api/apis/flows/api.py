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
    FlowActionEncodedResponseResource,
    FlowActionInsertQuery,
    FlowActionInsertQueryAttributes,
    FlowActionResourceIdentifier,
    FlowActionUpdateQuery,
    FlowActionUpdateQueryAttributes,
    FlowCreateQuery,
    FlowCreateQueryAttributes,
    FlowMessageEncodedResponseResource,
    FlowMessageResourceIdentifier,
    FlowResponseResource,
    FlowUpdateQuery,
    FlowUpdateQueryAttributes,
    GetFlowActionEncodedResponse,
    GetFlowActionEncodedResponseCollection,
    GetFlowActionFlowMessageRelationshipResponseCollection,
    GetFlowActionFlowRelationshipResponse,
    GetFlowFlowActionRelationshipListResponseCollection,
    GetFlowMessageActionRelationshipResponse,
    GetFlowMessageEncodedResponse,
    GetFlowMessageEncodedResponseCollection,
    GetFlowMessageTemplateRelationshipResponse,
    GetFlowResponse,
    GetFlowResponseCollection,
    GetFlowTagsRelationshipsResponseCollection,
    GetFlowV2Response,
    GetTagResponseCollection,
    GetTemplateResponse,
    PatchFlowActionEncodedResponse,
    PatchFlowResponse,
    PostFlowActionEncodedResponse,
    PostFlowV2Response,
)

from .params import (
    CreateFlowActionAttributes,
    CreateFlowActionRelationships,
    CreateFlowAttributes,
    UpdateFlowActionAttributes,
    UpdateFlowActionRelationships,
    UpdateFlowAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_FlowActionFields = Literal[
    "created",
    "definition",
    "definition.data",
    "definition.data.action_output_filter",
    "definition.data.action_output_filter.condition_groups",
    "definition.data.branches",
    "definition.data.code_function_id",
    "definition.data.concluded_experiment_id",
    "definition.data.current_experiment",
    "definition.data.current_experiment.allocations",
    "definition.data.current_experiment.automatic_winner_selection_settings",
    "definition.data.current_experiment.automatic_winner_selection_settings.automatic_end_date",
    "definition.data.current_experiment.automatic_winner_selection_settings.automatic_end_statistical_certainty",
    "definition.data.current_experiment.automatic_winner_selection_settings.enabled",
    "definition.data.current_experiment.id",
    "definition.data.current_experiment.name",
    "definition.data.current_experiment.started",
    "definition.data.current_experiment.variations",
    "definition.data.current_experiment.winner_metric",
    "definition.data.delay_until_time",
    "definition.data.delay_until_weekdays",
    "definition.data.experiment_status",
    "definition.data.list_id",
    "definition.data.main_action",
    "definition.data.main_action.data",
    "definition.data.main_action.data.message",
    "definition.data.main_action.data.message.action_buttons",
    "definition.data.main_action.data.message.add_info_link",
    "definition.data.main_action.data.message.add_opt_out_language",
    "definition.data.main_action.data.message.add_org_prefix",
    "definition.data.main_action.data.message.add_tracking_params",
    "definition.data.main_action.data.message.additional_filters",
    "definition.data.main_action.data.message.additional_filters.condition_groups",
    "definition.data.main_action.data.message.android_link",
    "definition.data.main_action.data.message.automation_id",
    "definition.data.main_action.data.message.badge",
    "definition.data.main_action.data.message.badge_options",
    "definition.data.main_action.data.message.badge_options.badge_config",
    "definition.data.main_action.data.message.badge_options.set_from_property",
    "definition.data.main_action.data.message.badge_options.value",
    "definition.data.main_action.data.message.bcc_email",
    "definition.data.main_action.data.message.body",
    "definition.data.main_action.data.message.carousel_cards",
    "definition.data.main_action.data.message.cc_email",
    "definition.data.main_action.data.message.content_available",
    "definition.data.main_action.data.message.conversion_metric_id",
    "definition.data.main_action.data.message.custom_tracking_params",
    "definition.data.main_action.data.message.dynamic_image",
    "definition.data.main_action.data.message.expiry_hours",
    "definition.data.main_action.data.message.fallback_body",
    "definition.data.main_action.data.message.fallback_title",
    "definition.data.main_action.data.message.from_email",
    "definition.data.main_action.data.message.from_label",
    "definition.data.main_action.data.message.id",
    "definition.data.main_action.data.message.image_id",
    "definition.data.main_action.data.message.inbox_ttl_seconds",
    "definition.data.main_action.data.message.include_contact_card",
    "definition.data.main_action.data.message.ios_link",
    "definition.data.main_action.data.message.kv_pairs",
    "definition.data.main_action.data.message.message_hierarchy",
    "definition.data.main_action.data.message.mutable_content",
    "definition.data.main_action.data.message.name",
    "definition.data.main_action.data.message.on_open",
    "definition.data.main_action.data.message.preview_text",
    "definition.data.main_action.data.message.push_platform_target",
    "definition.data.main_action.data.message.push_type",
    "definition.data.main_action.data.message.reply_to_email",
    "definition.data.main_action.data.message.send_to_inbox",
    "definition.data.main_action.data.message.send_to_primary",
    "definition.data.main_action.data.message.shorten_links",
    "definition.data.main_action.data.message.smart_sending_enabled",
    "definition.data.main_action.data.message.sms_quiet_hours_enabled",
    "definition.data.main_action.data.message.sound",
    "definition.data.main_action.data.message.subject_line",
    "definition.data.main_action.data.message.template_id",
    "definition.data.main_action.data.message.title",
    "definition.data.main_action.data.message.transactional",
    "definition.data.main_action.data.message.vendor_id",
    "definition.data.main_action.data.message.video_asset_id",
    "definition.data.main_action.data.message.web_url",
    "definition.data.main_action.data.status",
    "definition.data.main_action.id",
    "definition.data.main_action.links",
    "definition.data.main_action.links.next",
    "definition.data.main_action.temporary_id",
    "definition.data.main_action.type",
    "definition.data.message",
    "definition.data.message.action_buttons",
    "definition.data.message.add_info_link",
    "definition.data.message.add_opt_out_language",
    "definition.data.message.add_org_prefix",
    "definition.data.message.add_tracking_params",
    "definition.data.message.additional_filters",
    "definition.data.message.additional_filters.condition_groups",
    "definition.data.message.android_link",
    "definition.data.message.automation_id",
    "definition.data.message.badge",
    "definition.data.message.badge_options",
    "definition.data.message.badge_options.badge_config",
    "definition.data.message.badge_options.set_from_property",
    "definition.data.message.badge_options.value",
    "definition.data.message.bcc_email",
    "definition.data.message.body",
    "definition.data.message.carousel_cards",
    "definition.data.message.cc_email",
    "definition.data.message.content_available",
    "definition.data.message.conversion_metric_id",
    "definition.data.message.custom_tracking_params",
    "definition.data.message.dynamic_image",
    "definition.data.message.expiry_hours",
    "definition.data.message.fallback_body",
    "definition.data.message.fallback_title",
    "definition.data.message.from_email",
    "definition.data.message.from_label",
    "definition.data.message.headers",
    "definition.data.message.id",
    "definition.data.message.image_id",
    "definition.data.message.inbox_ttl_seconds",
    "definition.data.message.include_contact_card",
    "definition.data.message.ios_link",
    "definition.data.message.kv_pairs",
    "definition.data.message.message_hierarchy",
    "definition.data.message.mutable_content",
    "definition.data.message.name",
    "definition.data.message.on_open",
    "definition.data.message.preview_text",
    "definition.data.message.push_platform_target",
    "definition.data.message.push_type",
    "definition.data.message.reply_to_email",
    "definition.data.message.send_to_inbox",
    "definition.data.message.send_to_primary",
    "definition.data.message.shorten_links",
    "definition.data.message.smart_sending_enabled",
    "definition.data.message.sms_quiet_hours_enabled",
    "definition.data.message.sound",
    "definition.data.message.subject_line",
    "definition.data.message.template_id",
    "definition.data.message.title",
    "definition.data.message.to_emails",
    "definition.data.message.transactional",
    "definition.data.message.url",
    "definition.data.message.vendor_id",
    "definition.data.message.video_asset_id",
    "definition.data.message.web_url",
    "definition.data.name",
    "definition.data.on_execution",
    "definition.data.profile_filter",
    "definition.data.profile_filter.condition_groups",
    "definition.data.profile_operations",
    "definition.data.secondary_value",
    "definition.data.service_configuration",
    "definition.data.service_configuration.event_key",
    "definition.data.service_configuration.event_payload",
    "definition.data.service_configuration.report_id",
    "definition.data.service_configuration.service_method_type",
    "definition.data.service_configuration.tracking_company_id",
    "definition.data.status",
    "definition.data.target_days",
    "definition.data.target_time",
    "definition.data.timezone",
    "definition.data.trigger_filter",
    "definition.data.trigger_filter.condition_groups",
    "definition.data.trigger_id",
    "definition.data.trigger_subtype",
    "definition.data.trigger_type",
    "definition.data.unit",
    "definition.data.value",
    "definition.data.winning_variation_id",
    "definition.id",
    "definition.links",
    "definition.links.next",
    "definition.links.next_if_false",
    "definition.links.next_if_true",
    "definition.temporary_id",
    "definition.type",
    "id",
    "updated",
]
_FlowFields = Literal[
    "archived", "created", "id", "name", "status", "trigger_type", "updated"
]
_FlowMessageFields = Literal[
    "channel",
    "created",
    "definition",
    "definition.action_buttons",
    "definition.add_info_link",
    "definition.add_opt_out_language",
    "definition.add_org_prefix",
    "definition.add_tracking_params",
    "definition.additional_filters",
    "definition.additional_filters.condition_groups",
    "definition.android_link",
    "definition.automation_id",
    "definition.badge",
    "definition.badge_options",
    "definition.badge_options.badge_config",
    "definition.badge_options.set_from_property",
    "definition.badge_options.value",
    "definition.bcc_email",
    "definition.body",
    "definition.carousel_cards",
    "definition.cc_email",
    "definition.content_available",
    "definition.conversion_metric_id",
    "definition.custom_tracking_params",
    "definition.dynamic_image",
    "definition.expiry_hours",
    "definition.fallback_body",
    "definition.fallback_title",
    "definition.from_email",
    "definition.from_label",
    "definition.headers",
    "definition.id",
    "definition.image_id",
    "definition.inbox_ttl_seconds",
    "definition.include_contact_card",
    "definition.ios_link",
    "definition.kv_pairs",
    "definition.message_hierarchy",
    "definition.mutable_content",
    "definition.name",
    "definition.on_open",
    "definition.preview_text",
    "definition.push_platform_target",
    "definition.push_type",
    "definition.reply_to_email",
    "definition.send_to_inbox",
    "definition.send_to_primary",
    "definition.shorten_links",
    "definition.smart_sending_enabled",
    "definition.sms_quiet_hours_enabled",
    "definition.sound",
    "definition.subject_line",
    "definition.template_id",
    "definition.title",
    "definition.to_emails",
    "definition.transactional",
    "definition.url",
    "definition.vendor_id",
    "definition.video_asset_id",
    "definition.web_url",
    "id",
    "updated",
]
_TagFields = Literal["id", "name"]
_TemplateFields = Literal[
    "amp",
    "created",
    "editor_type",
    "html",
    "id",
    "name",
    "screenshot_url",
    "text",
    "updated",
]


class AsyncFlows(Generic[_D]):
    """Klaviyo Flows endpoints. Accessed as `client.Flows` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_flow(
        self,
        body: FlowCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateFlowAttributes | FlowCreateQueryAttributes | None = None,
        additional_fields_flow: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_flow: Annotated[
            list[
                Literal[
                    "archived",
                    "created",
                    "definition",
                    "definition.actions",
                    "definition.entry_action_id",
                    "definition.profile_filter",
                    "definition.profile_filter.condition_groups",
                    "definition.reentry_criteria",
                    "definition.reentry_criteria.duration",
                    "definition.reentry_criteria.unit",
                    "definition.triggers",
                    "id",
                    "name",
                    "status",
                    "trigger_type",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFlowV2Response | _D | None:
        """Create Flow.

        Create a new flow using an encoded flow definition.

        Scopes: `flows:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/flows"
        params: dict[str, Any] = {}
        if additional_fields_flow is not None:
            params["additional-fields[flow]"] = ",".join(
                str(_x) for _x in additional_fields_flow
            )
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        payload = _build_body(
            FlowCreateQuery,
            body,
            resource_type="flow",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFlowV2Response | _D | None",
            _to_response(
                PostFlowV2Response, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_flow,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/flows",
            summary="Create Flow",
            description="Create a new flow using an encoded flow definition.\n\nNew objects within the flow definition, such as actions, will need to use a `temporary_id` field for identification. These will be replaced with traditional `id` fields after successful creation.\n\nA successful request will return the new definition to you.",
            scopes=("flows:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_flow_action(
        self,
        body: FlowActionInsertQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateFlowActionAttributes
        | FlowActionInsertQueryAttributes
        | None = None,
        relationships: CreateFlowActionRelationships | None = None,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFlowActionEncodedResponse | _D | None:
        """Create Flow Action.

        Insert a new action into an existing flow.

        Scopes: `flows:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/flow-actions"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        payload = _build_body(
            FlowActionInsertQuery,
            body,
            resource_type="flow-action",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"flow": ("flow", "flow", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFlowActionEncodedResponse | _D | None",
            _to_response(
                PostFlowActionEncodedResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_flow_action,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/flow-actions",
            summary="Create Flow Action",
            description="Insert a new action into an existing flow.\n\nChoose exactly one placement mechanism:\n\n- Use `anchor-action` to insert after an existing action on one of its outgoing\n  links. The selected anchor link must equal the new action's `temporary_id`,\n  and the new action definition must not include links. Use an anchor to append\n  to a path or insert into an empty conditional or multi-branch path.\n- Use `definition.links.next` to insert before an existing downstream action.\n  The server reconnects that action after the new one.\n- Use `relationships.flow` only to insert the first action into a trigger-only\n  flow whose initialized start path has no actions.\n\n`anchor-action`, links on the new definition, and `relationships.flow` are\nmutually exclusive.\n\nStandard linear actions, standard WhatsApp actions, and multi-branch splits are\nsupported. Conditional splits, trigger splits, action-output splits, A/B tests,\ncontent experiments, and Automated Conversations actions cannot be inserted.\n\nCommunication actions are created in Draft and may need content or template\nconfiguration before activation. Always-live timing and logic actions require\n`allow_live_action: true` when inserted into a live flow and can immediately\naffect profiles already progressing through that flow.\n\nA `201` response confirms that the action was created. The action may take a\nshort time to become available to flow execution. This endpoint is not\nidempotent: retrying after an unknown result can create a duplicate action,\nand `temporary_id` is not an idempotency key.\n\nResponses use persisted values. These can include server-generated multi-branch\nbranch IDs, omission of the request-only `joined` marker, generated message or\nwebhook defaults, and a cloned email template ID that differs from the supplied\ntemplate ID. Invalid placement, unavailable anchors, and missing live-action\nopt-in return standard JSON:API errors with field pointers.",
            scopes=("flows:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_flow(
        self,
        id: Annotated[str, Field(description="ID of the Flow to delete. Ex: XVTP5Q")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Flow.

        Delete a flow with the given flow ID.

        Scopes: `flows:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flows/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_flow,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/flows/{id}",
            summary="Delete Flow",
            description="Delete a flow with the given flow ID.",
            scopes=("flows:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_flow_action(
        self,
        id: Annotated[
            str,
            Field(
                description="ID of the flow action to delete. Ex: 01GDDKASAP8TKDDA2GRZDSVP4H"
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Flow Action.

        Delete a flow action.

        Scopes: `flows:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-actions/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_flow_action,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/flow-actions/{id}",
            summary="Delete Flow Action",
            description="Delete a flow action.",
            scopes=("flows:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_action_for_flow_message(
        self,
        id: str,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowActionEncodedResponse | _D | None:
        """Get Action for Flow Message.

        Get the flow action for a flow message with the given message ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-messages/{_path_segment(id)}/flow-action"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowActionEncodedResponse | _D | None",
            _to_response(
                GetFlowActionEncodedResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_action_for_flow_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-messages/{id}/flow-action",
            summary="Get Action for Flow Message",
            description="Get the flow action for a flow message with the given message ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_message_action = _deprecated_alias(
        "get_flow_message_action", "get_action_for_flow_message"
    )

    async def get_action_id_for_flow_message(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetFlowMessageActionRelationshipResponse | _D | None:
        """Get Action ID for Flow Message.

        Get the relationship for a flow message's flow action, given the flow ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-messages/{_path_segment(id)}/relationships/flow-action"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetFlowMessageActionRelationshipResponse | _D | None",
            _to_response(
                GetFlowMessageActionRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_action_id_for_flow_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-messages/{id}/relationships/flow-action",
            summary="Get Action ID for Flow Message",
            description="Get the relationship for a flow message's flow action, given the flow ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_message_relationships_action = _deprecated_alias(
        "get_flow_message_relationships_action", "get_action_id_for_flow_message"
    )

    async def get_action_ids_for_flow(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `action_type`: `any`, `equals` (string) `status`: `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "action_type",
                "-action_type",
                "created",
                "-created",
                "id",
                "-id",
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowFlowActionRelationshipListResponseCollection | _D:
        """Get Action IDs for Flow.

        Get all relationships for flow actions associated with the given flow ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flows/{_path_segment(id)}/relationships/flow-actions"
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "GetFlowFlowActionRelationshipListResponseCollection | _D",
            _to_response(
                GetFlowFlowActionRelationshipListResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_action_ids_for_flow(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `action_type`: `any`, `equals` (string) `status`: `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "action_type",
                "-action_type",
                "created",
                "-created",
                "id",
                "-id",
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFlowFlowActionRelationshipListResponseCollection | _D]:
        """Iterate every page of `/api/flows/{id}/relationships/flow-actions`, calling `get_action_ids_for_flow`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_action_ids_for_flow(
                id=id,
                filter=filter,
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

    async def iter_action_ids_for_flow_items(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `action_type`: `any`, `equals` (string) `status`: `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "action_type",
                "-action_type",
                "created",
                "-created",
                "id",
                "-id",
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FlowActionResourceIdentifier | _D]:
        """Iterate every resource of `/api/flows/{id}/relationships/flow-actions`, across pages: the
        items of each page `iter_action_ids_for_flow` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_action_ids_for_flow`).
        """
        async for page in self.iter_action_ids_for_flow(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_action_ids_for_flow,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flows/{id}/relationships/flow-actions",
            summary="Get Action IDs for Flow",
            description="Get all relationships for flow actions associated with the given flow ID.\n\nReturns a maximum of 100 flows per request, which can be paginated with cursor-based pagination.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "id": {"operators": ["any"]},
                "action_type": {"operators": ["any", "equals"]},
                "status": {"operators": ["equals"]},
                "created": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_flow_relationships_flow_actions = _deprecated_alias(
        "get_flow_relationships_flow_actions", "get_action_ids_for_flow"
    )
    get_flow_relationships_actions = _deprecated_alias(
        "get_flow_relationships_actions", "get_action_ids_for_flow"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_actions_for_flow(
        self,
        id: str,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `action_type`: `any`, `equals` (string) `status`: `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "action_type",
                "-action_type",
                "created",
                "-created",
                "id",
                "-id",
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowActionEncodedResponseCollection | _D:
        """Get Actions for Flow.

        Get all flow actions associated with the given flow ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flows/{_path_segment(id)}/flow-actions"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "GetFlowActionEncodedResponseCollection | _D",
            _to_response(
                GetFlowActionEncodedResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_actions_for_flow(
        self,
        id: str,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `action_type`: `any`, `equals` (string) `status`: `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "action_type",
                "-action_type",
                "created",
                "-created",
                "id",
                "-id",
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFlowActionEncodedResponseCollection | _D]:
        """Iterate every page of `/api/flows/{id}/flow-actions`, calling `get_actions_for_flow`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_actions_for_flow(
                id=id,
                fields_flow_action=fields_flow_action,
                filter=filter,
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

    async def iter_actions_for_flow_items(
        self,
        id: str,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `action_type`: `any`, `equals` (string) `status`: `equals` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "action_type",
                "-action_type",
                "created",
                "-created",
                "id",
                "-id",
                "status",
                "-status",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FlowActionEncodedResponseResource | _D]:
        """Iterate every resource of `/api/flows/{id}/flow-actions`, across pages: the
        items of each page `iter_actions_for_flow` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_actions_for_flow`).
        """
        async for page in self.iter_actions_for_flow(
            id=id,
            fields_flow_action=fields_flow_action,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_actions_for_flow,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flows/{id}/flow-actions",
            summary="Get Actions for Flow",
            description="Get all flow actions associated with the given flow ID.\n\nReturns a maximum of 50 flows per request, which can be paginated with cursor-based pagination.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "id": {"operators": ["any"]},
                "action_type": {"operators": ["any", "equals"]},
                "status": {"operators": ["equals"]},
                "created": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_flow_flow_actions = _deprecated_alias(
        "get_flow_flow_actions", "get_actions_for_flow"
    )
    get_flow_actions = _deprecated_alias("get_flow_actions", "get_actions_for_flow")

    @requires_dict_responses_for_sparse_fields
    async def get_flow(
        self,
        id: str,
        *,
        additional_fields_flow: Annotated[
            list[Literal["definition"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'definition'"
            ),
        ] = None,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow: Annotated[
            list[
                Literal[
                    "archived",
                    "created",
                    "definition",
                    "definition.actions",
                    "definition.entry_action_id",
                    "definition.profile_filter",
                    "definition.profile_filter.condition_groups",
                    "definition.reentry_criteria",
                    "definition.reentry_criteria.duration",
                    "definition.reentry_criteria.unit",
                    "definition.triggers",
                    "id",
                    "name",
                    "status",
                    "trigger_type",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["flow-actions", "tags"]] | None,
            Field(description="Include related flow-actions or tags."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowV2Response | _D:
        """Get Flow.

        Get a flow with the given flow ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flows/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_flow is not None:
            params["additional-fields[flow]"] = ",".join(
                str(_x) for _x in additional_fields_flow
            )
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowV2Response | _D",
            _to_response(
                GetFlowV2Response, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_flow,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flows/{id}",
            summary="Get Flow",
            description="Get a flow with the given flow ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flow_action(
        self,
        id: str,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["flow", "flow-messages"]] | None,
            Field(description="Include related flow or flow-messages."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowActionEncodedResponse | _D:
        """Get Flow Action.

        Get a flow action from a flow with the given flow action ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-actions/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        if fields_flow_message is not None:
            params["fields[flow-message]"] = ",".join(
                str(_x) for _x in fields_flow_message
            )
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowActionEncodedResponse | _D",
            _to_response(
                GetFlowActionEncodedResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_flow_action,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-actions/{id}",
            summary="Get Flow Action",
            description="Get a flow action from a flow with the given flow action ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flow_action_messages(
        self,
        id: str,
        *,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowMessageEncodedResponseCollection | _D:
        """Get Messages For Flow Action.

        Get all flow messages associated with the given flow action ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-actions/{_path_segment(id)}/flow-messages"
        params: dict[str, Any] = {}
        if fields_flow_message is not None:
            params["fields[flow-message]"] = ",".join(
                str(_x) for _x in fields_flow_message
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "GetFlowMessageEncodedResponseCollection | _D",
            _to_response(
                GetFlowMessageEncodedResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_flow_action_messages(
        self,
        id: str,
        *,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFlowMessageEncodedResponseCollection | _D]:
        """Iterate every page of `/api/flow-actions/{id}/flow-messages`, calling `get_flow_action_messages`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_flow_action_messages(
                id=id,
                fields_flow_message=fields_flow_message,
                filter=filter,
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

    async def iter_flow_action_messages_items(
        self,
        id: str,
        *,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FlowMessageEncodedResponseResource | _D]:
        """Iterate every resource of `/api/flow-actions/{id}/flow-messages`, across pages: the
        items of each page `iter_flow_action_messages` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_flow_action_messages`).
        """
        async for page in self.iter_flow_action_messages(
            id=id,
            fields_flow_message=fields_flow_message,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_flow_action_messages,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-actions/{id}/flow-messages",
            summary="Get Messages For Flow Action",
            description="Get all flow messages associated with the given flow action ID.\n\nReturns a maximum of 50 flow message relationships per request, which can be paginated with cursor-based pagination.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "id": {"operators": ["any"]},
                "name": {
                    "operators": ["contains", "ends-with", "equals", "starts-with"]
                },
                "created": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_messages_for_flow_action = _deprecated_alias(
        "get_messages_for_flow_action", "get_flow_action_messages"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flow_for_flow_action(
        self,
        id: str,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowResponse | _D | None:
        """Get Flow for Flow Action.

        Get the flow associated with the given action ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-actions/{_path_segment(id)}/flow"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowResponse | _D | None",
            _to_response(
                GetFlowResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_flow_for_flow_action,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-actions/{id}/flow",
            summary="Get Flow for Flow Action",
            description="Get the flow associated with the given action ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_action_flow = _deprecated_alias(
        "get_flow_action_flow", "get_flow_for_flow_action"
    )

    async def get_flow_id_for_flow_action(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetFlowActionFlowRelationshipResponse | _D | None:
        """Get Flow ID for Flow Action.

        Get the flow associated with the given action ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-actions/{_path_segment(id)}/relationships/flow"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetFlowActionFlowRelationshipResponse | _D | None",
            _to_response(
                GetFlowActionFlowRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_flow_id_for_flow_action,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-actions/{id}/relationships/flow",
            summary="Get Flow ID for Flow Action",
            description="Get the flow associated with the given action ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_action_relationships_flow = _deprecated_alias(
        "get_flow_action_relationships_flow", "get_flow_id_for_flow_action"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flow_message(
        self,
        id: str,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow_message: Annotated[
            list[_FlowMessageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["flow-action", "template"]] | None,
            Field(description="Include related flow-action or template."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowMessageEncodedResponse | _D:
        """Get Flow Message.

        Get a flow message from a flow with the given flow message ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-messages/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        if fields_flow_message is not None:
            params["fields[flow-message]"] = ",".join(
                str(_x) for _x in fields_flow_message
            )
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowMessageEncodedResponse | _D",
            _to_response(
                GetFlowMessageEncodedResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_flow_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-messages/{id}",
            summary="Get Flow Message",
            description="Get a flow message from a flow with the given flow message ID.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flows(
        self,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `status`: `equals` (string) `archived`: `equals` (boolean) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `trigger_type`: `equals` (allowed values: `'Metric'`, `'Added to List'`, `'Unconfigured'`, `'Date Based'`, `'Price Drop'`, `'Low Inventory'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-actions", "tags"]] | None,
            Field(description="Include related flow-actions or tags."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "status",
                "-status",
                "trigger_type",
                "-trigger_type",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowResponseCollection | _D:
        """Get Flows.

        Get all flows in an account.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/flows"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "GetFlowResponseCollection | _D",
            _to_response(
                GetFlowResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_flows(
        self,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `status`: `equals` (string) `archived`: `equals` (boolean) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `trigger_type`: `equals` (allowed values: `'Metric'`, `'Added to List'`, `'Unconfigured'`, `'Date Based'`, `'Price Drop'`, `'Low Inventory'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-actions", "tags"]] | None,
            Field(description="Include related flow-actions or tags."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "status",
                "-status",
                "trigger_type",
                "-trigger_type",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFlowResponseCollection | _D]:
        """Iterate every page of `/api/flows`, calling `get_flows`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_flows(
                fields_flow_action=fields_flow_action,
                fields_flow=fields_flow,
                fields_tag=fields_tag,
                filter=filter,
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

    async def iter_flows_items(
        self,
        *,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any` (string) `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `status`: `equals` (string) `archived`: `equals` (boolean) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `trigger_type`: `equals` (allowed values: `'Metric'`, `'Added to List'`, `'Unconfigured'`, `'Date Based'`, `'Price Drop'`, `'Low Inventory'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-actions", "tags"]] | None,
            Field(description="Include related flow-actions or tags."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "status",
                "-status",
                "trigger_type",
                "-trigger_type",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FlowResponseResource | _D]:
        """Iterate every resource of `/api/flows`, across pages: the
        items of each page `iter_flows` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_flows`).
        """
        async for page in self.iter_flows(
            fields_flow_action=fields_flow_action,
            fields_flow=fields_flow,
            fields_tag=fields_tag,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_flows,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flows",
            summary="Get Flows",
            description="Get all flows in an account.\n\nReturns a maximum of 50 flows per request, which can be paginated with cursor-based pagination.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "id": {"operators": ["any"]},
                "name": {
                    "operators": ["contains", "ends-with", "equals", "starts-with"]
                },
                "status": {"operators": ["equals"]},
                "archived": {"operators": ["equals"], "type": "bool"},
                "created": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "trigger_type": {
                    "operators": ["equals"],
                    "enum": [
                        "Metric",
                        "Added to List",
                        "Unconfigured",
                        "Date Based",
                        "Price Drop",
                        "Low Inventory",
                    ],
                },
            },
        ),
    )

    async def get_message_ids_for_flow_action(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowActionFlowMessageRelationshipResponseCollection | _D:
        """Get Message IDs for Flow Action.

        Get all relationships for flow messages associated with the given flow action ID.

        Scopes: `flows:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-actions/{_path_segment(id)}/relationships/flow-messages"
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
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
            "GetFlowActionFlowMessageRelationshipResponseCollection | _D",
            _to_response(
                GetFlowActionFlowMessageRelationshipResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_message_ids_for_flow_action(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFlowActionFlowMessageRelationshipResponseCollection | _D]:
        """Iterate every page of `/api/flow-actions/{id}/relationships/flow-messages`, calling `get_message_ids_for_flow_action`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_message_ids_for_flow_action(
                id=id,
                filter=filter,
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

    async def iter_message_ids_for_flow_action_items(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `created`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `equals`, `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal[
                "created",
                "-created",
                "id",
                "-id",
                "name",
                "-name",
                "updated",
                "-updated",
            ]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FlowMessageResourceIdentifier | _D]:
        """Iterate every resource of `/api/flow-actions/{id}/relationships/flow-messages`, across pages: the
        items of each page `iter_message_ids_for_flow_action` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_message_ids_for_flow_action`).
        """
        async for page in self.iter_message_ids_for_flow_action(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_message_ids_for_flow_action,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-actions/{id}/relationships/flow-messages",
            summary="Get Message IDs for Flow Action",
            description="Get all relationships for flow messages associated with the given flow action ID.\n\nReturns a maximum of 50 flow message relationships per request, which can be paginated with cursor-based pagination.",
            scopes=("flows:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "name": {
                    "operators": ["contains", "ends-with", "equals", "starts-with"]
                },
                "created": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
                    "operators": [
                        "equals",
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_flow_action_relationships_messages = _deprecated_alias(
        "get_flow_action_relationships_messages", "get_message_ids_for_flow_action"
    )

    async def get_tag_ids_for_flow(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetFlowTagsRelationshipsResponseCollection | _D:
        """Get Tag IDs for Flow.

        Return the tag IDs of all tags associated with the given flow.

        Scopes: `flows:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flows/{_path_segment(id)}/relationships/tags"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetFlowTagsRelationshipsResponseCollection | _D",
            _to_response(
                GetFlowTagsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tag_ids_for_flow,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flows/{id}/relationships/tags",
            summary="Get Tag IDs for Flow",
            description="Return the tag IDs of all tags associated with the given flow.",
            scopes=("flows:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_relationships_tags = _deprecated_alias(
        "get_flow_relationships_tags", "get_tag_ids_for_flow"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tags_for_flow(
        self,
        id: str,
        *,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags for Flow.

        Return all tags associated with the given flow ID.

        Scopes: `flows:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flows/{_path_segment(id)}/tags"
        params: dict[str, Any] = {}
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagResponseCollection | _D",
            _to_response(
                GetTagResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tags_for_flow,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flows/{id}/tags",
            summary="Get Tags for Flow",
            description="Return all tags associated with the given flow ID.",
            scopes=("flows:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_tags = _deprecated_alias("get_flow_tags", "get_tags_for_flow")

    @requires_dict_responses_for_sparse_fields
    async def get_template_for_flow_message(
        self,
        id: str,
        *,
        fields_template: Annotated[
            list[_TemplateFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTemplateResponse | _D | None:
        """Get Template for Flow Message.

        Return the related template

        Scopes: `templates:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-messages/{_path_segment(id)}/template"
        params: dict[str, Any] = {}
        if fields_template is not None:
            params["fields[template]"] = ",".join(str(_x) for _x in fields_template)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTemplateResponse | _D | None",
            _to_response(
                GetTemplateResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_template_for_flow_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-messages/{id}/template",
            summary="Get Template for Flow Message",
            description="Return the related template",
            scopes=("templates:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_message_template = _deprecated_alias(
        "get_flow_message_template", "get_template_for_flow_message"
    )

    async def get_template_id_for_flow_message(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetFlowMessageTemplateRelationshipResponse | _D | None:
        """Get Template ID for Flow Message.

        Returns the ID of the related template

        Scopes: `templates:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/flow-messages/{_path_segment(id)}/relationships/template"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetFlowMessageTemplateRelationshipResponse | _D | None",
            _to_response(
                GetFlowMessageTemplateRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_template_id_for_flow_message,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/flow-messages/{id}/relationships/template",
            summary="Get Template ID for Flow Message",
            description="Returns the ID of the related template",
            scopes=("templates:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_message_relationships_template = _deprecated_alias(
        "get_flow_message_relationships_template", "get_template_id_for_flow_message"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_flow(
        self,
        id: Annotated[str, Field(description="ID of the Flow to update. Ex: XVTP5Q")],
        body: FlowUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateFlowAttributes | FlowUpdateQueryAttributes | None = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchFlowResponse | _D | None:
        """Update Flow Status.

        Update the status of a flow with the given flow ID, and all actions in that flow.

        Scopes: `flows:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/flows/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        payload = _build_body(
            FlowUpdateQuery,
            body,
            resource_type="flow",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchFlowResponse | _D | None",
            _to_response(
                PatchFlowResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_flow,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/flows/{id}",
            summary="Update Flow Status",
            description="Update the status of a flow with the given flow ID, and all actions in that flow.",
            scopes=("flows:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_flow_action(
        self,
        id: str,
        body: FlowActionUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateFlowActionAttributes
        | FlowActionUpdateQueryAttributes
        | None = None,
        relationships: UpdateFlowActionRelationships | None = None,
        fields_flow_action: Annotated[
            list[_FlowActionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchFlowActionEncodedResponse | _D | None:
        """Update Flow Action.

        Update a flow action.

        Scopes: `flows:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/flow-actions/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_flow_action is not None:
            params["fields[flow-action]"] = ",".join(
                str(_x) for _x in fields_flow_action
            )
        payload = _build_body(
            FlowActionUpdateQuery,
            body,
            resource_type="flow-action",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "winning-variation": ("winning-variation", "flow-action", False)
            },
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchFlowActionEncodedResponse | _D | None",
            _to_response(
                PatchFlowActionEncodedResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_flow_action,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/flow-actions/{id}",
            summary="Update Flow Action",
            description="Update a flow action.",
            scopes=("flows:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
