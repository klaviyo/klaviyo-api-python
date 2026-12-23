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
    GetFlowResponseCollection,
    GetListFlowTriggersRelationshipsResponseCollection,
    GetListListResponseCollection,
    GetListMemberResponseCollection,
    GetListMemberResponseCollectionItem,
    GetListProfilesRelationshipsResponseCollection,
    GetListRetrieveResponse,
    GetListTagsRelationshipsResponseCollection,
    GetTagResponseCollection,
    ListCreateQuery,
    ListCreateQueryAttributes,
    ListListResponseResource,
    ListMembersAddQuery,
    ListMembersDeleteQuery,
    ListPartialUpdateQuery,
    ListPartialUpdateQueryAttributes,
    PatchListPartialUpdateResponse,
    PostListCreateResponse,
    ProfileResourceIdentifier,
)

from .params import (
    CreateListAttributes,
    UpdateListAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_FlowFields = Literal[
    "archived", "created", "id", "name", "status", "trigger_type", "updated"
]
_ListFields = Literal["created", "id", "name", "opt_in_process", "updated"]
_TagFields = Literal["id", "name"]


class AsyncLists(Generic[_D]):
    """Klaviyo Lists endpoints. Accessed as `client.Lists` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def add_profiles_to_list(
        self,
        id: str,
        body: ListMembersAddQuery | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Add Profiles to List.

        Add a profile to a list with the given list ID.

        Scopes: `lists:write`, `profiles:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/lists/{_path_segment(id)}/relationships/profiles"
        payload = _build_body(
            ListMembersAddQuery, body, resource_type="profile", ids=ids, required=True
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        add_profiles_to_list,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/lists/{id}/relationships/profiles",
            summary="Add Profiles to List",
            description="Add a profile to a list with the given list ID.\n\nIt is recommended that you use the Subscribe Profiles endpoint if you're trying to give a profile consent to receive email marketing, SMS marketing, or both.\n\nThis endpoint accepts a maximum of 1000 profiles per call.",
            scopes=("lists:write", "profiles:write"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    create_list_relationships = _deprecated_alias(
        "create_list_relationships", "add_profiles_to_list"
    )
    create_list_relationships_profile = _deprecated_alias(
        "create_list_relationships_profile", "add_profiles_to_list"
    )
    create_list_relationships_profiles = _deprecated_alias(
        "create_list_relationships_profiles", "add_profiles_to_list"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_list(
        self,
        body: ListCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateListAttributes | ListCreateQueryAttributes | None = None,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostListCreateResponse | _D | None:
        """Create List.

        Create a new list.

        Scopes: `lists:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/lists"
        params: dict[str, Any] = {}
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        payload = _build_body(
            ListCreateQuery,
            body,
            resource_type="list",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostListCreateResponse | _D | None",
            _to_response(
                PostListCreateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_list,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/lists",
            summary="Create List",
            description="Create a new list.",
            scopes=("lists:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    async def delete_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete List.

        Delete a list with the given list ID.

        Scopes: `lists:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/lists/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_list,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/lists/{id}",
            summary="Delete List",
            description="Delete a list with the given list ID.",
            scopes=("lists:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flows_triggered_by_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowResponseCollection | _D:
        """Get Flows Triggered by List.

        Get all flows where the given list ID is being used as the trigger.

        Scopes: `flows:read`, `lists:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/lists/{_path_segment(id)}/flow-triggers"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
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

    setattr(
        get_flows_triggered_by_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}/flow-triggers",
            summary="Get Flows Triggered by List",
            description="Get all flows where the given list ID is being used as the trigger.",
            scopes=("flows:read", "lists:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_triggers_for_list = _deprecated_alias(
        "get_flow_triggers_for_list", "get_flows_triggered_by_list"
    )
    get_list_flow_triggers = _deprecated_alias(
        "get_list_flow_triggers", "get_flows_triggered_by_list"
    )

    async def get_ids_for_flows_triggered_by_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetListFlowTriggersRelationshipsResponseCollection | _D:
        """Get IDs for Flows Triggered by List.

        Get the IDs of all flows where the given list is being used as the trigger.

        Scopes: `flows:read`, `lists:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/lists/{_path_segment(id)}/relationships/flow-triggers"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetListFlowTriggersRelationshipsResponseCollection | _D",
            _to_response(
                GetListFlowTriggersRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_ids_for_flows_triggered_by_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}/relationships/flow-triggers",
            summary="Get IDs for Flows Triggered by List",
            description="Get the IDs of all flows where the given list is being used as the trigger.",
            scopes=("flows:read", "lists:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_flow_trigger_ids_for_list = _deprecated_alias(
        "get_flow_trigger_ids_for_list", "get_ids_for_flows_triggered_by_list"
    )
    get_list_relationships_flow_triggers = _deprecated_alias(
        "get_list_relationships_flow_triggers", "get_ids_for_flows_triggered_by_list"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_list: Annotated[
            list[Literal["profile_count"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'profile_count'"
            ),
        ] = None,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_list: Annotated[
            list[
                Literal[
                    "created",
                    "id",
                    "name",
                    "opt_in_process",
                    "profile_count",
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
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetListRetrieveResponse | _D:
        """Get List.

        Get a list with the given list ID.

        Scopes: `lists:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/lists/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_list is not None:
            params["additional-fields[list]"] = ",".join(
                str(_x) for _x in additional_fields_list
            )
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetListRetrieveResponse | _D",
            _to_response(
                GetListRetrieveResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}",
            summary="Get List",
            description="Get a list with the given list ID.",
            scopes=("lists:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_lists(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `equals` (string) `id`: `any`, `equals` (string) `created`: `greater-than` (date-time) `updated`: `greater-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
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
    ) -> GetListListResponseCollection | _D:
        """Get Lists.

        Get all lists in an account.

        Scopes: `lists:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/lists"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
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
            "GetListListResponseCollection | _D",
            _to_response(
                GetListListResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_lists(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `equals` (string) `id`: `any`, `equals` (string) `created`: `greater-than` (date-time) `updated`: `greater-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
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
    ) -> AsyncIterator[GetListListResponseCollection | _D]:
        """Iterate every page of `/api/lists`, calling `get_lists`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_lists(
                fields_flow=fields_flow,
                fields_list=fields_list,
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

    async def iter_lists_items(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `equals` (string) `id`: `any`, `equals` (string) `created`: `greater-than` (date-time) `updated`: `greater-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers", "tags"]] | None,
            Field(description="Include related flow-triggers or tags."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 10. Min: 1. Max: 10.")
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
    ) -> AsyncIterator[ListListResponseResource | _D]:
        """Iterate every resource of `/api/lists`, across pages: the
        items of each page `iter_lists` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_lists`).
        """
        async for page in self.iter_lists(
            fields_flow=fields_flow,
            fields_list=fields_list,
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
        get_lists,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists",
            summary="Get Lists",
            description="Get all lists in an account.\n\nFilter to request a subset of all lists. Lists can be filtered by `id`, `name`, `created`, and `updated` fields.\n\nReturns a maximum of 10 results per page.",
            scopes=("lists:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "name": {"operators": ["any", "equals"]},
                "id": {"operators": ["any", "equals"]},
                "created": {"operators": ["greater-than"], "type": "datetime"},
                "updated": {"operators": ["greater-than"], "type": "datetime"},
            },
        ),
    )

    async def get_profile_ids_for_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetListProfilesRelationshipsResponseCollection | _D:
        """Get Profile IDs for List.

        Get profile membership relationships for a list with the given list ID.

        Scopes: `lists:read`, `profiles:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/lists/{_path_segment(id)}/relationships/profiles"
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
            "GetListProfilesRelationshipsResponseCollection | _D",
            _to_response(
                GetListProfilesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profile_ids_for_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetListProfilesRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/lists/{id}/relationships/profiles`, calling `get_profile_ids_for_list`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profile_ids_for_list(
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

    async def iter_profile_ids_for_list_items(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileResourceIdentifier | _D]:
        """Iterate every resource of `/api/lists/{id}/relationships/profiles`, across pages: the
        items of each page `iter_profile_ids_for_list` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profile_ids_for_list`).
        """
        async for page in self.iter_profile_ids_for_list(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profile_ids_for_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}/relationships/profiles",
            summary="Get Profile IDs for List",
            description="Get profile membership relationships for a list with the given list ID.",
            scopes=("lists:read", "profiles:read"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "email": {"operators": ["any", "equals"]},
                "phone_number": {"operators": ["any", "equals"]},
                "push_token": {"operators": ["any", "equals"]},
                "_kx": {"operators": ["equals"]},
                "joined_group_at": {
                    "operators": [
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

    get_list_relationships_profiles = _deprecated_alias(
        "get_list_relationships_profiles", "get_profile_ids_for_list"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profiles_for_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "hashed_email",
                    "hashed_phone_number",
                    "id",
                    "image",
                    "joined_group_at",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "predictive_analytics",
                    "predictive_analytics.average_days_between_orders",
                    "predictive_analytics.average_order_value",
                    "predictive_analytics.churn_probability",
                    "predictive_analytics.discount_affinity",
                    "predictive_analytics.discount_affinity.is_control",
                    "predictive_analytics.discount_affinity.predicted_rank",
                    "predictive_analytics.expected_date_of_next_order",
                    "predictive_analytics.historic_clv",
                    "predictive_analytics.historic_number_of_orders",
                    "predictive_analytics.predicted_clv",
                    "predictive_analytics.predicted_number_of_orders",
                    "predictive_analytics.ranked_channel_affinity",
                    "predictive_analytics.total_clv",
                    "properties",
                    "subscriptions",
                    "subscriptions.data_sharing_and_selling",
                    "subscriptions.data_sharing_and_selling.can_receive",
                    "subscriptions.data_sharing_and_selling.consent",
                    "subscriptions.data_sharing_and_selling.consent_timestamp",
                    "subscriptions.data_sharing_and_selling.created_timestamp",
                    "subscriptions.data_sharing_and_selling.last_updated",
                    "subscriptions.data_sharing_and_selling.metadata",
                    "subscriptions.data_sharing_and_selling.valid_until",
                    "subscriptions.email",
                    "subscriptions.email.click_tracking",
                    "subscriptions.email.click_tracking.can_receive",
                    "subscriptions.email.click_tracking.consent",
                    "subscriptions.email.click_tracking.consent_timestamp",
                    "subscriptions.email.click_tracking.created_timestamp",
                    "subscriptions.email.click_tracking.last_updated",
                    "subscriptions.email.click_tracking.metadata",
                    "subscriptions.email.click_tracking.valid_until",
                    "subscriptions.email.marketing",
                    "subscriptions.email.marketing.can_receive_email_marketing",
                    "subscriptions.email.marketing.consent",
                    "subscriptions.email.marketing.consent_timestamp",
                    "subscriptions.email.marketing.custom_method_detail",
                    "subscriptions.email.marketing.double_optin",
                    "subscriptions.email.marketing.last_updated",
                    "subscriptions.email.marketing.list_suppressions",
                    "subscriptions.email.marketing.method",
                    "subscriptions.email.marketing.method_detail",
                    "subscriptions.email.marketing.suppression",
                    "subscriptions.email.open_tracking",
                    "subscriptions.email.open_tracking.can_receive",
                    "subscriptions.email.open_tracking.consent",
                    "subscriptions.email.open_tracking.consent_timestamp",
                    "subscriptions.email.open_tracking.created_timestamp",
                    "subscriptions.email.open_tracking.last_updated",
                    "subscriptions.email.open_tracking.metadata",
                    "subscriptions.email.open_tracking.valid_until",
                    "subscriptions.mobile_push",
                    "subscriptions.mobile_push.marketing",
                    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
                    "subscriptions.mobile_push.marketing.consent",
                    "subscriptions.mobile_push.marketing.consent_timestamp",
                    "subscriptions.sms",
                    "subscriptions.sms.marketing",
                    "subscriptions.sms.marketing.can_receive_sms_marketing",
                    "subscriptions.sms.marketing.consent",
                    "subscriptions.sms.marketing.consent_timestamp",
                    "subscriptions.sms.marketing.last_updated",
                    "subscriptions.sms.marketing.method",
                    "subscriptions.sms.marketing.method_detail",
                    "subscriptions.sms.transactional",
                    "subscriptions.sms.transactional.can_receive_sms_transactional",
                    "subscriptions.sms.transactional.consent",
                    "subscriptions.sms.transactional.consent_timestamp",
                    "subscriptions.sms.transactional.last_updated",
                    "subscriptions.sms.transactional.method",
                    "subscriptions.sms.transactional.method_detail",
                    "subscriptions.whatsapp",
                    "subscriptions.whatsapp.conversational",
                    "subscriptions.whatsapp.conversational.can_receive",
                    "subscriptions.whatsapp.conversational.consent",
                    "subscriptions.whatsapp.conversational.consent_timestamp",
                    "subscriptions.whatsapp.conversational.created_timestamp",
                    "subscriptions.whatsapp.conversational.last_updated",
                    "subscriptions.whatsapp.conversational.metadata",
                    "subscriptions.whatsapp.conversational.phone_number",
                    "subscriptions.whatsapp.conversational.valid_until",
                    "subscriptions.whatsapp.marketing",
                    "subscriptions.whatsapp.marketing.can_receive",
                    "subscriptions.whatsapp.marketing.consent",
                    "subscriptions.whatsapp.marketing.consent_timestamp",
                    "subscriptions.whatsapp.marketing.created_timestamp",
                    "subscriptions.whatsapp.marketing.last_updated",
                    "subscriptions.whatsapp.marketing.metadata",
                    "subscriptions.whatsapp.marketing.phone_number",
                    "subscriptions.whatsapp.marketing.valid_until",
                    "subscriptions.whatsapp.transactional",
                    "subscriptions.whatsapp.transactional.can_receive",
                    "subscriptions.whatsapp.transactional.consent",
                    "subscriptions.whatsapp.transactional.consent_timestamp",
                    "subscriptions.whatsapp.transactional.created_timestamp",
                    "subscriptions.whatsapp.transactional.last_updated",
                    "subscriptions.whatsapp.transactional.metadata",
                    "subscriptions.whatsapp.transactional.phone_number",
                    "subscriptions.whatsapp.transactional.valid_until",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetListMemberResponseCollection | _D:
        """Get Profiles for List.

        Get all profiles within a list with the given list ID.

        Scopes: `lists:read`, `profiles:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/lists/{_path_segment(id)}/profiles"
        params: dict[str, Any] = {}
        if additional_fields_profile is not None:
            params["additional-fields[profile]"] = ",".join(
                str(_x) for _x in additional_fields_profile
            )
        if fields_profile is not None:
            params["fields[profile]"] = ",".join(str(_x) for _x in fields_profile)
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
            "GetListMemberResponseCollection | _D",
            _to_response(
                GetListMemberResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profiles_for_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "hashed_email",
                    "hashed_phone_number",
                    "id",
                    "image",
                    "joined_group_at",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "predictive_analytics",
                    "predictive_analytics.average_days_between_orders",
                    "predictive_analytics.average_order_value",
                    "predictive_analytics.churn_probability",
                    "predictive_analytics.discount_affinity",
                    "predictive_analytics.discount_affinity.is_control",
                    "predictive_analytics.discount_affinity.predicted_rank",
                    "predictive_analytics.expected_date_of_next_order",
                    "predictive_analytics.historic_clv",
                    "predictive_analytics.historic_number_of_orders",
                    "predictive_analytics.predicted_clv",
                    "predictive_analytics.predicted_number_of_orders",
                    "predictive_analytics.ranked_channel_affinity",
                    "predictive_analytics.total_clv",
                    "properties",
                    "subscriptions",
                    "subscriptions.data_sharing_and_selling",
                    "subscriptions.data_sharing_and_selling.can_receive",
                    "subscriptions.data_sharing_and_selling.consent",
                    "subscriptions.data_sharing_and_selling.consent_timestamp",
                    "subscriptions.data_sharing_and_selling.created_timestamp",
                    "subscriptions.data_sharing_and_selling.last_updated",
                    "subscriptions.data_sharing_and_selling.metadata",
                    "subscriptions.data_sharing_and_selling.valid_until",
                    "subscriptions.email",
                    "subscriptions.email.click_tracking",
                    "subscriptions.email.click_tracking.can_receive",
                    "subscriptions.email.click_tracking.consent",
                    "subscriptions.email.click_tracking.consent_timestamp",
                    "subscriptions.email.click_tracking.created_timestamp",
                    "subscriptions.email.click_tracking.last_updated",
                    "subscriptions.email.click_tracking.metadata",
                    "subscriptions.email.click_tracking.valid_until",
                    "subscriptions.email.marketing",
                    "subscriptions.email.marketing.can_receive_email_marketing",
                    "subscriptions.email.marketing.consent",
                    "subscriptions.email.marketing.consent_timestamp",
                    "subscriptions.email.marketing.custom_method_detail",
                    "subscriptions.email.marketing.double_optin",
                    "subscriptions.email.marketing.last_updated",
                    "subscriptions.email.marketing.list_suppressions",
                    "subscriptions.email.marketing.method",
                    "subscriptions.email.marketing.method_detail",
                    "subscriptions.email.marketing.suppression",
                    "subscriptions.email.open_tracking",
                    "subscriptions.email.open_tracking.can_receive",
                    "subscriptions.email.open_tracking.consent",
                    "subscriptions.email.open_tracking.consent_timestamp",
                    "subscriptions.email.open_tracking.created_timestamp",
                    "subscriptions.email.open_tracking.last_updated",
                    "subscriptions.email.open_tracking.metadata",
                    "subscriptions.email.open_tracking.valid_until",
                    "subscriptions.mobile_push",
                    "subscriptions.mobile_push.marketing",
                    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
                    "subscriptions.mobile_push.marketing.consent",
                    "subscriptions.mobile_push.marketing.consent_timestamp",
                    "subscriptions.sms",
                    "subscriptions.sms.marketing",
                    "subscriptions.sms.marketing.can_receive_sms_marketing",
                    "subscriptions.sms.marketing.consent",
                    "subscriptions.sms.marketing.consent_timestamp",
                    "subscriptions.sms.marketing.last_updated",
                    "subscriptions.sms.marketing.method",
                    "subscriptions.sms.marketing.method_detail",
                    "subscriptions.sms.transactional",
                    "subscriptions.sms.transactional.can_receive_sms_transactional",
                    "subscriptions.sms.transactional.consent",
                    "subscriptions.sms.transactional.consent_timestamp",
                    "subscriptions.sms.transactional.last_updated",
                    "subscriptions.sms.transactional.method",
                    "subscriptions.sms.transactional.method_detail",
                    "subscriptions.whatsapp",
                    "subscriptions.whatsapp.conversational",
                    "subscriptions.whatsapp.conversational.can_receive",
                    "subscriptions.whatsapp.conversational.consent",
                    "subscriptions.whatsapp.conversational.consent_timestamp",
                    "subscriptions.whatsapp.conversational.created_timestamp",
                    "subscriptions.whatsapp.conversational.last_updated",
                    "subscriptions.whatsapp.conversational.metadata",
                    "subscriptions.whatsapp.conversational.phone_number",
                    "subscriptions.whatsapp.conversational.valid_until",
                    "subscriptions.whatsapp.marketing",
                    "subscriptions.whatsapp.marketing.can_receive",
                    "subscriptions.whatsapp.marketing.consent",
                    "subscriptions.whatsapp.marketing.consent_timestamp",
                    "subscriptions.whatsapp.marketing.created_timestamp",
                    "subscriptions.whatsapp.marketing.last_updated",
                    "subscriptions.whatsapp.marketing.metadata",
                    "subscriptions.whatsapp.marketing.phone_number",
                    "subscriptions.whatsapp.marketing.valid_until",
                    "subscriptions.whatsapp.transactional",
                    "subscriptions.whatsapp.transactional.can_receive",
                    "subscriptions.whatsapp.transactional.consent",
                    "subscriptions.whatsapp.transactional.consent_timestamp",
                    "subscriptions.whatsapp.transactional.created_timestamp",
                    "subscriptions.whatsapp.transactional.last_updated",
                    "subscriptions.whatsapp.transactional.metadata",
                    "subscriptions.whatsapp.transactional.phone_number",
                    "subscriptions.whatsapp.transactional.valid_until",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetListMemberResponseCollection | _D]:
        """Iterate every page of `/api/lists/{id}/profiles`, calling `get_profiles_for_list`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profiles_for_list(
                id=id,
                additional_fields_profile=additional_fields_profile,
                fields_profile=fields_profile,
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

    async def iter_profiles_for_list_items(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        additional_fields_profile: Annotated[
            list[
                Literal[
                    "subscriptions",
                    "predictive_analytics",
                    "hashed_email",
                    "hashed_phone_number",
                ]
            ]
            | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'subscriptions', 'predictive_analytics', 'hashed_email', 'hashed_phone_number'"
            ),
        ] = None,
        fields_profile: Annotated[
            list[
                Literal[
                    "created",
                    "email",
                    "external_id",
                    "first_name",
                    "hashed_email",
                    "hashed_phone_number",
                    "id",
                    "image",
                    "joined_group_at",
                    "last_event_date",
                    "last_name",
                    "locale",
                    "location",
                    "location.address1",
                    "location.address2",
                    "location.city",
                    "location.country",
                    "location.ip",
                    "location.latitude",
                    "location.longitude",
                    "location.region",
                    "location.timezone",
                    "location.zip",
                    "organization",
                    "phone_number",
                    "predictive_analytics",
                    "predictive_analytics.average_days_between_orders",
                    "predictive_analytics.average_order_value",
                    "predictive_analytics.churn_probability",
                    "predictive_analytics.discount_affinity",
                    "predictive_analytics.discount_affinity.is_control",
                    "predictive_analytics.discount_affinity.predicted_rank",
                    "predictive_analytics.expected_date_of_next_order",
                    "predictive_analytics.historic_clv",
                    "predictive_analytics.historic_number_of_orders",
                    "predictive_analytics.predicted_clv",
                    "predictive_analytics.predicted_number_of_orders",
                    "predictive_analytics.ranked_channel_affinity",
                    "predictive_analytics.total_clv",
                    "properties",
                    "subscriptions",
                    "subscriptions.data_sharing_and_selling",
                    "subscriptions.data_sharing_and_selling.can_receive",
                    "subscriptions.data_sharing_and_selling.consent",
                    "subscriptions.data_sharing_and_selling.consent_timestamp",
                    "subscriptions.data_sharing_and_selling.created_timestamp",
                    "subscriptions.data_sharing_and_selling.last_updated",
                    "subscriptions.data_sharing_and_selling.metadata",
                    "subscriptions.data_sharing_and_selling.valid_until",
                    "subscriptions.email",
                    "subscriptions.email.click_tracking",
                    "subscriptions.email.click_tracking.can_receive",
                    "subscriptions.email.click_tracking.consent",
                    "subscriptions.email.click_tracking.consent_timestamp",
                    "subscriptions.email.click_tracking.created_timestamp",
                    "subscriptions.email.click_tracking.last_updated",
                    "subscriptions.email.click_tracking.metadata",
                    "subscriptions.email.click_tracking.valid_until",
                    "subscriptions.email.marketing",
                    "subscriptions.email.marketing.can_receive_email_marketing",
                    "subscriptions.email.marketing.consent",
                    "subscriptions.email.marketing.consent_timestamp",
                    "subscriptions.email.marketing.custom_method_detail",
                    "subscriptions.email.marketing.double_optin",
                    "subscriptions.email.marketing.last_updated",
                    "subscriptions.email.marketing.list_suppressions",
                    "subscriptions.email.marketing.method",
                    "subscriptions.email.marketing.method_detail",
                    "subscriptions.email.marketing.suppression",
                    "subscriptions.email.open_tracking",
                    "subscriptions.email.open_tracking.can_receive",
                    "subscriptions.email.open_tracking.consent",
                    "subscriptions.email.open_tracking.consent_timestamp",
                    "subscriptions.email.open_tracking.created_timestamp",
                    "subscriptions.email.open_tracking.last_updated",
                    "subscriptions.email.open_tracking.metadata",
                    "subscriptions.email.open_tracking.valid_until",
                    "subscriptions.mobile_push",
                    "subscriptions.mobile_push.marketing",
                    "subscriptions.mobile_push.marketing.can_receive_push_marketing",
                    "subscriptions.mobile_push.marketing.consent",
                    "subscriptions.mobile_push.marketing.consent_timestamp",
                    "subscriptions.sms",
                    "subscriptions.sms.marketing",
                    "subscriptions.sms.marketing.can_receive_sms_marketing",
                    "subscriptions.sms.marketing.consent",
                    "subscriptions.sms.marketing.consent_timestamp",
                    "subscriptions.sms.marketing.last_updated",
                    "subscriptions.sms.marketing.method",
                    "subscriptions.sms.marketing.method_detail",
                    "subscriptions.sms.transactional",
                    "subscriptions.sms.transactional.can_receive_sms_transactional",
                    "subscriptions.sms.transactional.consent",
                    "subscriptions.sms.transactional.consent_timestamp",
                    "subscriptions.sms.transactional.last_updated",
                    "subscriptions.sms.transactional.method",
                    "subscriptions.sms.transactional.method_detail",
                    "subscriptions.whatsapp",
                    "subscriptions.whatsapp.conversational",
                    "subscriptions.whatsapp.conversational.can_receive",
                    "subscriptions.whatsapp.conversational.consent",
                    "subscriptions.whatsapp.conversational.consent_timestamp",
                    "subscriptions.whatsapp.conversational.created_timestamp",
                    "subscriptions.whatsapp.conversational.last_updated",
                    "subscriptions.whatsapp.conversational.metadata",
                    "subscriptions.whatsapp.conversational.phone_number",
                    "subscriptions.whatsapp.conversational.valid_until",
                    "subscriptions.whatsapp.marketing",
                    "subscriptions.whatsapp.marketing.can_receive",
                    "subscriptions.whatsapp.marketing.consent",
                    "subscriptions.whatsapp.marketing.consent_timestamp",
                    "subscriptions.whatsapp.marketing.created_timestamp",
                    "subscriptions.whatsapp.marketing.last_updated",
                    "subscriptions.whatsapp.marketing.metadata",
                    "subscriptions.whatsapp.marketing.phone_number",
                    "subscriptions.whatsapp.marketing.valid_until",
                    "subscriptions.whatsapp.transactional",
                    "subscriptions.whatsapp.transactional.can_receive",
                    "subscriptions.whatsapp.transactional.consent",
                    "subscriptions.whatsapp.transactional.consent_timestamp",
                    "subscriptions.whatsapp.transactional.created_timestamp",
                    "subscriptions.whatsapp.transactional.last_updated",
                    "subscriptions.whatsapp.transactional.metadata",
                    "subscriptions.whatsapp.transactional.phone_number",
                    "subscriptions.whatsapp.transactional.valid_until",
                    "title",
                    "updated",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `email`: `any`, `equals` (string) `phone_number`: `any`, `equals` (string) `push_token`: `any`, `equals` (string) `_kx`: `equals` (string) `joined_group_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["joined_group_at", "-joined_group_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetListMemberResponseCollectionItem | _D]:
        """Iterate every resource of `/api/lists/{id}/profiles`, across pages: the
        items of each page `iter_profiles_for_list` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profiles_for_list`).
        """
        async for page in self.iter_profiles_for_list(
            id=id,
            additional_fields_profile=additional_fields_profile,
            fields_profile=fields_profile,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profiles_for_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}/profiles",
            summary="Get Profiles for List",
            description="Get all profiles within a list with the given list ID.\n\nFilter to request a subset of all profiles. Profiles can be filtered by `email`, `phone_number`, `push_token`, and `joined_group_at` fields. Profiles can be sorted by the following fields, in ascending and descending order: `joined_group_at`",
            scopes=("lists:read", "profiles:read"),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "email": {"operators": ["any", "equals"]},
                "phone_number": {"operators": ["any", "equals"]},
                "push_token": {"operators": ["any", "equals"]},
                "_kx": {"operators": ["equals"]},
                "joined_group_at": {
                    "operators": [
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

    get_list_profiles = _deprecated_alias("get_list_profiles", "get_profiles_for_list")

    async def get_tag_ids_for_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetListTagsRelationshipsResponseCollection | _D:
        """Get Tag IDs for List.

        Return all tags associated with the given list ID.

        Scopes: `lists:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/lists/{_path_segment(id)}/relationships/tags"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetListTagsRelationshipsResponseCollection | _D",
            _to_response(
                GetListTagsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tag_ids_for_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}/relationships/tags",
            summary="Get Tag IDs for List",
            description="Return all tags associated with the given list ID.",
            scopes=("lists:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_list_relationships_tags = _deprecated_alias(
        "get_list_relationships_tags", "get_tag_ids_for_list"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tags_for_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        *,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags for List.

        Return all tags associated with the given list ID.

        Scopes: `lists:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/lists/{_path_segment(id)}/tags"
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
        get_tags_for_list,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/lists/{id}/tags",
            summary="Get Tags for List",
            description="Return all tags associated with the given list ID.",
            scopes=("lists:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_list_tags = _deprecated_alias("get_list_tags", "get_tags_for_list")

    async def remove_profiles_from_list(
        self,
        id: str,
        body: ListMembersDeleteQuery | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Profiles from List.

        Remove a profile from a list with the given list ID.

        Scopes: `lists:write`, `profiles:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/lists/{_path_segment(id)}/relationships/profiles"
        payload = _build_body(
            ListMembersDeleteQuery,
            body,
            resource_type="profile",
            ids=ids,
            required=True,
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_profiles_from_list,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/lists/{id}/relationships/profiles",
            summary="Remove Profiles from List",
            description="Remove a profile from a list with the given list ID.\n\nThe provided profile will no longer receive marketing from this particular list once removed.\n\nRemoving a profile from a list will not impact the profile's consent status or subscription status in general. To update a profile's subscription status, please use the Unsubscribe Profiles endpoint.\n\nThis endpoint accepts a maximum of 1000 profiles per call.",
            scopes=("lists:write", "profiles:write"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    delete_list_relationships = _deprecated_alias(
        "delete_list_relationships", "remove_profiles_from_list"
    )
    delete_list_relationships_profiles = _deprecated_alias(
        "delete_list_relationships_profiles", "remove_profiles_from_list"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_list(
        self,
        id: Annotated[
            str,
            Field(
                description="Primary key that uniquely identifies this list. Generated by Klaviyo."
            ),
        ],
        body: ListPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateListAttributes
        | ListPartialUpdateQueryAttributes
        | None = None,
        fields_list: Annotated[
            list[_ListFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchListPartialUpdateResponse | _D | None:
        """Update List.

        Update the name of a list with the given list ID.

        Scopes: `lists:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/lists/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_list is not None:
            params["fields[list]"] = ",".join(str(_x) for _x in fields_list)
        payload = _build_body(
            ListPartialUpdateQuery,
            body,
            resource_type="list",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchListPartialUpdateResponse | _D | None",
            _to_response(
                PatchListPartialUpdateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_list,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/lists/{id}",
            summary="Update List",
            description="Update the name of a list with the given list ID.",
            scopes=("lists:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
