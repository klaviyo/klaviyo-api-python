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
    AutoReplyCreateRequest,
    AutoReplyCreateRequestDataWrapper,
    AutoReplyDocument,
    AutoReplyStatusUpdateRequest,
    AutoReplyStatusUpdateRequestDataWrapper,
    AutoReplySummaryData,
    AutoReplySummaryDataListWrapper,
)

from .params import (
    CreateSocialAutoReplyAttributes,
    UpdateSocialAutoReplyStatusAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_SocialAutoReplyFields = Literal[
    "abandonment_timeout",
    "channel_filters",
    "description",
    "fallback_message",
    "id",
    "max_reprompt_count",
    "name",
    "reprompt_message",
    "status",
    "termination",
    "termination.config",
    "termination.id",
    "termination.message_content_type",
    "termination.termination_type",
    "trigger_keywords",
]
_SocialAutoReplyPromptFields = Literal[
    "config",
    "config.click_to_text_channel",
    "config.country_code",
    "config.date_format",
    "config.invalid_response_message",
    "config.keyword",
    "config.max_response_length",
    "config.message",
    "config.sending_number",
    "config.subscription_types",
    "config.template_message",
    "config.text_message_body",
    "id",
    "is_archived",
    "message_content_type",
    "name",
    "options",
    "profile_property",
    "prompt",
    "prompt_type",
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncSocial(Generic[_D]):
    """Klaviyo Social endpoints (BETA). Accessed as `client.beta.Social` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_social_auto_reply(
        self,
        body: AutoReplyCreateRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateSocialAutoReplyAttributes
        | AutoReplyCreateRequest
        | None = None,
        fields_social_auto_reply: Annotated[
            list[_SocialAutoReplyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_social_auto_reply_prompt: Annotated[
            list[_SocialAutoReplyPromptFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["social-auto-reply-prompts"]] | None,
            Field(description="Include related social-auto-reply-prompts."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AutoReplyDocument | _D | None:
        """Create Social Auto Reply.

        Synchronously create a draft and return the saved resource.

        Scopes: `social:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/social-auto-replies"
        params: dict[str, Any] = {}
        if fields_social_auto_reply is not None:
            params["fields[social-auto-reply]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply
            )
        if fields_social_auto_reply_prompt is not None:
            params["fields[social-auto-reply-prompt]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply_prompt
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            AutoReplyCreateRequestDataWrapper,
            body,
            resource_type="social-auto-reply",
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
            "AutoReplyDocument | _D | None",
            _to_response(
                AutoReplyDocument, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_social_auto_reply,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/social-auto-replies",
            summary="Create Social Auto Reply",
            description="Synchronously create a draft and return the saved resource.\n\nCreation has no idempotency key. Do not automatically retry after a lost response; use a credential with social:read to reconcile by name with list and retrieve before creating again.",
            scopes=("social:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_social_auto_replies(
        self,
        *,
        fields_social_auto_reply: Annotated[
            list[Literal["description", "id", "name", "status", "trigger_keywords"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `equals` (string) `status`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AutoReplySummaryDataListWrapper | _D:
        """Get Social Auto Replies.

        List summaries in descending ID order. Filter before pagination.

        Scopes: `social:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/social-auto-replies"
        params: dict[str, Any] = {}
        if fields_social_auto_reply is not None:
            params["fields[social-auto-reply]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply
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
            "AutoReplySummaryDataListWrapper | _D",
            _to_response(
                AutoReplySummaryDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_social_auto_replies(
        self,
        *,
        fields_social_auto_reply: Annotated[
            list[Literal["description", "id", "name", "status", "trigger_keywords"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `equals` (string) `status`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AutoReplySummaryDataListWrapper | _D]:
        """Iterate every page of `/api/social-auto-replies`, calling `get_social_auto_replies`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_social_auto_replies(
                fields_social_auto_reply=fields_social_auto_reply,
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

    async def iter_social_auto_replies_items(
        self,
        *,
        fields_social_auto_reply: Annotated[
            list[Literal["description", "id", "name", "status", "trigger_keywords"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `equals` (string) `status`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[AutoReplySummaryData | _D]:
        """Iterate every resource of `/api/social-auto-replies`, across pages: the
        items of each page `iter_social_auto_replies` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_social_auto_replies`).
        """
        async for page in self.iter_social_auto_replies(
            fields_social_auto_reply=fields_social_auto_reply,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_social_auto_replies,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/social-auto-replies",
            summary="Get Social Auto Replies",
            description="List summaries in descending ID order. Filter before pagination.\n\nSupports equals/contains on name and equals on status, combined with and. Retrieve a reply to read its saved configuration.",
            scopes=("social:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "name": {"operators": ["contains", "equals"]},
                "status": {"operators": ["equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_social_auto_reply(
        self,
        id: str,
        *,
        fields_social_auto_reply: Annotated[
            list[_SocialAutoReplyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_social_auto_reply_prompt: Annotated[
            list[_SocialAutoReplyPromptFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["social-auto-reply-prompts"]] | None,
            Field(description="Include related social-auto-reply-prompts."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AutoReplyDocument | _D:
        """Get Social Auto Reply.

        Retrieve saved configuration, including incomplete legacy drafts.

        Scopes: `social:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/social-auto-replies/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_social_auto_reply is not None:
            params["fields[social-auto-reply]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply
            )
        if fields_social_auto_reply_prompt is not None:
            params["fields[social-auto-reply-prompt]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply_prompt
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
            "AutoReplyDocument | _D",
            _to_response(
                AutoReplyDocument, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_social_auto_reply,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/social-auto-replies/{id}",
            summary="Get Social Auto Reply",
            description="Retrieve saved configuration, including incomplete legacy drafts.\n\nRequest include=social-auto-reply-prompts for prompt settings and their list linkage.",
            scopes=("social:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_social_auto_reply_status(
        self,
        id: str,
        body: AutoReplyStatusUpdateRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateSocialAutoReplyStatusAttributes
        | AutoReplyStatusUpdateRequest
        | None = None,
        fields_social_auto_reply: Annotated[
            list[_SocialAutoReplyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_social_auto_reply_prompt: Annotated[
            list[_SocialAutoReplyPromptFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["social-auto-reply-prompts"]] | None,
            Field(description="Include related social-auto-reply-prompts."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AutoReplyDocument | _D | None:
        """Update Social Auto Reply Status.

        Set status to active or draft. Configuration edits are unsupported.

        Scopes: `social:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/social-auto-replies/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_social_auto_reply is not None:
            params["fields[social-auto-reply]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply
            )
        if fields_social_auto_reply_prompt is not None:
            params["fields[social-auto-reply-prompt]"] = ",".join(
                str(_x) for _x in fields_social_auto_reply_prompt
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        payload = _build_body(
            AutoReplyStatusUpdateRequestDataWrapper,
            body,
            resource_type="social-auto-reply",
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
            "AutoReplyDocument | _D | None",
            _to_response(
                AutoReplyDocument, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_social_auto_reply_status,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/social-auto-replies/{id}",
            summary="Update Social Auto Reply Status",
            description="Set status to active or draft. Configuration edits are unsupported.\n\nUnpublishing closes outstanding conversations. Republishing does not reopen them. Queued messages may still arrive after unpublishing.",
            scopes=("social:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    update_social_auto_reply = _deprecated_alias(
        "update_social_auto_reply", "update_social_auto_reply_status"
    )
