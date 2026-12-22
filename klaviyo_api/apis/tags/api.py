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
    GetTagCampaignRelationshipsResponseCollection,
    GetTagFlowRelationshipsResponseCollection,
    GetTagGroupRelationshipResponse,
    GetTagGroupResponse,
    GetTagGroupResponseCollection,
    GetTagGroupTagsRelationshipsResponseCollection,
    GetTagListRelationshipsResponseCollection,
    GetTagResponse,
    GetTagResponseCollection,
    GetTagSegmentRelationshipsResponseCollection,
    PostTagGroupResponse,
    PostTagResponse,
    TagCampaignOp,
    TagCreateQuery,
    TagCreateQueryAttributes,
    TagFlowOp,
    TagGroupCreateQuery,
    TagGroupCreateQueryAttributes,
    TagGroupResponseResource,
    TagGroupUpdateQuery,
    TagGroupUpdateQueryAttributes,
    TagListOp,
    TagResponseResource,
    TagSegmentOp,
    TagUpdateQuery,
    TagUpdateQueryAttributes,
)

from .params import (
    CreateTagAttributes,
    CreateTagGroupAttributes,
    CreateTagRelationships,
    UpdateTagAttributes,
    UpdateTagGroupAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_TagFields = Literal["id", "name"]
_TagGroupFields = Literal["default", "exclusive", "id", "name"]


class AsyncTags(Generic[_D]):
    """Klaviyo Tags endpoints. Accessed as `client.Tags` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_tag(
        self,
        body: TagCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTagAttributes | TagCreateQueryAttributes | None = None,
        relationships: CreateTagRelationships | None = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTagResponse | _D | None:
        """Create Tag.

        Create a tag. An account cannot have more than **500** unique tags.

        Scopes: `tags:read`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/tags"
        params: dict[str, Any] = {}
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        payload = _build_body(
            TagCreateQuery,
            body,
            resource_type="tag",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"tag-group": ("tag-group", "tag-group", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTagResponse | _D | None",
            _to_response(
                PostTagResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_tag,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/tags",
            summary="Create Tag",
            description="Create a tag. An account cannot have more than **500** unique tags.\n\nA tag belongs to a single tag group. If `relationships.tag-group.data.id` is not specified, the tag is added to the account's default tag group.",
            scopes=("tags:read", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_tag_group(
        self,
        body: TagGroupCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateTagGroupAttributes
        | TagGroupCreateQueryAttributes
        | None = None,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTagGroupResponse | _D | None:
        """Create Tag Group.

        Create a tag group. An account cannot have more than **50** unique tag groups.

        Scopes: `tags:read`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/tag-groups"
        params: dict[str, Any] = {}
        if fields_tag_group is not None:
            params["fields[tag-group]"] = ",".join(str(_x) for _x in fields_tag_group)
        payload = _build_body(
            TagGroupCreateQuery,
            body,
            resource_type="tag-group",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTagGroupResponse | _D | None",
            _to_response(
                PostTagGroupResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_tag_group,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/tag-groups",
            summary="Create Tag Group",
            description="Create a tag group. An account cannot have more than **50** unique tag groups.\n\nIf `exclusive` is not specified `true` or `false`, the tag group defaults to non-exclusive.\n\nIf a tag group is non-exclusive, any given related resource (campaign, flow, etc.) can be linked to multiple tags from that tag group. If a tag group is exclusive, any given related resource can only be linked to one tag from that tag group.",
            scopes=("tags:read", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Tag.

        Delete the tag with the given tag ID. Any associations between the tag and other resources will also be removed.

        Scopes: `tags:read`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_tag,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/tags/{id}",
            summary="Delete Tag",
            description="Delete the tag with the given tag ID. Any associations between the tag and other resources will also be removed.",
            scopes=("tags:read", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_tag_group(
        self,
        id: Annotated[str, Field(description="The Tag Group ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Tag Group.

        Delete the tag group with the given tag group ID.

        Scopes: `tags:read`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tag-groups/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_tag_group,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/tag-groups/{id}",
            summary="Delete Tag Group",
            description="Delete the tag group with the given tag group ID.\n\nAny tags inside that tag group, and any associations between those tags and other resources, will also be removed. The default tag group cannot be deleted.",
            scopes=("tags:read", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def get_campaign_ids_for_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTagCampaignRelationshipsResponseCollection | _D:
        """Get Campaign IDs for Tag.

        Returns the IDs of all campaigns associated with the given tag.

        Scopes: `campaigns:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/campaigns"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTagCampaignRelationshipsResponseCollection | _D",
            _to_response(
                GetTagCampaignRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_campaign_ids_for_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}/relationships/campaigns",
            summary="Get Campaign IDs for Tag",
            description="Returns the IDs of all campaigns associated with the given tag.",
            scopes=("campaigns:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_relationships_campaigns = _deprecated_alias(
        "get_tag_relationships_campaigns", "get_campaign_ids_for_tag"
    )

    async def get_flow_ids_for_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTagFlowRelationshipsResponseCollection | _D:
        """Get Flow IDs for Tag.

        Returns the IDs of all flows associated with the given tag.

        Scopes: `flows:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/flows"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTagFlowRelationshipsResponseCollection | _D",
            _to_response(
                GetTagFlowRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_flow_ids_for_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}/relationships/flows",
            summary="Get Flow IDs for Tag",
            description="Returns the IDs of all flows associated with the given tag.",
            scopes=("flows:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_relationships_flows = _deprecated_alias(
        "get_tag_relationships_flows", "get_flow_ids_for_tag"
    )

    async def get_list_ids_for_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTagListRelationshipsResponseCollection | _D:
        """Get List IDs for Tag.

        Returns the IDs of all lists associated with the given tag.

        Scopes: `lists:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/lists"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTagListRelationshipsResponseCollection | _D",
            _to_response(
                GetTagListRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_list_ids_for_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}/relationships/lists",
            summary="Get List IDs for Tag",
            description="Returns the IDs of all lists associated with the given tag.",
            scopes=("lists:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_relationships_lists = _deprecated_alias(
        "get_tag_relationships_lists", "get_list_ids_for_tag"
    )

    async def get_segment_ids_for_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTagSegmentRelationshipsResponseCollection | _D:
        """Get Segment IDs for Tag.

        Returns the IDs of all segments associated with the given tag.

        Scopes: `segments:read`, `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/segments"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTagSegmentRelationshipsResponseCollection | _D",
            _to_response(
                GetTagSegmentRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_segment_ids_for_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}/relationships/segments",
            summary="Get Segment IDs for Tag",
            description="Returns the IDs of all segments associated with the given tag.",
            scopes=("segments:read", "tags:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_relationships_segments = _deprecated_alias(
        "get_tag_relationships_segments", "get_segment_ids_for_tag"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["tag-group"]] | None,
            Field(description="Include related tag-group."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponse | _D:
        """Get Tag.

        Retrieve the tag with the given tag ID.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_tag_group is not None:
            params["fields[tag-group]"] = ",".join(str(_x) for _x in fields_tag_group)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagResponse | _D",
            _to_response(
                GetTagResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}",
            summary="Get Tag",
            description="Retrieve the tag with the given tag ID.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tag_group(
        self,
        id: Annotated[str, Field(description="The Tag Group ID")],
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagGroupResponse | _D | None:
        """Get Tag Group.

        Retrieve the tag group with the given tag group ID.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tag-groups/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_tag_group is not None:
            params["fields[tag-group]"] = ",".join(str(_x) for _x in fields_tag_group)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagGroupResponse | _D | None",
            _to_response(
                GetTagGroupResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_tag_group,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tag-groups/{id}",
            summary="Get Tag Group",
            description="Retrieve the tag group with the given tag group ID.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tag_group_for_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagGroupResponse | _D | None:
        """Get Tag Group for Tag.

        Returns the tag group resource for a given tag ID.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}/tag-group"
        params: dict[str, Any] = {}
        if fields_tag_group is not None:
            params["fields[tag-group]"] = ",".join(str(_x) for _x in fields_tag_group)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTagGroupResponse | _D | None",
            _to_response(
                GetTagGroupResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_tag_group_for_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}/tag-group",
            summary="Get Tag Group for Tag",
            description="Returns the tag group resource for a given tag ID.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_tag_group = _deprecated_alias("get_tag_tag_group", "get_tag_group_for_tag")
    get_group_for_tag = _deprecated_alias("get_group_for_tag", "get_tag_group_for_tag")

    async def get_tag_group_id_for_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTagGroupRelationshipResponse | _D | None:
        """Get Tag Group ID for Tag.

        Returns the id of the tag group related to the given tag.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/tag-group"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTagGroupRelationshipResponse | _D | None",
            _to_response(
                GetTagGroupRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_tag_group_id_for_tag,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags/{id}/relationships/tag-group",
            summary="Get Tag Group ID for Tag",
            description="Returns the id of the tag group related to the given tag.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_relationships_tag_group = _deprecated_alias(
        "get_tag_relationships_tag_group", "get_tag_group_id_for_tag"
    )
    get_group_id_for_tag = _deprecated_alias(
        "get_group_id_for_tag", "get_tag_group_id_for_tag"
    )
    get_tag_relationships_group = _deprecated_alias(
        "get_tag_relationships_group", "get_tag_group_id_for_tag"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tag_groups(
        self,
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `exclusive`: `equals` (boolean) `default`: `equals` (boolean)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 25.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id", "name", "-name"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagGroupResponseCollection | _D:
        """Get Tag Groups.

        List all tag groups in an account. Every account has one default tag group.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/tag-groups"
        params: dict[str, Any] = {}
        if fields_tag_group is not None:
            params["fields[tag-group]"] = ",".join(str(_x) for _x in fields_tag_group)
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
            "GetTagGroupResponseCollection | _D",
            _to_response(
                GetTagGroupResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_tag_groups(
        self,
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `exclusive`: `equals` (boolean) `default`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 25.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id", "name", "-name"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTagGroupResponseCollection | _D]:
        """Iterate every page of `/api/tag-groups`, calling `get_tag_groups`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_tag_groups(
                fields_tag_group=fields_tag_group,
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

    async def iter_tag_groups_items(
        self,
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string) `exclusive`: `equals` (boolean) `default`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 25. Min: 1. Max: 25.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id", "name", "-name"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[TagGroupResponseResource | _D]:
        """Iterate every resource of `/api/tag-groups`, across pages: the
        items of each page `iter_tag_groups` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_tag_groups`).
        """
        async for page in self.iter_tag_groups(
            fields_tag_group=fields_tag_group,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_tag_groups,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tag-groups",
            summary="Get Tag Groups",
            description="List all tag groups in an account. Every account has one default tag group.\n\nTag groups can be filtered by `name`, `exclusive`, and `default`, and sorted by `name` or `id` in ascending or descending order.\n\nReturns a maximum of 25 tag groups per request, which can be paginated with cursor-based pagination.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "name": {
                    "operators": ["contains", "ends-with", "equals", "starts-with"]
                },
                "exclusive": {"operators": ["equals"], "type": "bool"},
                "default": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    async def get_tag_ids_for_tag_group(
        self,
        id: Annotated[str, Field(description="The Tag Group ID")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTagGroupTagsRelationshipsResponseCollection | _D:
        """Get Tag IDs for Tag Group.

        Returns the tag IDs of all tags inside the given tag group.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tag-groups/{_path_segment(id)}/relationships/tags"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTagGroupTagsRelationshipsResponseCollection | _D",
            _to_response(
                GetTagGroupTagsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tag_ids_for_tag_group,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tag-groups/{id}/relationships/tags",
            summary="Get Tag IDs for Tag Group",
            description="Returns the tag IDs of all tags inside the given tag group.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_group_relationships_tags = _deprecated_alias(
        "get_tag_group_relationships_tags", "get_tag_ids_for_tag_group"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tags(
        self,
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["tag-group"]] | None,
            Field(description="Include related tag-group."),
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
            Literal["id", "-id", "name", "-name"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags.

        List all tags in an account.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/tags"
        params: dict[str, Any] = {}
        if fields_tag_group is not None:
            params["fields[tag-group]"] = ",".join(str(_x) for _x in fields_tag_group)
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
            "GetTagResponseCollection | _D",
            _to_response(
                GetTagResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_tags(
        self,
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["tag-group"]] | None,
            Field(description="Include related tag-group."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id", "name", "-name"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTagResponseCollection | _D]:
        """Iterate every page of `/api/tags`, calling `get_tags`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_tags(
                fields_tag_group=fields_tag_group,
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

    async def iter_tags_items(
        self,
        *,
        fields_tag_group: Annotated[
            list[_TagGroupFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains`, `ends-with`, `equals`, `starts-with` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["tag-group"]] | None,
            Field(description="Include related tag-group."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 50.")
        ] = None,
        sort: Annotated[
            Literal["id", "-id", "name", "-name"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[TagResponseResource | _D]:
        """Iterate every resource of `/api/tags`, across pages: the
        items of each page `iter_tags` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_tags`).
        """
        async for page in self.iter_tags(
            fields_tag_group=fields_tag_group,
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
        get_tags,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tags",
            summary="Get Tags",
            description="List all tags in an account.\n\nTags can be filtered by `name`, and sorted by `name` or `id` in ascending or descending order.\n\nReturns a maximum of 50 tags per request, which can be paginated with cursor-based pagination.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "name": {
                    "operators": ["contains", "ends-with", "equals", "starts-with"]
                }
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tags_for_tag_group(
        self,
        id: Annotated[str, Field(description="The Tag Group ID")],
        *,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTagResponseCollection | _D:
        """Get Tags for Tag Group.

        Return the tags for a given tag group ID.

        Scopes: `tags:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/tag-groups/{_path_segment(id)}/tags"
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
        get_tags_for_tag_group,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tag-groups/{id}/tags",
            summary="Get Tags for Tag Group",
            description="Return the tags for a given tag group ID.",
            scopes=("tags:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_tag_group_tags = _deprecated_alias(
        "get_tag_group_tags", "get_tags_for_tag_group"
    )

    async def remove_tag_from_campaigns(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagCampaignOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Tag from Campaigns.

        Remove a tag's association with one or more campaigns.

        Scopes: `campaigns:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/campaigns"
        payload = _build_body(
            TagCampaignOp, body, resource_type="campaign", ids=ids, required=True
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_tag_from_campaigns,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/tags/{id}/relationships/campaigns",
            summary="Remove Tag from Campaigns",
            description="Remove a tag's association with one or more campaigns.\n\n\nUse the request body to pass in the ID(s) of the campaign(s) whose association with the tag will be removed.",
            scopes=("campaigns:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_tag_relationships_campaigns = _deprecated_alias(
        "delete_tag_relationships_campaigns", "remove_tag_from_campaigns"
    )
    remove_campaigns_from_tag = _deprecated_alias(
        "remove_campaigns_from_tag", "remove_tag_from_campaigns"
    )

    async def remove_tag_from_flows(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagFlowOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Tag from Flows.

        Remove a tag's association with one or more flows.

        Scopes: `flows:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/flows"
        payload = _build_body(
            TagFlowOp, body, resource_type="flow", ids=ids, required=True
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_tag_from_flows,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/tags/{id}/relationships/flows",
            summary="Remove Tag from Flows",
            description="Remove a tag's association with one or more flows.\n\n\nUse the request body to pass in the ID(s) of the flows(s) whose association with the tag will be removed.",
            scopes=("flows:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_tag_relationships_flows = _deprecated_alias(
        "delete_tag_relationships_flows", "remove_tag_from_flows"
    )
    remove_flows_from_tag = _deprecated_alias(
        "remove_flows_from_tag", "remove_tag_from_flows"
    )

    async def remove_tag_from_lists(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagListOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Tag from Lists.

        Remove a tag's association with one or more lists.

        Scopes: `lists:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/lists"
        payload = _build_body(
            TagListOp, body, resource_type="list", ids=ids, required=True
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_tag_from_lists,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/tags/{id}/relationships/lists",
            summary="Remove Tag from Lists",
            description="Remove a tag's association with one or more lists.\n\n\nUse the request body to pass in the ID(s) of the list(s) whose association with the tag will be removed.",
            scopes=("lists:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_tag_relationships_lists = _deprecated_alias(
        "delete_tag_relationships_lists", "remove_tag_from_lists"
    )
    remove_lists_from_tag = _deprecated_alias(
        "remove_lists_from_tag", "remove_tag_from_lists"
    )

    async def remove_tag_from_segments(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagSegmentOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Tag from Segments.

        Remove a tag's association with one or more segments.

        Scopes: `segments:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/segments"
        payload = _build_body(
            TagSegmentOp, body, resource_type="segment", ids=ids, required=True
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_tag_from_segments,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/tags/{id}/relationships/segments",
            summary="Remove Tag from Segments",
            description="Remove a tag's association with one or more segments.\n\n\nUse the request body to pass in the ID(s) of the segments(s) whose association with the tag will be removed.",
            scopes=("segments:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_tag_relationships_segments = _deprecated_alias(
        "delete_tag_relationships_segments", "remove_tag_from_segments"
    )
    remove_segments_from_tag = _deprecated_alias(
        "remove_segments_from_tag", "remove_tag_from_segments"
    )

    async def tag_campaigns(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagCampaignOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Tag Campaigns.

        Associate a tag with one or more campaigns. Any campaign cannot be associated with more than **100** tags.

        Scopes: `campaigns:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/campaigns"
        payload = _build_body(
            TagCampaignOp, body, resource_type="campaign", ids=ids, required=True
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        tag_campaigns,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/tags/{id}/relationships/campaigns",
            summary="Tag Campaigns",
            description="Associate a tag with one or more campaigns. Any campaign cannot be associated with more than **100** tags.\n\n\nUse the request body to pass in the ID(s) of the campaign(s) that will be associated with the tag.",
            scopes=("campaigns:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_tag_relationships_campaign = _deprecated_alias(
        "create_tag_relationships_campaign", "tag_campaigns"
    )
    add_campaigns_to_tag = _deprecated_alias("add_campaigns_to_tag", "tag_campaigns")
    create_tag_relationships_campaigns = _deprecated_alias(
        "create_tag_relationships_campaigns", "tag_campaigns"
    )

    async def tag_flows(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagFlowOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Tag Flows.

        Associate a tag with one or more flows. Any flow cannot be associated with more than **100** tags.

        Scopes: `flows:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/flows"
        payload = _build_body(
            TagFlowOp, body, resource_type="flow", ids=ids, required=True
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        tag_flows,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/tags/{id}/relationships/flows",
            summary="Tag Flows",
            description="Associate a tag with one or more flows. Any flow cannot be associated with more than **100** tags.\n\n\nUse the request body to pass in the ID(s) of the flow(s) that will be associated with the tag.",
            scopes=("flows:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_tag_relationships_flow = _deprecated_alias(
        "create_tag_relationships_flow", "tag_flows"
    )
    add_flows_to_tag = _deprecated_alias("add_flows_to_tag", "tag_flows")
    create_tag_relationships_flows = _deprecated_alias(
        "create_tag_relationships_flows", "tag_flows"
    )

    async def tag_lists(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagListOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Tag Lists.

        Associate a tag with one or more lists. Any list cannot be associated with more than **100** tags.

        Scopes: `lists:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/lists"
        payload = _build_body(
            TagListOp, body, resource_type="list", ids=ids, required=True
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        tag_lists,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/tags/{id}/relationships/lists",
            summary="Tag Lists",
            description="Associate a tag with one or more lists. Any list cannot be associated with more than **100** tags.\n\n\nUse the request body to pass in the ID(s) of the lists(s) that will be associated with the tag.",
            scopes=("lists:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_tag_relationships_list = _deprecated_alias(
        "create_tag_relationships_list", "tag_lists"
    )
    add_lists_to_tag = _deprecated_alias("add_lists_to_tag", "tag_lists")
    create_tag_relationships_lists = _deprecated_alias(
        "create_tag_relationships_lists", "tag_lists"
    )

    async def tag_segments(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagSegmentOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Tag Segments.

        Associate a tag with one or more segments. Any segment cannot be associated with more than **100** tags.

        Scopes: `segments:write`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/tags/{_path_segment(id)}/relationships/segments"
        payload = _build_body(
            TagSegmentOp, body, resource_type="segment", ids=ids, required=True
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        tag_segments,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/tags/{id}/relationships/segments",
            summary="Tag Segments",
            description="Associate a tag with one or more segments. Any segment cannot be associated with more than **100** tags.\n\n\nUse the request body to pass in the ID(s) of the segments(s) that will be associated with the tag.",
            scopes=("segments:write", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_tag_relationships_segment = _deprecated_alias(
        "create_tag_relationships_segment", "tag_segments"
    )
    add_segments_to_tag = _deprecated_alias("add_segments_to_tag", "tag_segments")
    create_tag_relationships_segments = _deprecated_alias(
        "create_tag_relationships_segments", "tag_segments"
    )

    async def update_tag(
        self,
        id: Annotated[str, Field(description="The Tag ID")],
        body: TagUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateTagAttributes | TagUpdateQueryAttributes | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Tag.

        Update the tag with the given tag ID.

        Scopes: `tags:read`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/tags/{_path_segment(id)}"
        payload = _build_body(
            TagUpdateQuery,
            body,
            resource_type="tag",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_tag,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/tags/{id}",
            summary="Update Tag",
            description="Update the tag with the given tag ID.\n\nOnly a tag's `name` can be changed. A tag cannot be moved from one tag group to another.",
            scopes=("tags:read", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def update_tag_group(
        self,
        id: Annotated[str, Field(description="The Tag Group ID")],
        body: TagGroupUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateTagGroupAttributes
        | TagGroupUpdateQueryAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Tag Group.

        Update the tag group with the given tag group ID.

        Scopes: `tags:read`, `tags:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/tag-groups/{_path_segment(id)}"
        payload = _build_body(
            TagGroupUpdateQuery,
            body,
            resource_type="tag-group",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_tag_group,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/tag-groups/{id}",
            summary="Update Tag Group",
            description="Update the tag group with the given tag group ID.\n\nOnly a tag group's `name` can be changed. A tag group's `exclusive` or `default` value cannot be changed.",
            scopes=("tags:read", "tags:write"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
