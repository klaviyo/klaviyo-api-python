# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    GetWebFeedResponse,
    GetWebFeedResponseCollection,
    PatchWebFeedResponse,
    PostWebFeedResponse,
    WebFeedCreateQuery,
    WebFeedCreateQueryAttributes,
    WebFeedPartialUpdateQuery,
    WebFeedPartialUpdateQueryAttributes,
    WebFeedResponseResource,
)

from .params import (
    CreateWebFeedAttributes,
    UpdateWebFeedAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_WebFeedFields = Literal[
    "content_type",
    "created",
    "id",
    "name",
    "request_method",
    "status",
    "updated",
    "url",
]


class AsyncWebFeeds(Generic[_D]):
    """Klaviyo WebFeeds endpoints. Accessed as `client.WebFeeds` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_web_feed(
        self,
        body: WebFeedCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateWebFeedAttributes
        | WebFeedCreateQueryAttributes
        | None = None,
        fields_web_feed: Annotated[
            list[_WebFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostWebFeedResponse | _D | None:
        """Create Web Feed.

        Create a web feed.

        Scopes: `web-feeds:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/web-feeds"
        params: dict[str, Any] = {}
        if fields_web_feed is not None:
            params["fields[web-feed]"] = ",".join(str(_x) for _x in fields_web_feed)
        payload = _build_body(
            WebFeedCreateQuery,
            body,
            resource_type="web-feed",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostWebFeedResponse | _D | None",
            _to_response(
                PostWebFeedResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_web_feed,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/web-feeds",
            summary="Create Web Feed",
            description="Create a web feed.",
            scopes=("web-feeds:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    async def delete_web_feed(
        self,
        id: Annotated[str, Field(description="The ID of the web feed")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Web Feed.

        Delete the web feed with the given ID.

        Scopes: `web-feeds:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/web-feeds/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_web_feed,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/web-feeds/{id}",
            summary="Delete Web Feed",
            description="Delete the web feed with the given ID.",
            scopes=("web-feeds:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_web_feed(
        self,
        id: Annotated[str, Field(description="The ID of the web feed")],
        *,
        fields_web_feed: Annotated[
            list[_WebFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetWebFeedResponse | _D:
        """Get Web Feed.

        Get the web feed with the given ID.

        Scopes: `web-feeds:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/web-feeds/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_web_feed is not None:
            params["fields[web-feed]"] = ",".join(str(_x) for _x in fields_web_feed)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetWebFeedResponse | _D",
            _to_response(
                GetWebFeedResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_web_feed,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/web-feeds/{id}",
            summary="Get Web Feed",
            description="Get the web feed with the given ID.",
            scopes=("web-feeds:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_web_feeds(
        self,
        *,
        fields_web_feed: Annotated[
            list[_WebFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `contains`, `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 5. Min: 1. Max: 20.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created", "name", "-name", "updated", "-updated"]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetWebFeedResponseCollection | _D:
        """Get Web Feeds.

        Get all web feeds for an account.

        Scopes: `web-feeds:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = "/api/web-feeds"
        params: dict[str, Any] = {}
        if fields_web_feed is not None:
            params["fields[web-feed]"] = ",".join(str(_x) for _x in fields_web_feed)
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
            "GetWebFeedResponseCollection | _D",
            _to_response(
                GetWebFeedResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_web_feeds(
        self,
        *,
        fields_web_feed: Annotated[
            list[_WebFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `contains`, `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 5. Min: 1. Max: 20.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created", "name", "-name", "updated", "-updated"]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetWebFeedResponseCollection | _D]:
        """Iterate every page of `/api/web-feeds`, calling `get_web_feeds`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_web_feeds(
                fields_web_feed=fields_web_feed,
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

    async def iter_web_feeds_items(
        self,
        *,
        fields_web_feed: Annotated[
            list[_WebFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `any`, `contains`, `equals` (string) `created`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `updated`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 5. Min: 1. Max: 20.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created", "name", "-name", "updated", "-updated"]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[WebFeedResponseResource | _D]:
        """Iterate every resource of `/api/web-feeds`, across pages: the
        items of each page `iter_web_feeds` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_web_feeds`).
        """
        async for page in self.iter_web_feeds(
            fields_web_feed=fields_web_feed,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_web_feeds,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/web-feeds",
            summary="Get Web Feeds",
            description="Get all web feeds for an account.",
            scopes=("web-feeds:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
            filter_schema={
                "name": {"operators": ["any", "contains", "equals"]},
                "created": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "updated": {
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

    @requires_dict_responses_for_sparse_fields
    async def update_web_feed(
        self,
        id: Annotated[str, Field(description="The ID of the web feed")],
        body: WebFeedPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateWebFeedAttributes
        | WebFeedPartialUpdateQueryAttributes
        | None = None,
        fields_web_feed: Annotated[
            list[_WebFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchWebFeedResponse | _D | None:
        """Update Web Feed.

        Update the web feed with the given ID.

        Scopes: `web-feeds:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/web-feeds/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_web_feed is not None:
            params["fields[web-feed]"] = ",".join(str(_x) for _x in fields_web_feed)
        payload = _build_body(
            WebFeedPartialUpdateQuery,
            body,
            resource_type="web-feed",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchWebFeedResponse | _D | None",
            _to_response(
                PatchWebFeedResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_web_feed,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/web-feeds/{id}",
            summary="Update Web Feed",
            description="Update the web feed with the given ID.",
            scopes=("web-feeds:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
