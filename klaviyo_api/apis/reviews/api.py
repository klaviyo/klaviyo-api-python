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
    GetReviewResponseDTO,
    GetReviewResponseDTOCollection,
    PatchReviewResponseDTO,
    ReviewPatchQuery,
    ReviewPatchQueryAttributes,
    ReviewResponseDTOObjectResource,
)

from .params import (
    UpdateReviewAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_EventFields = Literal["datetime", "event_properties", "id", "timestamp", "uuid"]
_ReviewFields = Literal[
    "author",
    "content",
    "created",
    "email",
    "id",
    "images",
    "product",
    "product.external_id",
    "product.image_url",
    "product.name",
    "product.url",
    "public_reply",
    "public_reply.author",
    "public_reply.content",
    "public_reply.updated",
    "rating",
    "review_type",
    "smart_quote",
    "status",
    "status.rejection_reason",
    "status.rejection_reason.reason",
    "status.rejection_reason.status_explanation",
    "status.value",
    "title",
    "updated",
    "verified",
]


class AsyncReviews(Generic[_D]):
    """Klaviyo Reviews endpoints. Accessed as `client.Reviews` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_review(
        self,
        id: Annotated[str, Field(description="The ID of the review")],
        *,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_review: Annotated[
            list[_ReviewFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["events"]] | None, Field(description="Include related events.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetReviewResponseDTO | _D:
        """Get Review.

        Get the review with the given ID.

        Scopes: `reviews:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/reviews/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_event is not None:
            params["fields[event]"] = ",".join(str(_x) for _x in fields_event)
        if fields_review is not None:
            params["fields[review]"] = ",".join(str(_x) for _x in fields_review)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetReviewResponseDTO | _D",
            _to_response(
                GetReviewResponseDTO, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_review,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/reviews/{id}",
            summary="Get Review",
            description="Get the review with the given ID.",
            scopes=("reviews:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_reviews(
        self,
        *,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_review: Annotated[
            list[_ReviewFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-or-equal` (date-time) `rating`: `any`, `equals`, `greater-or-equal`, `less-or-equal` (integer) `id`: `any`, `equals` (string) `item.id`: `any`, `equals` (string) `content`: `contains` (string) `status`: `equals` (allowed values: `'published'`, `'unpublished'`, `'rejected'`, `'featured'`, `'pending'`, `'all'`) `review_type`: `equals` (allowed values: `'question'`, `'review'`, `'rating'`, `'store'`) `verified`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["events"]] | None, Field(description="Include related events.")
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
            Literal["created", "-created", "rating", "-rating", "updated", "-updated"]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetReviewResponseDTOCollection | _D:
        """Get Reviews.

        Get all reviews.

        Scopes: `reviews:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/reviews"
        params: dict[str, Any] = {}
        if fields_event is not None:
            params["fields[event]"] = ",".join(str(_x) for _x in fields_event)
        if fields_review is not None:
            params["fields[review]"] = ",".join(str(_x) for _x in fields_review)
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
            "GetReviewResponseDTOCollection | _D",
            _to_response(
                GetReviewResponseDTOCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_reviews(
        self,
        *,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_review: Annotated[
            list[_ReviewFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-or-equal` (date-time) `rating`: `any`, `equals`, `greater-or-equal`, `less-or-equal` (integer) `id`: `any`, `equals` (string) `item.id`: `any`, `equals` (string) `content`: `contains` (string) `status`: `equals` (allowed values: `'published'`, `'unpublished'`, `'rejected'`, `'featured'`, `'pending'`, `'all'`) `review_type`: `equals` (allowed values: `'question'`, `'review'`, `'rating'`, `'store'`) `verified`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["events"]] | None, Field(description="Include related events.")
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created", "rating", "-rating", "updated", "-updated"]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetReviewResponseDTOCollection | _D]:
        """Iterate every page of `/api/reviews`, calling `get_reviews`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_reviews(
                fields_event=fields_event,
                fields_review=fields_review,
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

    async def iter_reviews_items(
        self,
        *,
        fields_event: Annotated[
            list[_EventFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_review: Annotated[
            list[_ReviewFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `created`: `greater-or-equal`, `less-or-equal` (date-time) `rating`: `any`, `equals`, `greater-or-equal`, `less-or-equal` (integer) `id`: `any`, `equals` (string) `item.id`: `any`, `equals` (string) `content`: `contains` (string) `status`: `equals` (allowed values: `'published'`, `'unpublished'`, `'rejected'`, `'featured'`, `'pending'`, `'all'`) `review_type`: `equals` (allowed values: `'question'`, `'review'`, `'rating'`, `'store'`) `verified`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["events"]] | None, Field(description="Include related events.")
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created", "rating", "-rating", "updated", "-updated"]
            | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ReviewResponseDTOObjectResource | _D]:
        """Iterate every resource of `/api/reviews`, across pages: the
        items of each page `iter_reviews` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_reviews`).
        """
        async for page in self.iter_reviews(
            fields_event=fields_event,
            fields_review=fields_review,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_reviews,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/reviews",
            summary="Get Reviews",
            description="Get all reviews.",
            scopes=("reviews:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "created": {
                    "operators": ["greater-or-equal", "less-or-equal"],
                    "type": "datetime",
                },
                "rating": {
                    "operators": ["any", "equals", "greater-or-equal", "less-or-equal"],
                    "type": "int",
                },
                "id": {"operators": ["any", "equals"]},
                "item.id": {"operators": ["any", "equals"]},
                "content": {"operators": ["contains"]},
                "status": {
                    "operators": ["equals"],
                    "enum": [
                        "published",
                        "unpublished",
                        "rejected",
                        "featured",
                        "pending",
                        "all",
                    ],
                },
                "review_type": {
                    "operators": ["equals"],
                    "enum": ["question", "review", "rating", "store"],
                },
                "verified": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_review(
        self,
        id: Annotated[str, Field(description="The id of the review (review ID).")],
        body: ReviewPatchQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateReviewAttributes | ReviewPatchQueryAttributes | None = None,
        fields_review: Annotated[
            list[_ReviewFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchReviewResponseDTO | _D | None:
        """Update Review.

        Update a review.

        Scopes: `reviews:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/reviews/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_review is not None:
            params["fields[review]"] = ",".join(str(_x) for _x in fields_review)
        payload = _build_body(
            ReviewPatchQuery,
            body,
            resource_type="review",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchReviewResponseDTO | _D | None",
            _to_response(
                PatchReviewResponseDTO,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_review,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/reviews/{id}",
            summary="Update Review",
            description="Update a review.",
            scopes=("reviews:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
