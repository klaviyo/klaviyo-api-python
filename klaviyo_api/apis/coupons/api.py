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
    CouponCodeCreateJobCreateQuery,
    CouponCodeCreateJobCreateQueryAttributes,
    CouponCodeCreateJobResponseResource,
    CouponCodeCreateQuery,
    CouponCodeCreateQueryAttributes,
    CouponCodeResourceIdentifier,
    CouponCodeResponseResource,
    CouponCodeUpdateQuery,
    CouponCodeUpdateQueryAttributes,
    CouponCreateQuery,
    CouponCreateQueryAttributes,
    CouponResponseResource,
    CouponUpdateQuery,
    CouponUpdateQueryAttributes,
    GetCouponCodeCouponRelationshipResponse,
    GetCouponCodeCreateJobResponse,
    GetCouponCodeCreateJobResponseCollection,
    GetCouponCodeResponse,
    GetCouponCodeResponseCollection,
    GetCouponCodesRelationshipsResponseCollection,
    GetCouponResponse,
    GetCouponResponseCollection,
    PatchCouponCodeResponse,
    PatchCouponResponse,
    PostCouponCodeCreateJobResponse,
    PostCouponCodeResponse,
    PostCouponResponse,
)

from .params import (
    BulkCreateCouponCodesAttributes,
    CreateCouponAttributes,
    CreateCouponCodeAttributes,
    CreateCouponCodeRelationships,
    UpdateCouponAttributes,
    UpdateCouponCodeAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_CouponCodeBulkCreateJobFields = Literal[
    "completed_at",
    "completed_count",
    "created_at",
    "errors",
    "expires_at",
    "failed_count",
    "id",
    "status",
    "total_count",
]
_CouponCodeFields = Literal["expires_at", "id", "status", "unique_code"]
_CouponFields = Literal[
    "assigner_configuration",
    "assigner_configuration.unused_expired",
    "assigner_configuration.used",
    "description",
    "external_id",
    "id",
    "monitor_configuration",
]


class AsyncCoupons(Generic[_D]):
    """Klaviyo Coupons endpoints. Accessed as `client.Coupons` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def bulk_create_coupon_codes(
        self,
        body: CouponCodeCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkCreateCouponCodesAttributes
        | CouponCodeCreateJobCreateQueryAttributes
        | None = None,
        fields_coupon_code_bulk_create_job: Annotated[
            list[_CouponCodeBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCouponCodeCreateJobResponse | _D | None:
        """Bulk Create Coupon Codes.

        Create a coupon-code-bulk-create-job to bulk create a list of coupon codes.

        Scopes: `coupon-codes:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/coupon-code-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_coupon_code_bulk_create_job is not None:
            params["fields[coupon-code-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_coupon_code_bulk_create_job
            )
        payload = _build_body(
            CouponCodeCreateJobCreateQuery,
            body,
            resource_type="coupon-code-bulk-create-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCouponCodeCreateJobResponse | _D | None",
            _to_response(
                PostCouponCodeCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_create_coupon_codes,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/coupon-code-bulk-create-jobs",
            summary="Bulk Create Coupon Codes",
            description="Create a coupon-code-bulk-create-job to bulk create a list of coupon codes.\n\nMax number of coupon codes per job we allow for is 1000. Max number of jobs queued at once we allow for is 100.",
            scopes=("coupon-codes:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_coupon_code_bulk_create_job = _deprecated_alias(
        "spawn_coupon_code_bulk_create_job", "bulk_create_coupon_codes"
    )
    create_coupon_code_bulk_create_job = _deprecated_alias(
        "create_coupon_code_bulk_create_job", "bulk_create_coupon_codes"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_coupon(
        self,
        body: CouponCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCouponAttributes | CouponCreateQueryAttributes | None = None,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCouponResponse | _D | None:
        """Create Coupon.

        Creates a new coupon.

        Scopes: `coupons:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/coupons"
        params: dict[str, Any] = {}
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        payload = _build_body(
            CouponCreateQuery,
            body,
            resource_type="coupon",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCouponResponse | _D | None",
            _to_response(
                PostCouponResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_coupon,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/coupons",
            summary="Create Coupon",
            description="Creates a new coupon.",
            scopes=("coupons:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_coupon_code(
        self,
        body: CouponCodeCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCouponCodeAttributes
        | CouponCodeCreateQueryAttributes
        | None = None,
        relationships: CreateCouponCodeRelationships | None = None,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCouponCodeResponse | _D | None:
        """Create Coupon Code.

        Synchronously creates a coupon code for the given coupon.

        Scopes: `coupon-codes:write`.
        Rate limit: Burst: 350/s · Steady: 3500/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/coupon-codes"
        params: dict[str, Any] = {}
        if fields_coupon_code is not None:
            params["fields[coupon-code]"] = ",".join(
                str(_x) for _x in fields_coupon_code
            )
        payload = _build_body(
            CouponCodeCreateQuery,
            body,
            resource_type="coupon-code",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"coupon": ("coupon", "coupon", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCouponCodeResponse | _D | None",
            _to_response(
                PostCouponCodeResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_coupon_code,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/coupon-codes",
            summary="Create Coupon Code",
            description="Synchronously creates a coupon code for the given coupon.",
            scopes=("coupon-codes:write",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    async def delete_coupon(
        self,
        id: Annotated[
            str,
            Field(
                description="The internal id of a Coupon is equivalent to its external id stored within an integration."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Coupon.

        Delete the coupon with the given coupon ID.

        Scopes: `coupons:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/coupons/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_coupon,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/coupons/{id}",
            summary="Delete Coupon",
            description="Delete the coupon with the given coupon ID.",
            scopes=("coupons:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_coupon_code(
        self,
        id: Annotated[
            str,
            Field(
                description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Coupon Code.

        Deletes a coupon code specified by the given identifier synchronously. If a profile has been assigned to the coupon code, an exception will be raised

        Scopes: `coupon-codes:write`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/coupon-codes/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_coupon_code,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/coupon-codes/{id}",
            summary="Delete Coupon Code",
            description="Deletes a coupon code specified by the given identifier synchronously. If a profile has been assigned to the coupon code, an exception will be raised",
            scopes=("coupon-codes:write",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_coupon_code_jobs(
        self,
        *,
        fields_coupon_code_bulk_create_job: Annotated[
            list[_CouponCodeBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodeCreateJobResponseCollection | _D:
        """Get Bulk Create Coupon Code Jobs.

        Get all coupon code bulk create jobs.

        Scopes: `coupon-codes:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/coupon-code-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_coupon_code_bulk_create_job is not None:
            params["fields[coupon-code-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_coupon_code_bulk_create_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponCodeCreateJobResponseCollection | _D",
            _to_response(
                GetCouponCodeCreateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_create_coupon_code_jobs(
        self,
        *,
        fields_coupon_code_bulk_create_job: Annotated[
            list[_CouponCodeBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCouponCodeCreateJobResponseCollection | _D]:
        """Iterate every page of `/api/coupon-code-bulk-create-jobs`, calling `get_bulk_create_coupon_code_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_create_coupon_code_jobs(
                fields_coupon_code_bulk_create_job=fields_coupon_code_bulk_create_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_create_coupon_code_jobs_items(
        self,
        *,
        fields_coupon_code_bulk_create_job: Annotated[
            list[_CouponCodeBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CouponCodeCreateJobResponseResource | _D]:
        """Iterate every resource of `/api/coupon-code-bulk-create-jobs`, across pages: the
        items of each page `iter_bulk_create_coupon_code_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_create_coupon_code_jobs`).
        """
        async for page in self.iter_bulk_create_coupon_code_jobs(
            fields_coupon_code_bulk_create_job=fields_coupon_code_bulk_create_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_create_coupon_code_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupon-code-bulk-create-jobs",
            summary="Get Bulk Create Coupon Code Jobs",
            description="Get all coupon code bulk create jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("coupon-codes:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_coupon_code_bulk_create_jobs = _deprecated_alias(
        "get_coupon_code_bulk_create_jobs", "get_bulk_create_coupon_code_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_coupon_codes_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_coupon_code_bulk_create_job: Annotated[
            list[_CouponCodeBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["coupon-codes"]] | None,
            Field(description="Include related coupon-codes."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodeCreateJobResponse | _D:
        """Get Bulk Create Coupon Codes Job.

        Get a coupon code bulk create job with the given job ID.

        Scopes: `coupon-codes:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/coupon-code-bulk-create-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_coupon_code_bulk_create_job is not None:
            params["fields[coupon-code-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_coupon_code_bulk_create_job
            )
        if fields_coupon_code is not None:
            params["fields[coupon-code]"] = ",".join(
                str(_x) for _x in fields_coupon_code
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponCodeCreateJobResponse | _D",
            _to_response(
                GetCouponCodeCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_create_coupon_codes_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupon-code-bulk-create-jobs/{job_id}",
            summary="Get Bulk Create Coupon Codes Job",
            description="Get a coupon code bulk create job with the given job ID.",
            scopes=("coupon-codes:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_coupon_code_bulk_create_job = _deprecated_alias(
        "get_coupon_code_bulk_create_job", "get_bulk_create_coupon_codes_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_coupon(
        self,
        id: Annotated[
            str,
            Field(
                description="The internal id of a Coupon is equivalent to its external id stored within an integration."
            ),
        ],
        *,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponResponse | _D | None:
        """Get Coupon.

        Get a specific coupon with the given coupon ID.

        Scopes: `coupons:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/coupons/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponResponse | _D | None",
            _to_response(
                GetCouponResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_coupon,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupons/{id}",
            summary="Get Coupon",
            description="Get a specific coupon with the given coupon ID.",
            scopes=("coupons:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_coupon_code(
        self,
        id: Annotated[
            str,
            Field(
                description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with."
            ),
        ],
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["coupon"]] | None, Field(description="Include related coupon.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodeResponse | _D:
        """Get Coupon Code.

        Returns a Coupon Code specified by the given identifier.

        Scopes: `coupon-codes:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/coupon-codes/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_coupon_code is not None:
            params["fields[coupon-code]"] = ",".join(
                str(_x) for _x in fields_coupon_code
            )
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponCodeResponse | _D",
            _to_response(
                GetCouponCodeResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_coupon_code,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupon-codes/{id}",
            summary="Get Coupon Code",
            description="Returns a Coupon Code specified by the given identifier.",
            scopes=("coupon-codes:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    async def get_coupon_code_ids_for_coupon(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `profile.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodesRelationshipsResponseCollection | _D:
        """Get Coupon Code IDs for Coupon.

        Gets a list of coupon code relationships associated with the given coupon id

        Scopes: `coupon-codes:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/coupons/{_path_segment(id)}/relationships/coupon-codes"
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponCodesRelationshipsResponseCollection | _D",
            _to_response(
                GetCouponCodesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_coupon_code_ids_for_coupon(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `profile.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCouponCodesRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/coupons/{id}/relationships/coupon-codes`, calling `get_coupon_code_ids_for_coupon`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_coupon_code_ids_for_coupon(
                id=id,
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

    async def iter_coupon_code_ids_for_coupon_items(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `profile.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CouponCodeResourceIdentifier | _D]:
        """Iterate every resource of `/api/coupons/{id}/relationships/coupon-codes`, across pages: the
        items of each page `iter_coupon_code_ids_for_coupon` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_coupon_code_ids_for_coupon`).
        """
        async for page in self.iter_coupon_code_ids_for_coupon(
            id=id, filter=filter, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_coupon_code_ids_for_coupon,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupons/{id}/relationships/coupon-codes",
            summary="Get Coupon Code IDs for Coupon",
            description="Gets a list of coupon code relationships associated with the given coupon id",
            scopes=("coupon-codes:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "expires_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "status": {
                    "operators": ["equals"],
                    "enum": [
                        "UNASSIGNED",
                        "PROCESSING",
                        "ASSIGNED_TO_PROFILE",
                        "VERSION_NOT_ACTIVE",
                        "DELETING",
                        "USED",
                    ],
                },
                "profile.id": {"operators": ["any", "equals"]},
            },
        ),
    )

    get_coupon_code_relationships_coupon = _deprecated_alias(
        "get_coupon_code_relationships_coupon", "get_coupon_code_ids_for_coupon"
    )
    get_code_ids_for_coupon = _deprecated_alias(
        "get_code_ids_for_coupon", "get_coupon_code_ids_for_coupon"
    )
    get_coupon_relationships_codes = _deprecated_alias(
        "get_coupon_relationships_codes", "get_coupon_code_ids_for_coupon"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_coupon_codes(
        self,
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `coupon.id`: `any`, `equals` (string) `profile.id`: `any`, `equals` (string)"
            ),
        ],
        include: Annotated[
            list[Literal["coupon"]] | None, Field(description="Include related coupon.")
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodeResponseCollection | _D:
        """Get Coupon Codes.

        Gets a list of coupon codes associated with a coupon/coupons or a profile/profiles.

        Scopes: `coupon-codes:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/coupon-codes"
        params: dict[str, Any] = {}
        if fields_coupon_code is not None:
            params["fields[coupon-code]"] = ",".join(
                str(_x) for _x in fields_coupon_code
            )
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponCodeResponseCollection | _D",
            _to_response(
                GetCouponCodeResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_coupon_codes(
        self,
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `coupon.id`: `any`, `equals` (string) `profile.id`: `any`, `equals` (string)"
            ),
        ],
        include: Annotated[
            list[Literal["coupon"]] | None, Field(description="Include related coupon.")
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCouponCodeResponseCollection | _D]:
        """Iterate every page of `/api/coupon-codes`, calling `get_coupon_codes`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_coupon_codes(
                fields_coupon_code=fields_coupon_code,
                fields_coupon=fields_coupon,
                filter=filter,
                include=include,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_coupon_codes_items(
        self,
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `coupon.id`: `any`, `equals` (string) `profile.id`: `any`, `equals` (string)"
            ),
        ],
        include: Annotated[
            list[Literal["coupon"]] | None, Field(description="Include related coupon.")
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CouponCodeResponseResource | _D]:
        """Iterate every resource of `/api/coupon-codes`, across pages: the
        items of each page `iter_coupon_codes` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_coupon_codes`).
        """
        async for page in self.iter_coupon_codes(
            fields_coupon_code=fields_coupon_code,
            fields_coupon=fields_coupon,
            filter=filter,
            include=include,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_coupon_codes,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupon-codes",
            summary="Get Coupon Codes",
            description="Gets a list of coupon codes associated with a coupon/coupons or a profile/profiles.\n\nA coupon/coupons or a profile/profiles must be provided as required filter params.",
            scopes=("coupon-codes:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "expires_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "status": {
                    "operators": ["equals"],
                    "enum": [
                        "UNASSIGNED",
                        "PROCESSING",
                        "ASSIGNED_TO_PROFILE",
                        "VERSION_NOT_ACTIVE",
                        "DELETING",
                        "USED",
                    ],
                },
                "coupon.id": {"operators": ["any", "equals"]},
                "profile.id": {"operators": ["any", "equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_coupon_codes_for_coupon(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `profile.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodeResponseCollection | _D:
        """Get Coupon Codes for Coupon.

        Gets a list of coupon codes associated with the given coupon id

        Scopes: `coupon-codes:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/coupons/{_path_segment(id)}/coupon-codes"
        params: dict[str, Any] = {}
        if fields_coupon_code is not None:
            params["fields[coupon-code]"] = ",".join(
                str(_x) for _x in fields_coupon_code
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponCodeResponseCollection | _D",
            _to_response(
                GetCouponCodeResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_coupon_codes_for_coupon(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `profile.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCouponCodeResponseCollection | _D]:
        """Iterate every page of `/api/coupons/{id}/coupon-codes`, calling `get_coupon_codes_for_coupon`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_coupon_codes_for_coupon(
                id=id,
                fields_coupon_code=fields_coupon_code,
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

    async def iter_coupon_codes_for_coupon_items(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `expires_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'UNASSIGNED'`, `'PROCESSING'`, `'ASSIGNED_TO_PROFILE'`, `'VERSION_NOT_ACTIVE'`, `'DELETING'`, `'USED'`) `profile.id`: `any`, `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CouponCodeResponseResource | _D]:
        """Iterate every resource of `/api/coupons/{id}/coupon-codes`, across pages: the
        items of each page `iter_coupon_codes_for_coupon` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_coupon_codes_for_coupon`).
        """
        async for page in self.iter_coupon_codes_for_coupon(
            id=id,
            fields_coupon_code=fields_coupon_code,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_coupon_codes_for_coupon,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupons/{id}/coupon-codes",
            summary="Get Coupon Codes for Coupon",
            description="Gets a list of coupon codes associated with the given coupon id",
            scopes=("coupon-codes:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "expires_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "status": {
                    "operators": ["equals"],
                    "enum": [
                        "UNASSIGNED",
                        "PROCESSING",
                        "ASSIGNED_TO_PROFILE",
                        "VERSION_NOT_ACTIVE",
                        "DELETING",
                        "USED",
                    ],
                },
                "profile.id": {"operators": ["any", "equals"]},
            },
        ),
    )

    get_coupon_coupon_codes = _deprecated_alias(
        "get_coupon_coupon_codes", "get_coupon_codes_for_coupon"
    )
    get_codes_for_coupon = _deprecated_alias(
        "get_codes_for_coupon", "get_coupon_codes_for_coupon"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_coupon_for_coupon_code(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponResponse | _D | None:
        """Get Coupon For Coupon Code.

        Get the coupon associated with a given coupon code ID.

        Scopes: `coupons:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/coupon-codes/{_path_segment(id)}/coupon"
        params: dict[str, Any] = {}
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponResponse | _D | None",
            _to_response(
                GetCouponResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_coupon_for_coupon_code,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupon-codes/{id}/coupon",
            summary="Get Coupon For Coupon Code",
            description="Get the coupon associated with a given coupon code ID.",
            scopes=("coupons:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_coupon_code_coupon = _deprecated_alias(
        "get_coupon_code_coupon", "get_coupon_for_coupon_code"
    )

    async def get_coupon_id_for_coupon_code(
        self,
        id: Annotated[
            str,
            Field(description="The ID of the coupon to look up the relationship of."),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCouponCodeCouponRelationshipResponse | _D | None:
        """Get Coupon ID for Coupon Code.

        Gets the coupon relationship associated with the given coupon code id

        Scopes: `coupons:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/coupon-codes/{_path_segment(id)}/relationships/coupon"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCouponCodeCouponRelationshipResponse | _D | None",
            _to_response(
                GetCouponCodeCouponRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_coupon_id_for_coupon_code,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupon-codes/{id}/relationships/coupon",
            summary="Get Coupon ID for Coupon Code",
            description="Gets the coupon relationship associated with the given coupon code id",
            scopes=("coupons:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_coupon_relationships_coupon_codes = _deprecated_alias(
        "get_coupon_relationships_coupon_codes", "get_coupon_id_for_coupon_code"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_coupons(
        self,
        *,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCouponResponseCollection | _D:
        """Get Coupons.

        Get all coupons in an account.

        Scopes: `coupons:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/coupons"
        params: dict[str, Any] = {}
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCouponResponseCollection | _D",
            _to_response(
                GetCouponResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_coupons(
        self,
        *,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCouponResponseCollection | _D]:
        """Iterate every page of `/api/coupons`, calling `get_coupons`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_coupons(
                fields_coupon=fields_coupon,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_coupons_items(
        self,
        *,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CouponResponseResource | _D]:
        """Iterate every resource of `/api/coupons`, across pages: the
        items of each page `iter_coupons` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_coupons`).
        """
        async for page in self.iter_coupons(
            fields_coupon=fields_coupon,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_coupons,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/coupons",
            summary="Get Coupons",
            description="Get all coupons in an account.\n\nTo learn more, see our Coupons API guide.",
            scopes=("coupons:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_coupon(
        self,
        id: Annotated[
            str,
            Field(
                description="The internal id of a Coupon is equivalent to its external id stored within an integration."
            ),
        ],
        body: CouponUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCouponAttributes | CouponUpdateQueryAttributes | None = None,
        fields_coupon: Annotated[
            list[_CouponFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchCouponResponse | _D | None:
        """Update Coupon.

        Scopes: `coupons:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/coupons/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_coupon is not None:
            params["fields[coupon]"] = ",".join(str(_x) for _x in fields_coupon)
        payload = _build_body(
            CouponUpdateQuery,
            body,
            resource_type="coupon",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchCouponResponse | _D | None",
            _to_response(
                PatchCouponResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_coupon,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/coupons/{id}",
            summary="Update Coupon",
            description="*Rate limits*:<br>Burst: `3/s`<br>Steady: `60/m`",
            scopes=("coupons:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_coupon_code(
        self,
        id: Annotated[
            str,
            Field(
                description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with."
            ),
        ],
        body: CouponCodeUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCouponCodeAttributes
        | CouponCodeUpdateQueryAttributes
        | None = None,
        fields_coupon_code: Annotated[
            list[_CouponCodeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchCouponCodeResponse | _D | None:
        """Update Coupon Code.

        Updates a coupon code specified by the given identifier synchronously. We allow updating the 'status' and 'expires_at' of coupon codes.

        Scopes: `coupon-codes:write`.
        Rate limit: Burst: 350/s · Steady: 3500/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/coupon-codes/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_coupon_code is not None:
            params["fields[coupon-code]"] = ",".join(
                str(_x) for _x in fields_coupon_code
            )
        payload = _build_body(
            CouponCodeUpdateQuery,
            body,
            resource_type="coupon-code",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchCouponCodeResponse | _D | None",
            _to_response(
                PatchCouponCodeResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_coupon_code,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/coupon-codes/{id}",
            summary="Update Coupon Code",
            description="Updates a coupon code specified by the given identifier synchronously. We allow updating the 'status' and 'expires_at' of coupon codes.",
            scopes=("coupon-codes:write",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )
