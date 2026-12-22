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
    CatalogCategoryCreateJobCreateQuery,
    CatalogCategoryCreateJobCreateQueryAttributes,
    CatalogCategoryCreateJobResponseResource,
    CatalogCategoryCreateQuery,
    CatalogCategoryCreateQueryAttributes,
    CatalogCategoryDeleteJobCreateQuery,
    CatalogCategoryDeleteJobCreateQueryAttributes,
    CatalogCategoryDeleteJobResponseResource,
    CatalogCategoryItemOp,
    CatalogCategoryResourceIdentifier,
    CatalogCategoryResponseResource,
    CatalogCategoryUpdateJobCreateQuery,
    CatalogCategoryUpdateJobCreateQueryAttributes,
    CatalogCategoryUpdateJobResponseResource,
    CatalogCategoryUpdateQuery,
    CatalogCategoryUpdateQueryAttributes,
    CatalogItemCategoryOp,
    CatalogItemCreateJobCreateQuery,
    CatalogItemCreateJobCreateQueryAttributes,
    CatalogItemCreateJobResponseResource,
    CatalogItemCreateQuery,
    CatalogItemCreateQueryAttributes,
    CatalogItemDeleteJobCreateQuery,
    CatalogItemDeleteJobCreateQueryAttributes,
    CatalogItemDeleteJobResponseResource,
    CatalogItemResourceIdentifier,
    CatalogItemResponseResource,
    CatalogItemUpdateJobCreateQuery,
    CatalogItemUpdateJobCreateQueryAttributes,
    CatalogItemUpdateJobResponseResource,
    CatalogItemUpdateQuery,
    CatalogItemUpdateQueryAttributes,
    CatalogVariantCreateJobCreateQuery,
    CatalogVariantCreateJobCreateQueryAttributes,
    CatalogVariantCreateJobResponseResource,
    CatalogVariantCreateQuery,
    CatalogVariantCreateQueryAttributes,
    CatalogVariantDeleteJobCreateQuery,
    CatalogVariantDeleteJobCreateQueryAttributes,
    CatalogVariantDeleteJobResponseResource,
    CatalogVariantResourceIdentifier,
    CatalogVariantResponseResource,
    CatalogVariantUpdateJobCreateQuery,
    CatalogVariantUpdateJobCreateQueryAttributes,
    CatalogVariantUpdateJobResponseResource,
    CatalogVariantUpdateQuery,
    CatalogVariantUpdateQueryAttributes,
    GetCatalogCategoryCreateJobResponse,
    GetCatalogCategoryCreateJobResponseCollection,
    GetCatalogCategoryDeleteJobResponse,
    GetCatalogCategoryDeleteJobResponseCollection,
    GetCatalogCategoryItemsRelationshipsResponseCollection,
    GetCatalogCategoryResponse,
    GetCatalogCategoryResponseCollection,
    GetCatalogCategoryUpdateJobResponse,
    GetCatalogCategoryUpdateJobResponseCollection,
    GetCatalogItemCategoriesRelationshipsResponseCollection,
    GetCatalogItemCreateJobResponse,
    GetCatalogItemCreateJobResponseCollection,
    GetCatalogItemDeleteJobResponse,
    GetCatalogItemDeleteJobResponseCollection,
    GetCatalogItemResponse,
    GetCatalogItemResponseCollection,
    GetCatalogItemUpdateJobResponse,
    GetCatalogItemUpdateJobResponseCollection,
    GetCatalogItemVariantsRelationshipsResponseCollection,
    GetCatalogVariantCreateJobResponse,
    GetCatalogVariantCreateJobResponseCollection,
    GetCatalogVariantDeleteJobResponse,
    GetCatalogVariantDeleteJobResponseCollection,
    GetCatalogVariantResponse,
    GetCatalogVariantResponseCollection,
    GetCatalogVariantUpdateJobResponse,
    GetCatalogVariantUpdateJobResponseCollection,
    PatchCatalogCategoryResponse,
    PatchCatalogItemResponse,
    PatchCatalogVariantResponse,
    PostCatalogCategoryCreateJobResponse,
    PostCatalogCategoryDeleteJobResponse,
    PostCatalogCategoryResponse,
    PostCatalogCategoryUpdateJobResponse,
    PostCatalogItemCreateJobResponse,
    PostCatalogItemDeleteJobResponse,
    PostCatalogItemResponse,
    PostCatalogItemUpdateJobResponse,
    PostCatalogVariantCreateJobResponse,
    PostCatalogVariantDeleteJobResponse,
    PostCatalogVariantResponse,
    PostCatalogVariantUpdateJobResponse,
    ServerBISSubscriptionCreateQuery,
    ServerBISSubscriptionCreateQueryAttributes,
)

from .params import (
    BulkCreateCatalogCategoriesAttributes,
    BulkCreateCatalogItemsAttributes,
    BulkCreateCatalogVariantsAttributes,
    BulkDeleteCatalogCategoriesAttributes,
    BulkDeleteCatalogItemsAttributes,
    BulkDeleteCatalogVariantsAttributes,
    BulkUpdateCatalogCategoriesAttributes,
    BulkUpdateCatalogItemsAttributes,
    BulkUpdateCatalogVariantsAttributes,
    CreateBackInStockSubscriptionAttributes,
    CreateBackInStockSubscriptionRelationships,
    CreateCatalogCategoryAttributes,
    CreateCatalogCategoryRelationships,
    CreateCatalogItemAttributes,
    CreateCatalogItemRelationships,
    CreateCatalogVariantAttributes,
    CreateCatalogVariantRelationships,
    UpdateCatalogCategoryAttributes,
    UpdateCatalogCategoryRelationships,
    UpdateCatalogItemAttributes,
    UpdateCatalogItemRelationships,
    UpdateCatalogVariantAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_CatalogCategoryBulkCreateJobFields = Literal[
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
_CatalogCategoryBulkDeleteJobFields = Literal[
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
_CatalogCategoryBulkUpdateJobFields = Literal[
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
_CatalogCategoryFields = Literal["external_id", "id", "name", "updated"]
_CatalogItemBulkCreateJobFields = Literal[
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
_CatalogItemBulkDeleteJobFields = Literal[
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
_CatalogItemBulkUpdateJobFields = Literal[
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
_CatalogItemFields = Literal[
    "created",
    "custom_metadata",
    "description",
    "external_id",
    "id",
    "image_full_url",
    "image_thumbnail_url",
    "images",
    "price",
    "published",
    "title",
    "updated",
    "url",
]
_CatalogVariantBulkCreateJobFields = Literal[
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
_CatalogVariantBulkDeleteJobFields = Literal[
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
_CatalogVariantBulkUpdateJobFields = Literal[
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
_CatalogVariantFields = Literal[
    "created",
    "custom_metadata",
    "description",
    "external_id",
    "id",
    "image_full_url",
    "image_thumbnail_url",
    "images",
    "inventory_policy",
    "inventory_quantity",
    "price",
    "published",
    "sku",
    "title",
    "updated",
    "url",
]


class AsyncCatalogs(Generic[_D]):
    """Klaviyo Catalogs endpoints. Accessed as `client.Catalogs` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def add_categories_to_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogItemCategoryOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Add Categories to Catalog Item.

        Create a new catalog category relationship for the given item ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/relationships/categories"
        payload = _build_body(
            CatalogItemCategoryOp,
            body,
            resource_type="catalog-category",
            ids=ids,
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        add_categories_to_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-items/{id}/relationships/categories",
            summary="Add Categories to Catalog Item",
            description="Create a new catalog category relationship for the given item ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    add_category_to_catalog_item = _deprecated_alias(
        "add_category_to_catalog_item", "add_categories_to_catalog_item"
    )
    create_catalog_item_relationships_category = _deprecated_alias(
        "create_catalog_item_relationships_category", "add_categories_to_catalog_item"
    )
    create_catalog_item_relationships_categories = _deprecated_alias(
        "create_catalog_item_relationships_categories", "add_categories_to_catalog_item"
    )

    async def add_items_to_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogCategoryItemOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Add Items to Catalog Category.

        Create a new item relationship for the given category ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}/relationships/items"
        payload = _build_body(
            CatalogCategoryItemOp,
            body,
            resource_type="catalog-item",
            ids=ids,
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        add_items_to_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-categories/{id}/relationships/items",
            summary="Add Items to Catalog Category",
            description="Create a new item relationship for the given category ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    create_catalog_category_relationships_item = _deprecated_alias(
        "create_catalog_category_relationships_item", "add_items_to_catalog_category"
    )
    create_catalog_category_relationships_items = _deprecated_alias(
        "create_catalog_category_relationships_items", "add_items_to_catalog_category"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_create_catalog_categories(
        self,
        body: CatalogCategoryCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkCreateCatalogCategoriesAttributes
        | CatalogCategoryCreateJobCreateQueryAttributes
        | None = None,
        fields_catalog_category_bulk_create_job: Annotated[
            list[_CatalogCategoryBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogCategoryCreateJobResponse | _D | None:
        """Bulk Create Catalog Categories.

        Create a catalog category bulk create job to create a batch of catalog categories.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-category-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_create_job is not None:
            params["fields[catalog-category-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_create_job
            )
        payload = _build_body(
            CatalogCategoryCreateJobCreateQuery,
            body,
            resource_type="catalog-category-bulk-create-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogCategoryCreateJobResponse | _D | None",
            _to_response(
                PostCatalogCategoryCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_create_catalog_categories,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-category-bulk-create-jobs",
            summary="Bulk Create Catalog Categories",
            description="Create a catalog category bulk create job to create a batch of catalog categories.\n\nAccepts up to 100 catalog categories per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_create_categories_job = _deprecated_alias(
        "spawn_create_categories_job", "bulk_create_catalog_categories"
    )
    create_catalog_category_bulk_create_job = _deprecated_alias(
        "create_catalog_category_bulk_create_job", "bulk_create_catalog_categories"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_create_catalog_items(
        self,
        body: CatalogItemCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkCreateCatalogItemsAttributes
        | CatalogItemCreateJobCreateQueryAttributes
        | None = None,
        fields_catalog_item_bulk_create_job: Annotated[
            list[_CatalogItemBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogItemCreateJobResponse | _D | None:
        """Bulk Create Catalog Items.

        Create a catalog item bulk create job to create a batch of catalog items.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-item-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_create_job is not None:
            params["fields[catalog-item-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_create_job
            )
        payload = _build_body(
            CatalogItemCreateJobCreateQuery,
            body,
            resource_type="catalog-item-bulk-create-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogItemCreateJobResponse | _D | None",
            _to_response(
                PostCatalogItemCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_create_catalog_items,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-item-bulk-create-jobs",
            summary="Bulk Create Catalog Items",
            description="Create a catalog item bulk create job to create a batch of catalog items.\n\nAccepts up to 100 catalog items per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_create_items_job = _deprecated_alias(
        "spawn_create_items_job", "bulk_create_catalog_items"
    )
    create_catalog_item_bulk_create_job = _deprecated_alias(
        "create_catalog_item_bulk_create_job", "bulk_create_catalog_items"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_create_catalog_variants(
        self,
        body: CatalogVariantCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkCreateCatalogVariantsAttributes
        | CatalogVariantCreateJobCreateQueryAttributes
        | None = None,
        fields_catalog_variant_bulk_create_job: Annotated[
            list[_CatalogVariantBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogVariantCreateJobResponse | _D | None:
        """Bulk Create Catalog Variants.

        Create a catalog variant bulk create job to create a batch of catalog variants.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-variant-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_create_job is not None:
            params["fields[catalog-variant-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_create_job
            )
        payload = _build_body(
            CatalogVariantCreateJobCreateQuery,
            body,
            resource_type="catalog-variant-bulk-create-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogVariantCreateJobResponse | _D | None",
            _to_response(
                PostCatalogVariantCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_create_catalog_variants,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-variant-bulk-create-jobs",
            summary="Bulk Create Catalog Variants",
            description="Create a catalog variant bulk create job to create a batch of catalog variants.\n\nAccepts up to 100 catalog variants per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_create_variants_job = _deprecated_alias(
        "spawn_create_variants_job", "bulk_create_catalog_variants"
    )
    create_catalog_variant_bulk_create_job = _deprecated_alias(
        "create_catalog_variant_bulk_create_job", "bulk_create_catalog_variants"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_delete_catalog_categories(
        self,
        body: CatalogCategoryDeleteJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkDeleteCatalogCategoriesAttributes
        | CatalogCategoryDeleteJobCreateQueryAttributes
        | None = None,
        fields_catalog_category_bulk_delete_job: Annotated[
            list[_CatalogCategoryBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogCategoryDeleteJobResponse | _D | None:
        """Bulk Delete Catalog Categories.

        Create a catalog category bulk delete job to delete a batch of catalog categories.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-category-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_delete_job is not None:
            params["fields[catalog-category-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_delete_job
            )
        payload = _build_body(
            CatalogCategoryDeleteJobCreateQuery,
            body,
            resource_type="catalog-category-bulk-delete-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogCategoryDeleteJobResponse | _D | None",
            _to_response(
                PostCatalogCategoryDeleteJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_delete_catalog_categories,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-category-bulk-delete-jobs",
            summary="Bulk Delete Catalog Categories",
            description="Create a catalog category bulk delete job to delete a batch of catalog categories.\n\nAccepts up to 100 catalog categories per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_delete_categories_job = _deprecated_alias(
        "spawn_delete_categories_job", "bulk_delete_catalog_categories"
    )
    create_catalog_category_bulk_delete_job = _deprecated_alias(
        "create_catalog_category_bulk_delete_job", "bulk_delete_catalog_categories"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_delete_catalog_items(
        self,
        body: CatalogItemDeleteJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkDeleteCatalogItemsAttributes
        | CatalogItemDeleteJobCreateQueryAttributes
        | None = None,
        fields_catalog_item_bulk_delete_job: Annotated[
            list[_CatalogItemBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogItemDeleteJobResponse | _D | None:
        """Bulk Delete Catalog Items.

        Create a catalog item bulk delete job to delete a batch of catalog items.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-item-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_delete_job is not None:
            params["fields[catalog-item-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_delete_job
            )
        payload = _build_body(
            CatalogItemDeleteJobCreateQuery,
            body,
            resource_type="catalog-item-bulk-delete-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogItemDeleteJobResponse | _D | None",
            _to_response(
                PostCatalogItemDeleteJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_delete_catalog_items,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-item-bulk-delete-jobs",
            summary="Bulk Delete Catalog Items",
            description="Create a catalog item bulk delete job to delete a batch of catalog items.\n\nAccepts up to 100 catalog items per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_delete_items_job = _deprecated_alias(
        "spawn_delete_items_job", "bulk_delete_catalog_items"
    )
    create_catalog_item_bulk_delete_job = _deprecated_alias(
        "create_catalog_item_bulk_delete_job", "bulk_delete_catalog_items"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_delete_catalog_variants(
        self,
        body: CatalogVariantDeleteJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkDeleteCatalogVariantsAttributes
        | CatalogVariantDeleteJobCreateQueryAttributes
        | None = None,
        fields_catalog_variant_bulk_delete_job: Annotated[
            list[_CatalogVariantBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogVariantDeleteJobResponse | _D | None:
        """Bulk Delete Catalog Variants.

        Create a catalog variant bulk delete job to delete a batch of catalog variants.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-variant-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_delete_job is not None:
            params["fields[catalog-variant-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_delete_job
            )
        payload = _build_body(
            CatalogVariantDeleteJobCreateQuery,
            body,
            resource_type="catalog-variant-bulk-delete-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogVariantDeleteJobResponse | _D | None",
            _to_response(
                PostCatalogVariantDeleteJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_delete_catalog_variants,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-variant-bulk-delete-jobs",
            summary="Bulk Delete Catalog Variants",
            description="Create a catalog variant bulk delete job to delete a batch of catalog variants.\n\nAccepts up to 100 catalog variants per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_delete_variants_job = _deprecated_alias(
        "spawn_delete_variants_job", "bulk_delete_catalog_variants"
    )
    create_catalog_variant_bulk_delete_job = _deprecated_alias(
        "create_catalog_variant_bulk_delete_job", "bulk_delete_catalog_variants"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_update_catalog_categories(
        self,
        body: CatalogCategoryUpdateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkUpdateCatalogCategoriesAttributes
        | CatalogCategoryUpdateJobCreateQueryAttributes
        | None = None,
        fields_catalog_category_bulk_update_job: Annotated[
            list[_CatalogCategoryBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogCategoryUpdateJobResponse | _D | None:
        """Bulk Update Catalog Categories.

        Create a catalog category bulk update job to update a batch of catalog categories.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-category-bulk-update-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_update_job is not None:
            params["fields[catalog-category-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_update_job
            )
        payload = _build_body(
            CatalogCategoryUpdateJobCreateQuery,
            body,
            resource_type="catalog-category-bulk-update-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogCategoryUpdateJobResponse | _D | None",
            _to_response(
                PostCatalogCategoryUpdateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_update_catalog_categories,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-category-bulk-update-jobs",
            summary="Bulk Update Catalog Categories",
            description="Create a catalog category bulk update job to update a batch of catalog categories.\n\nAccepts up to 100 catalog categories per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_update_categories_job = _deprecated_alias(
        "spawn_update_categories_job", "bulk_update_catalog_categories"
    )
    create_catalog_category_bulk_update_job = _deprecated_alias(
        "create_catalog_category_bulk_update_job", "bulk_update_catalog_categories"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_update_catalog_items(
        self,
        body: CatalogItemUpdateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkUpdateCatalogItemsAttributes
        | CatalogItemUpdateJobCreateQueryAttributes
        | None = None,
        fields_catalog_item_bulk_update_job: Annotated[
            list[_CatalogItemBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogItemUpdateJobResponse | _D | None:
        """Bulk Update Catalog Items.

        Create a catalog item bulk update job to update a batch of catalog items.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-item-bulk-update-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_update_job is not None:
            params["fields[catalog-item-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_update_job
            )
        payload = _build_body(
            CatalogItemUpdateJobCreateQuery,
            body,
            resource_type="catalog-item-bulk-update-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogItemUpdateJobResponse | _D | None",
            _to_response(
                PostCatalogItemUpdateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_update_catalog_items,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-item-bulk-update-jobs",
            summary="Bulk Update Catalog Items",
            description="Create a catalog item bulk update job to update a batch of catalog items.\n\nAccepts up to 100 catalog items per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_update_items_job = _deprecated_alias(
        "spawn_update_items_job", "bulk_update_catalog_items"
    )
    create_catalog_item_bulk_update_job = _deprecated_alias(
        "create_catalog_item_bulk_update_job", "bulk_update_catalog_items"
    )

    @requires_dict_responses_for_sparse_fields
    async def bulk_update_catalog_variants(
        self,
        body: CatalogVariantUpdateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkUpdateCatalogVariantsAttributes
        | CatalogVariantUpdateJobCreateQueryAttributes
        | None = None,
        fields_catalog_variant_bulk_update_job: Annotated[
            list[_CatalogVariantBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogVariantUpdateJobResponse | _D | None:
        """Bulk Update Catalog Variants.

        Create a catalog variant bulk update job to update a batch of catalog variants.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-variant-bulk-update-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_update_job is not None:
            params["fields[catalog-variant-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_update_job
            )
        payload = _build_body(
            CatalogVariantUpdateJobCreateQuery,
            body,
            resource_type="catalog-variant-bulk-update-job",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogVariantUpdateJobResponse | _D | None",
            _to_response(
                PostCatalogVariantUpdateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        bulk_update_catalog_variants,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-variant-bulk-update-jobs",
            summary="Bulk Update Catalog Variants",
            description="Create a catalog variant bulk update job to update a batch of catalog variants.\n\nAccepts up to 100 catalog variants per request. The maximum allowed payload size is 5MB. The maximum number of jobs in progress at one time is 500.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    spawn_update_variants_job = _deprecated_alias(
        "spawn_update_variants_job", "bulk_update_catalog_variants"
    )
    create_catalog_variant_bulk_update_job = _deprecated_alias(
        "create_catalog_variant_bulk_update_job", "bulk_update_catalog_variants"
    )

    async def create_back_in_stock_subscription(
        self,
        body: ServerBISSubscriptionCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateBackInStockSubscriptionAttributes
        | ServerBISSubscriptionCreateQueryAttributes
        | None = None,
        relationships: CreateBackInStockSubscriptionRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create Back In Stock Subscription.

        Subscribe a profile to receive back in stock notifications. Check out our Back in Stock API guide for more details.

        Scopes: `catalogs:write`, `profiles:write`.
        Rate limit: Burst: 350/s · Steady: 3500/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/back-in-stock-subscriptions"
        payload = _build_body(
            ServerBISSubscriptionCreateQuery,
            body,
            resource_type="back-in-stock-subscription",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"variant": ("variant", "catalog-variant", False)},
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_back_in_stock_subscription,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/back-in-stock-subscriptions",
            summary="Create Back In Stock Subscription",
            description="Subscribe a profile to receive back in stock notifications. Check out our Back in Stock API guide for more details.\n\nThis endpoint is specifically designed to be called from server-side applications. To create subscriptions from client-side contexts, use POST /client/back-in-stock-subscriptions.",
            scopes=("catalogs:write", "profiles:write"),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_catalog_category(
        self,
        body: CatalogCategoryCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCatalogCategoryAttributes
        | CatalogCategoryCreateQueryAttributes
        | None = None,
        relationships: CreateCatalogCategoryRelationships | None = None,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogCategoryResponse | _D | None:
        """Create Catalog Category.

        Create a new catalog category.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-categories"
        params: dict[str, Any] = {}
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
            )
        payload = _build_body(
            CatalogCategoryCreateQuery,
            body,
            resource_type="catalog-category",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"items": ("items", "catalog-item", True)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogCategoryResponse | _D | None",
            _to_response(
                PostCatalogCategoryResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-categories",
            summary="Create Catalog Category",
            description="Create a new catalog category.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_catalog_item(
        self,
        body: CatalogItemCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCatalogItemAttributes
        | CatalogItemCreateQueryAttributes
        | None = None,
        relationships: CreateCatalogItemRelationships | None = None,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogItemResponse | _D | None:
        """Create Catalog Item.

        Create a new catalog item.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-items"
        params: dict[str, Any] = {}
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        payload = _build_body(
            CatalogItemCreateQuery,
            body,
            resource_type="catalog-item",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"categories": ("categories", "catalog-category", True)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogItemResponse | _D | None",
            _to_response(
                PostCatalogItemResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-items",
            summary="Create Catalog Item",
            description="Create a new catalog item.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_catalog_variant(
        self,
        body: CatalogVariantCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCatalogVariantAttributes
        | CatalogVariantCreateQueryAttributes
        | None = None,
        relationships: CreateCatalogVariantRelationships | None = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCatalogVariantResponse | _D | None:
        """Create Catalog Variant.

        Create a new variant for a related catalog item.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/catalog-variants"
        params: dict[str, Any] = {}
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
        payload = _build_body(
            CatalogVariantCreateQuery,
            body,
            resource_type="catalog-variant",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"item": ("item", "catalog-item", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCatalogVariantResponse | _D | None",
            _to_response(
                PostCatalogVariantResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_catalog_variant,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/catalog-variants",
            summary="Create Catalog Variant",
            description="Create a new variant for a related catalog item.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def delete_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Catalog Category.

        Delete a catalog category using the given category ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/catalog-categories/{id}",
            summary="Delete Catalog Category",
            description="Delete a catalog category using the given category ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def delete_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Catalog Item.

        Delete a catalog item with the given item ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-items/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/catalog-items/{id}",
            summary="Delete Catalog Item",
            description="Delete a catalog item with the given item ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def delete_catalog_variant(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Catalog Variant.

        Delete a catalog item variant with the given variant ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-variants/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_catalog_variant,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/catalog-variants/{id}",
            summary="Delete Catalog Variant",
            description="Delete a catalog item variant with the given variant ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_catalog_items_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_item_bulk_create_job: Annotated[
            list[_CatalogItemBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["items"]] | None, Field(description="Include related items.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemCreateJobResponse | _D:
        """Get Bulk Create Catalog Items Job.

        Get a catalog item bulk create job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-item-bulk-create-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_create_job is not None:
            params["fields[catalog-item-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_create_job
            )
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemCreateJobResponse | _D",
            _to_response(
                GetCatalogItemCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_create_catalog_items_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-item-bulk-create-jobs/{job_id}",
            summary="Get Bulk Create Catalog Items Job",
            description="Get a catalog item bulk create job with the given job ID.\n\nAn `include` parameter can be provided to get the following related resource data: `items`.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_create_items_job = _deprecated_alias(
        "get_create_items_job", "get_bulk_create_catalog_items_job"
    )
    get_catalog_item_bulk_create_job = _deprecated_alias(
        "get_catalog_item_bulk_create_job", "get_bulk_create_catalog_items_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_catalog_items_jobs(
        self,
        *,
        fields_catalog_item_bulk_create_job: Annotated[
            list[_CatalogItemBulkCreateJobFields] | None,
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
    ) -> GetCatalogItemCreateJobResponseCollection | _D:
        """Get Bulk Create Catalog Items Jobs.

        Get all catalog item bulk create jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/catalog-item-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_create_job is not None:
            params["fields[catalog-item-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_create_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemCreateJobResponseCollection | _D",
            _to_response(
                GetCatalogItemCreateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_create_catalog_items_jobs(
        self,
        *,
        fields_catalog_item_bulk_create_job: Annotated[
            list[_CatalogItemBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemCreateJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-item-bulk-create-jobs`, calling `get_bulk_create_catalog_items_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_create_catalog_items_jobs(
                fields_catalog_item_bulk_create_job=fields_catalog_item_bulk_create_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_create_catalog_items_jobs_items(
        self,
        *,
        fields_catalog_item_bulk_create_job: Annotated[
            list[_CatalogItemBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogItemCreateJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-item-bulk-create-jobs`, across pages: the
        items of each page `iter_bulk_create_catalog_items_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_create_catalog_items_jobs`).
        """
        async for page in self.iter_bulk_create_catalog_items_jobs(
            fields_catalog_item_bulk_create_job=fields_catalog_item_bulk_create_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_create_catalog_items_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-item-bulk-create-jobs",
            summary="Get Bulk Create Catalog Items Jobs",
            description="Get all catalog item bulk create jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_create_items_jobs = _deprecated_alias(
        "get_create_items_jobs", "get_bulk_create_catalog_items_jobs"
    )
    get_catalog_item_bulk_create_jobs = _deprecated_alias(
        "get_catalog_item_bulk_create_jobs", "get_bulk_create_catalog_items_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_categories_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_category_bulk_create_job: Annotated[
            list[_CatalogCategoryBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["categories"]] | None,
            Field(description="Include related categories."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryCreateJobResponse | _D:
        """Get Bulk Create Categories Job.

        Get a catalog category bulk create job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-category-bulk-create-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_create_job is not None:
            params["fields[catalog-category-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_create_job
            )
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryCreateJobResponse | _D",
            _to_response(
                GetCatalogCategoryCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_create_categories_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-category-bulk-create-jobs/{job_id}",
            summary="Get Bulk Create Categories Job",
            description="Get a catalog category bulk create job with the given job ID.\n\nAn `include` parameter can be provided to get the following related resource data: `categories`.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_create_categories_job = _deprecated_alias(
        "get_create_categories_job", "get_bulk_create_categories_job"
    )
    get_catalog_category_bulk_create_job = _deprecated_alias(
        "get_catalog_category_bulk_create_job", "get_bulk_create_categories_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_categories_jobs(
        self,
        *,
        fields_catalog_category_bulk_create_job: Annotated[
            list[_CatalogCategoryBulkCreateJobFields] | None,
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
    ) -> GetCatalogCategoryCreateJobResponseCollection | _D:
        """Get Bulk Create Categories Jobs.

        Get all catalog category bulk create jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-category-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_create_job is not None:
            params["fields[catalog-category-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_create_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryCreateJobResponseCollection | _D",
            _to_response(
                GetCatalogCategoryCreateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_create_categories_jobs(
        self,
        *,
        fields_catalog_category_bulk_create_job: Annotated[
            list[_CatalogCategoryBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogCategoryCreateJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-category-bulk-create-jobs`, calling `get_bulk_create_categories_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_create_categories_jobs(
                fields_catalog_category_bulk_create_job=fields_catalog_category_bulk_create_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_create_categories_jobs_items(
        self,
        *,
        fields_catalog_category_bulk_create_job: Annotated[
            list[_CatalogCategoryBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogCategoryCreateJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-category-bulk-create-jobs`, across pages: the
        items of each page `iter_bulk_create_categories_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_create_categories_jobs`).
        """
        async for page in self.iter_bulk_create_categories_jobs(
            fields_catalog_category_bulk_create_job=fields_catalog_category_bulk_create_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_create_categories_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-category-bulk-create-jobs",
            summary="Get Bulk Create Categories Jobs",
            description="Get all catalog category bulk create jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_create_categories_jobs = _deprecated_alias(
        "get_create_categories_jobs", "get_bulk_create_categories_jobs"
    )
    get_catalog_category_bulk_create_jobs = _deprecated_alias(
        "get_catalog_category_bulk_create_jobs", "get_bulk_create_categories_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_variants_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_variant_bulk_create_job: Annotated[
            list[_CatalogVariantBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogVariantCreateJobResponse | _D:
        """Get Bulk Create Variants Job.

        Get a catalog variant bulk create job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-variant-bulk-create-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_create_job is not None:
            params["fields[catalog-variant-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_create_job
            )
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantCreateJobResponse | _D",
            _to_response(
                GetCatalogVariantCreateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_create_variants_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variant-bulk-create-jobs/{job_id}",
            summary="Get Bulk Create Variants Job",
            description="Get a catalog variant bulk create job with the given job ID.\n\nAn `include` parameter can be provided to get the following related resource data: `variants`.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_create_variants_job = _deprecated_alias(
        "get_create_variants_job", "get_bulk_create_variants_job"
    )
    get_catalog_variant_bulk_create_job = _deprecated_alias(
        "get_catalog_variant_bulk_create_job", "get_bulk_create_variants_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_create_variants_jobs(
        self,
        *,
        fields_catalog_variant_bulk_create_job: Annotated[
            list[_CatalogVariantBulkCreateJobFields] | None,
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
    ) -> GetCatalogVariantCreateJobResponseCollection | _D:
        """Get Bulk Create Variants Jobs.

        Get all catalog variant bulk create jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/catalog-variant-bulk-create-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_create_job is not None:
            params["fields[catalog-variant-bulk-create-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_create_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantCreateJobResponseCollection | _D",
            _to_response(
                GetCatalogVariantCreateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_create_variants_jobs(
        self,
        *,
        fields_catalog_variant_bulk_create_job: Annotated[
            list[_CatalogVariantBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogVariantCreateJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-variant-bulk-create-jobs`, calling `get_bulk_create_variants_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_create_variants_jobs(
                fields_catalog_variant_bulk_create_job=fields_catalog_variant_bulk_create_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_create_variants_jobs_items(
        self,
        *,
        fields_catalog_variant_bulk_create_job: Annotated[
            list[_CatalogVariantBulkCreateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogVariantCreateJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-variant-bulk-create-jobs`, across pages: the
        items of each page `iter_bulk_create_variants_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_create_variants_jobs`).
        """
        async for page in self.iter_bulk_create_variants_jobs(
            fields_catalog_variant_bulk_create_job=fields_catalog_variant_bulk_create_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_create_variants_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variant-bulk-create-jobs",
            summary="Get Bulk Create Variants Jobs",
            description="Get all catalog variant bulk create jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_create_variants_jobs = _deprecated_alias(
        "get_create_variants_jobs", "get_bulk_create_variants_jobs"
    )
    get_catalog_variant_bulk_create_jobs = _deprecated_alias(
        "get_catalog_variant_bulk_create_jobs", "get_bulk_create_variants_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_delete_catalog_items_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_item_bulk_delete_job: Annotated[
            list[_CatalogItemBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemDeleteJobResponse | _D:
        """Get Bulk Delete Catalog Items Job.

        Get a catalog item bulk delete job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-item-bulk-delete-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_delete_job is not None:
            params["fields[catalog-item-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_delete_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemDeleteJobResponse | _D",
            _to_response(
                GetCatalogItemDeleteJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_delete_catalog_items_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-item-bulk-delete-jobs/{job_id}",
            summary="Get Bulk Delete Catalog Items Job",
            description="Get a catalog item bulk delete job with the given job ID.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_delete_items_job = _deprecated_alias(
        "get_delete_items_job", "get_bulk_delete_catalog_items_job"
    )
    get_catalog_item_bulk_delete_job = _deprecated_alias(
        "get_catalog_item_bulk_delete_job", "get_bulk_delete_catalog_items_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_delete_catalog_items_jobs(
        self,
        *,
        fields_catalog_item_bulk_delete_job: Annotated[
            list[_CatalogItemBulkDeleteJobFields] | None,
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
    ) -> GetCatalogItemDeleteJobResponseCollection | _D:
        """Get Bulk Delete Catalog Items Jobs.

        Get all catalog item bulk delete jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-item-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_delete_job is not None:
            params["fields[catalog-item-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_delete_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemDeleteJobResponseCollection | _D",
            _to_response(
                GetCatalogItemDeleteJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_delete_catalog_items_jobs(
        self,
        *,
        fields_catalog_item_bulk_delete_job: Annotated[
            list[_CatalogItemBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemDeleteJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-item-bulk-delete-jobs`, calling `get_bulk_delete_catalog_items_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_delete_catalog_items_jobs(
                fields_catalog_item_bulk_delete_job=fields_catalog_item_bulk_delete_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_delete_catalog_items_jobs_items(
        self,
        *,
        fields_catalog_item_bulk_delete_job: Annotated[
            list[_CatalogItemBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogItemDeleteJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-item-bulk-delete-jobs`, across pages: the
        items of each page `iter_bulk_delete_catalog_items_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_delete_catalog_items_jobs`).
        """
        async for page in self.iter_bulk_delete_catalog_items_jobs(
            fields_catalog_item_bulk_delete_job=fields_catalog_item_bulk_delete_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_delete_catalog_items_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-item-bulk-delete-jobs",
            summary="Get Bulk Delete Catalog Items Jobs",
            description="Get all catalog item bulk delete jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_delete_items_jobs = _deprecated_alias(
        "get_delete_items_jobs", "get_bulk_delete_catalog_items_jobs"
    )
    get_catalog_item_bulk_delete_jobs = _deprecated_alias(
        "get_catalog_item_bulk_delete_jobs", "get_bulk_delete_catalog_items_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_delete_categories_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_category_bulk_delete_job: Annotated[
            list[_CatalogCategoryBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryDeleteJobResponse | _D:
        """Get Bulk Delete Categories Job.

        Get a catalog category bulk delete job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-category-bulk-delete-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_delete_job is not None:
            params["fields[catalog-category-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_delete_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryDeleteJobResponse | _D",
            _to_response(
                GetCatalogCategoryDeleteJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_delete_categories_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-category-bulk-delete-jobs/{job_id}",
            summary="Get Bulk Delete Categories Job",
            description="Get a catalog category bulk delete job with the given job ID.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_delete_categories_job = _deprecated_alias(
        "get_delete_categories_job", "get_bulk_delete_categories_job"
    )
    get_catalog_category_bulk_delete_job = _deprecated_alias(
        "get_catalog_category_bulk_delete_job", "get_bulk_delete_categories_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_delete_categories_jobs(
        self,
        *,
        fields_catalog_category_bulk_delete_job: Annotated[
            list[_CatalogCategoryBulkDeleteJobFields] | None,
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
    ) -> GetCatalogCategoryDeleteJobResponseCollection | _D:
        """Get Bulk Delete Categories Jobs.

        Get all catalog category bulk delete jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-category-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_delete_job is not None:
            params["fields[catalog-category-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_delete_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryDeleteJobResponseCollection | _D",
            _to_response(
                GetCatalogCategoryDeleteJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_delete_categories_jobs(
        self,
        *,
        fields_catalog_category_bulk_delete_job: Annotated[
            list[_CatalogCategoryBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogCategoryDeleteJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-category-bulk-delete-jobs`, calling `get_bulk_delete_categories_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_delete_categories_jobs(
                fields_catalog_category_bulk_delete_job=fields_catalog_category_bulk_delete_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_delete_categories_jobs_items(
        self,
        *,
        fields_catalog_category_bulk_delete_job: Annotated[
            list[_CatalogCategoryBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogCategoryDeleteJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-category-bulk-delete-jobs`, across pages: the
        items of each page `iter_bulk_delete_categories_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_delete_categories_jobs`).
        """
        async for page in self.iter_bulk_delete_categories_jobs(
            fields_catalog_category_bulk_delete_job=fields_catalog_category_bulk_delete_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_delete_categories_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-category-bulk-delete-jobs",
            summary="Get Bulk Delete Categories Jobs",
            description="Get all catalog category bulk delete jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_delete_categories_jobs = _deprecated_alias(
        "get_delete_categories_jobs", "get_bulk_delete_categories_jobs"
    )
    get_catalog_category_bulk_delete_jobs = _deprecated_alias(
        "get_catalog_category_bulk_delete_jobs", "get_bulk_delete_categories_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_delete_variants_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_variant_bulk_delete_job: Annotated[
            list[_CatalogVariantBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogVariantDeleteJobResponse | _D:
        """Get Bulk Delete Variants Job.

        Get a catalog variant bulk delete job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-variant-bulk-delete-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_delete_job is not None:
            params["fields[catalog-variant-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_delete_job
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantDeleteJobResponse | _D",
            _to_response(
                GetCatalogVariantDeleteJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_delete_variants_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variant-bulk-delete-jobs/{job_id}",
            summary="Get Bulk Delete Variants Job",
            description="Get a catalog variant bulk delete job with the given job ID.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_delete_variants_job = _deprecated_alias(
        "get_delete_variants_job", "get_bulk_delete_variants_job"
    )
    get_catalog_variant_bulk_delete_job = _deprecated_alias(
        "get_catalog_variant_bulk_delete_job", "get_bulk_delete_variants_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_delete_variants_jobs(
        self,
        *,
        fields_catalog_variant_bulk_delete_job: Annotated[
            list[_CatalogVariantBulkDeleteJobFields] | None,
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
    ) -> GetCatalogVariantDeleteJobResponseCollection | _D:
        """Get Bulk Delete Variants Jobs.

        Get all catalog variant bulk delete jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-variant-bulk-delete-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_delete_job is not None:
            params["fields[catalog-variant-bulk-delete-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_delete_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantDeleteJobResponseCollection | _D",
            _to_response(
                GetCatalogVariantDeleteJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_delete_variants_jobs(
        self,
        *,
        fields_catalog_variant_bulk_delete_job: Annotated[
            list[_CatalogVariantBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogVariantDeleteJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-variant-bulk-delete-jobs`, calling `get_bulk_delete_variants_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_delete_variants_jobs(
                fields_catalog_variant_bulk_delete_job=fields_catalog_variant_bulk_delete_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_delete_variants_jobs_items(
        self,
        *,
        fields_catalog_variant_bulk_delete_job: Annotated[
            list[_CatalogVariantBulkDeleteJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogVariantDeleteJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-variant-bulk-delete-jobs`, across pages: the
        items of each page `iter_bulk_delete_variants_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_delete_variants_jobs`).
        """
        async for page in self.iter_bulk_delete_variants_jobs(
            fields_catalog_variant_bulk_delete_job=fields_catalog_variant_bulk_delete_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_delete_variants_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variant-bulk-delete-jobs",
            summary="Get Bulk Delete Variants Jobs",
            description="Get all catalog variant bulk delete jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_delete_variants_jobs = _deprecated_alias(
        "get_delete_variants_jobs", "get_bulk_delete_variants_jobs"
    )
    get_catalog_variant_bulk_delete_jobs = _deprecated_alias(
        "get_catalog_variant_bulk_delete_jobs", "get_bulk_delete_variants_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_update_catalog_items_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_item_bulk_update_job: Annotated[
            list[_CatalogItemBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["items"]] | None, Field(description="Include related items.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemUpdateJobResponse | _D:
        """Get Bulk Update Catalog Items Job.

        Get a catalog item bulk update job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-item-bulk-update-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_update_job is not None:
            params["fields[catalog-item-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_update_job
            )
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemUpdateJobResponse | _D",
            _to_response(
                GetCatalogItemUpdateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_update_catalog_items_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-item-bulk-update-jobs/{job_id}",
            summary="Get Bulk Update Catalog Items Job",
            description="Get a catalog item bulk update job with the given job ID.\n\nAn `include` parameter can be provided to get the following related resource data: `items`.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_update_items_job = _deprecated_alias(
        "get_update_items_job", "get_bulk_update_catalog_items_job"
    )
    get_catalog_item_bulk_update_job = _deprecated_alias(
        "get_catalog_item_bulk_update_job", "get_bulk_update_catalog_items_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_update_catalog_items_jobs(
        self,
        *,
        fields_catalog_item_bulk_update_job: Annotated[
            list[_CatalogItemBulkUpdateJobFields] | None,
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
    ) -> GetCatalogItemUpdateJobResponseCollection | _D:
        """Get Bulk Update Catalog Items Jobs.

        Get all catalog item bulk update jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/catalog-item-bulk-update-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_item_bulk_update_job is not None:
            params["fields[catalog-item-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_item_bulk_update_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemUpdateJobResponseCollection | _D",
            _to_response(
                GetCatalogItemUpdateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_update_catalog_items_jobs(
        self,
        *,
        fields_catalog_item_bulk_update_job: Annotated[
            list[_CatalogItemBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemUpdateJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-item-bulk-update-jobs`, calling `get_bulk_update_catalog_items_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_update_catalog_items_jobs(
                fields_catalog_item_bulk_update_job=fields_catalog_item_bulk_update_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_update_catalog_items_jobs_items(
        self,
        *,
        fields_catalog_item_bulk_update_job: Annotated[
            list[_CatalogItemBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogItemUpdateJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-item-bulk-update-jobs`, across pages: the
        items of each page `iter_bulk_update_catalog_items_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_update_catalog_items_jobs`).
        """
        async for page in self.iter_bulk_update_catalog_items_jobs(
            fields_catalog_item_bulk_update_job=fields_catalog_item_bulk_update_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_update_catalog_items_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-item-bulk-update-jobs",
            summary="Get Bulk Update Catalog Items Jobs",
            description="Get all catalog item bulk update jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_update_items_jobs = _deprecated_alias(
        "get_update_items_jobs", "get_bulk_update_catalog_items_jobs"
    )
    get_catalog_item_bulk_update_jobs = _deprecated_alias(
        "get_catalog_item_bulk_update_jobs", "get_bulk_update_catalog_items_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_update_categories_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_category_bulk_update_job: Annotated[
            list[_CatalogCategoryBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["categories"]] | None,
            Field(description="Include related categories."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryUpdateJobResponse | _D:
        """Get Bulk Update Categories Job.

        Get a catalog category bulk update job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-category-bulk-update-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_update_job is not None:
            params["fields[catalog-category-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_update_job
            )
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryUpdateJobResponse | _D",
            _to_response(
                GetCatalogCategoryUpdateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_update_categories_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-category-bulk-update-jobs/{job_id}",
            summary="Get Bulk Update Categories Job",
            description="Get a catalog category bulk update job with the given job ID.\n\nAn `include` parameter can be provided to get the following related resource data: `categories`.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    get_update_categories_job = _deprecated_alias(
        "get_update_categories_job", "get_bulk_update_categories_job"
    )
    get_catalog_category_bulk_update_job = _deprecated_alias(
        "get_catalog_category_bulk_update_job", "get_bulk_update_categories_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_update_categories_jobs(
        self,
        *,
        fields_catalog_category_bulk_update_job: Annotated[
            list[_CatalogCategoryBulkUpdateJobFields] | None,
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
    ) -> GetCatalogCategoryUpdateJobResponseCollection | _D:
        """Get Bulk Update Categories Jobs.

        Get all catalog category bulk update jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-category-bulk-update-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_category_bulk_update_job is not None:
            params["fields[catalog-category-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_category_bulk_update_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryUpdateJobResponseCollection | _D",
            _to_response(
                GetCatalogCategoryUpdateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_update_categories_jobs(
        self,
        *,
        fields_catalog_category_bulk_update_job: Annotated[
            list[_CatalogCategoryBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogCategoryUpdateJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-category-bulk-update-jobs`, calling `get_bulk_update_categories_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_update_categories_jobs(
                fields_catalog_category_bulk_update_job=fields_catalog_category_bulk_update_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_update_categories_jobs_items(
        self,
        *,
        fields_catalog_category_bulk_update_job: Annotated[
            list[_CatalogCategoryBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogCategoryUpdateJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-category-bulk-update-jobs`, across pages: the
        items of each page `iter_bulk_update_categories_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_update_categories_jobs`).
        """
        async for page in self.iter_bulk_update_categories_jobs(
            fields_catalog_category_bulk_update_job=fields_catalog_category_bulk_update_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_update_categories_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-category-bulk-update-jobs",
            summary="Get Bulk Update Categories Jobs",
            description="Get all catalog category bulk update jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_update_categories_jobs = _deprecated_alias(
        "get_update_categories_jobs", "get_bulk_update_categories_jobs"
    )
    get_catalog_category_bulk_update_jobs = _deprecated_alias(
        "get_catalog_category_bulk_update_jobs", "get_bulk_update_categories_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_update_variants_job(
        self,
        job_id: Annotated[str, Field(description="ID of the job to retrieve.")],
        *,
        fields_catalog_variant_bulk_update_job: Annotated[
            list[_CatalogVariantBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogVariantUpdateJobResponse | _D:
        """Get Bulk Update Variants Job.

        Get a catalog variate bulk update job with the given job ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = f"/api/catalog-variant-bulk-update-jobs/{_path_segment(job_id)}"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_update_job is not None:
            params["fields[catalog-variant-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_update_job
            )
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantUpdateJobResponse | _D",
            _to_response(
                GetCatalogVariantUpdateJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_bulk_update_variants_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variant-bulk-update-jobs/{job_id}",
            summary="Get Bulk Update Variants Job",
            description="Get a catalog variate bulk update job with the given job ID.\n\nAn `include` parameter can be provided to get the following related resource data: `variants`.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    get_update_variants_job = _deprecated_alias(
        "get_update_variants_job", "get_bulk_update_variants_job"
    )
    get_catalog_variant_bulk_update_job = _deprecated_alias(
        "get_catalog_variant_bulk_update_job", "get_bulk_update_variants_job"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_bulk_update_variants_jobs(
        self,
        *,
        fields_catalog_variant_bulk_update_job: Annotated[
            list[_CatalogVariantBulkUpdateJobFields] | None,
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
    ) -> GetCatalogVariantUpdateJobResponseCollection | _D:
        """Get Bulk Update Variants Jobs.

        Get all catalog variant bulk update jobs.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 75/s · Steady: 750/m.
        """
        path = "/api/catalog-variant-bulk-update-jobs"
        params: dict[str, Any] = {}
        if fields_catalog_variant_bulk_update_job is not None:
            params["fields[catalog-variant-bulk-update-job]"] = ",".join(
                str(_x) for _x in fields_catalog_variant_bulk_update_job
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantUpdateJobResponseCollection | _D",
            _to_response(
                GetCatalogVariantUpdateJobResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_bulk_update_variants_jobs(
        self,
        *,
        fields_catalog_variant_bulk_update_job: Annotated[
            list[_CatalogVariantBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogVariantUpdateJobResponseCollection | _D]:
        """Iterate every page of `/api/catalog-variant-bulk-update-jobs`, calling `get_bulk_update_variants_jobs`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_bulk_update_variants_jobs(
                fields_catalog_variant_bulk_update_job=fields_catalog_variant_bulk_update_job,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_bulk_update_variants_jobs_items(
        self,
        *,
        fields_catalog_variant_bulk_update_job: Annotated[
            list[_CatalogVariantBulkUpdateJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `status`: `equals` (allowed values: `'queued'`, `'processing'`, `'complete'`, `'cancelled'`)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogVariantUpdateJobResponseResource | _D]:
        """Iterate every resource of `/api/catalog-variant-bulk-update-jobs`, across pages: the
        items of each page `iter_bulk_update_variants_jobs` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_bulk_update_variants_jobs`).
        """
        async for page in self.iter_bulk_update_variants_jobs(
            fields_catalog_variant_bulk_update_job=fields_catalog_variant_bulk_update_job,
            filter=filter,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_bulk_update_variants_jobs,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variant-bulk-update-jobs",
            summary="Get Bulk Update Variants Jobs",
            description="Get all catalog variant bulk update jobs.\n\nReturns a maximum of 100 jobs per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
            filter_schema={
                "status": {
                    "operators": ["equals"],
                    "enum": ["queued", "processing", "complete", "cancelled"],
                }
            },
        ),
    )

    get_update_variants_jobs = _deprecated_alias(
        "get_update_variants_jobs", "get_bulk_update_variants_jobs"
    )
    get_catalog_variant_bulk_update_jobs = _deprecated_alias(
        "get_catalog_variant_bulk_update_jobs", "get_bulk_update_variants_jobs"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_catalog_categories(
        self,
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryResponseCollection | _D:
        """Get Catalog Categories.

        Get all catalog categories in an account.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-categories"
        params: dict[str, Any] = {}
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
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
            "GetCatalogCategoryResponseCollection | _D",
            _to_response(
                GetCatalogCategoryResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_catalog_categories(
        self,
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogCategoryResponseCollection | _D]:
        """Iterate every page of `/api/catalog-categories`, calling `get_catalog_categories`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_catalog_categories(
                fields_catalog_category=fields_catalog_category,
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

    async def iter_catalog_categories_items(
        self,
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogCategoryResponseResource | _D]:
        """Iterate every resource of `/api/catalog-categories`, across pages: the
        items of each page `iter_catalog_categories` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_catalog_categories`).
        """
        async for page in self.iter_catalog_categories(
            fields_catalog_category=fields_catalog_category,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_catalog_categories,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-categories",
            summary="Get Catalog Categories",
            description="Get all catalog categories in an account.\n\nCatalog categories can be sorted by the following fields, in ascending and descending order: `created`\n\nCurrently, the only supported integration type is `$custom`, and the only supported catalog type is `$default`.\n\nReturns a maximum of 100 categories per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "item.id": {"operators": ["equals"]},
                "name": {"operators": ["contains"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryResponse | _D:
        """Get Catalog Category.

        Get a catalog category with the given category ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogCategoryResponse | _D",
            _to_response(
                GetCatalogCategoryResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-categories/{id}",
            summary="Get Catalog Category",
            description="Get a catalog category with the given category ID.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemResponse | _D:
        """Get Catalog Item.

        Get a specific catalog item with the given item ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-items/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogItemResponse | _D",
            _to_response(
                GetCatalogItemResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-items/{id}",
            summary="Get Catalog Item",
            description="Get a specific catalog item with the given item ID.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_catalog_items(
        self,
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemResponseCollection | _D:
        """Get Catalog Items.

        Get all catalog items in an account.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-items"
        params: dict[str, Any] = {}
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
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
            "GetCatalogItemResponseCollection | _D",
            _to_response(
                GetCatalogItemResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_catalog_items(
        self,
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemResponseCollection | _D]:
        """Iterate every page of `/api/catalog-items`, calling `get_catalog_items`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_catalog_items(
                fields_catalog_item=fields_catalog_item,
                fields_catalog_variant=fields_catalog_variant,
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

    async def iter_catalog_items_items(
        self,
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogItemResponseResource | _D]:
        """Iterate every resource of `/api/catalog-items`, across pages: the
        items of each page `iter_catalog_items` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_catalog_items`).
        """
        async for page in self.iter_catalog_items(
            fields_catalog_item=fields_catalog_item,
            fields_catalog_variant=fields_catalog_variant,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_catalog_items,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-items",
            summary="Get Catalog Items",
            description="Get all catalog items in an account.\n\nCatalog items can be sorted by the following fields, in ascending and descending order: `created`\n\nCurrently, the only supported integration type is `$custom`, and the only supported catalog type is `$default`.\n\nReturns a maximum of 100 items per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "category.id": {"operators": ["equals"]},
                "title": {"operators": ["contains"]},
                "published": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_catalog_variant(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogVariantResponse | _D:
        """Get Catalog Variant.

        Get a catalog item variant with the given variant ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-variants/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCatalogVariantResponse | _D",
            _to_response(
                GetCatalogVariantResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_catalog_variant,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variants/{id}",
            summary="Get Catalog Variant",
            description="Get a catalog item variant with the given variant ID.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_catalog_variants(
        self,
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogVariantResponseCollection | _D:
        """Get Catalog Variants.

        Get all variants in an account.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = "/api/catalog-variants"
        params: dict[str, Any] = {}
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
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
            "GetCatalogVariantResponseCollection | _D",
            _to_response(
                GetCatalogVariantResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_catalog_variants(
        self,
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogVariantResponseCollection | _D]:
        """Iterate every page of `/api/catalog-variants`, calling `get_catalog_variants`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_catalog_variants(
                fields_catalog_variant=fields_catalog_variant,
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

    async def iter_catalog_variants_items(
        self,
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogVariantResponseResource | _D]:
        """Iterate every resource of `/api/catalog-variants`, across pages: the
        items of each page `iter_catalog_variants` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_catalog_variants`).
        """
        async for page in self.iter_catalog_variants(
            fields_catalog_variant=fields_catalog_variant,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_catalog_variants,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-variants",
            summary="Get Catalog Variants",
            description="Get all variants in an account.\n\nVariants can be sorted by the following fields, in ascending and descending order: `created`\n\nCurrently, the only supported integration type is `$custom`, and the only supported catalog type is `$default`.\n\nReturns a maximum of 100 variants per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "item.id": {"operators": ["equals"]},
                "sku": {"operators": ["equals"]},
                "title": {"operators": ["contains"]},
                "published": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_categories_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryResponseCollection | _D:
        """Get Categories for Catalog Item.

        Get all catalog categories that an item with the given item ID is in.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/categories"
        params: dict[str, Any] = {}
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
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
            "GetCatalogCategoryResponseCollection | _D",
            _to_response(
                GetCatalogCategoryResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_categories_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogCategoryResponseCollection | _D]:
        """Iterate every page of `/api/catalog-items/{id}/categories`, calling `get_categories_for_catalog_item`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_categories_for_catalog_item(
                id=id,
                fields_catalog_category=fields_catalog_category,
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

    async def iter_categories_for_catalog_item_items(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogCategoryResponseResource | _D]:
        """Iterate every resource of `/api/catalog-items/{id}/categories`, across pages: the
        items of each page `iter_categories_for_catalog_item` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_categories_for_catalog_item`).
        """
        async for page in self.iter_categories_for_catalog_item(
            id=id,
            fields_catalog_category=fields_catalog_category,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_categories_for_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-items/{id}/categories",
            summary="Get Categories for Catalog Item",
            description="Get all catalog categories that an item with the given item ID is in.\n\nCatalog categories can be sorted by the following fields, in ascending and descending order: `created`\n\nReturns a maximum of 100 categories per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "item.id": {"operators": ["equals"]},
                "name": {"operators": ["contains"]},
            },
        ),
    )

    get_catalog_item_categories = _deprecated_alias(
        "get_catalog_item_categories", "get_categories_for_catalog_item"
    )

    async def get_category_ids_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemCategoriesRelationshipsResponseCollection | _D:
        """Get Category IDs for Catalog Item.

        Get all catalog categories that a particular item is in. Returns a maximum of 100 categories per request.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/relationships/categories"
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
            "GetCatalogItemCategoriesRelationshipsResponseCollection | _D",
            _to_response(
                GetCatalogItemCategoriesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_category_ids_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemCategoriesRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/catalog-items/{id}/relationships/categories`, calling `get_category_ids_for_catalog_item`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_category_ids_for_catalog_item(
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

    async def iter_category_ids_for_catalog_item_items(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `name`: `contains` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogCategoryResourceIdentifier | _D]:
        """Iterate every resource of `/api/catalog-items/{id}/relationships/categories`, across pages: the
        items of each page `iter_category_ids_for_catalog_item` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_category_ids_for_catalog_item`).
        """
        async for page in self.iter_category_ids_for_catalog_item(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_category_ids_for_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-items/{id}/relationships/categories",
            summary="Get Category IDs for Catalog Item",
            description="Get all catalog categories that a particular item is in. Returns a maximum of 100 categories per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "item.id": {"operators": ["equals"]},
                "name": {"operators": ["contains"]},
            },
        ),
    )

    get_catalog_item_relationships_categories = _deprecated_alias(
        "get_catalog_item_relationships_categories", "get_category_ids_for_catalog_item"
    )

    async def get_item_ids_for_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogCategoryItemsRelationshipsResponseCollection | _D:
        """Get Item IDs for Catalog Category.

        Get all items in the given category ID. Returns a maximum of 100 items per request.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}/relationships/items"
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
            "GetCatalogCategoryItemsRelationshipsResponseCollection | _D",
            _to_response(
                GetCatalogCategoryItemsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_item_ids_for_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogCategoryItemsRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/catalog-categories/{id}/relationships/items`, calling `get_item_ids_for_catalog_category`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_item_ids_for_catalog_category(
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

    async def iter_item_ids_for_catalog_category_items(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogItemResourceIdentifier | _D]:
        """Iterate every resource of `/api/catalog-categories/{id}/relationships/items`, across pages: the
        items of each page `iter_item_ids_for_catalog_category` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_item_ids_for_catalog_category`).
        """
        async for page in self.iter_item_ids_for_catalog_category(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_item_ids_for_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-categories/{id}/relationships/items",
            summary="Get Item IDs for Catalog Category",
            description="Get all items in the given category ID. Returns a maximum of 100 items per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "category.id": {"operators": ["equals"]},
                "title": {"operators": ["contains"]},
                "published": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    get_catalog_category_relationships_items = _deprecated_alias(
        "get_catalog_category_relationships_items", "get_item_ids_for_catalog_category"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_items_for_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemResponseCollection | _D:
        """Get Items for Catalog Category.

        Get all items in a category with the given category ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}/items"
        params: dict[str, Any] = {}
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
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
            "GetCatalogItemResponseCollection | _D",
            _to_response(
                GetCatalogItemResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_items_for_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemResponseCollection | _D]:
        """Iterate every page of `/api/catalog-categories/{id}/items`, calling `get_items_for_catalog_category`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_items_for_catalog_category(
                id=id,
                fields_catalog_item=fields_catalog_item,
                fields_catalog_variant=fields_catalog_variant,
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

    async def iter_items_for_catalog_category_items(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `category.id`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["variants"]] | None,
            Field(description="Include related variants."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogItemResponseResource | _D]:
        """Iterate every resource of `/api/catalog-categories/{id}/items`, across pages: the
        items of each page `iter_items_for_catalog_category` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_items_for_catalog_category`).
        """
        async for page in self.iter_items_for_catalog_category(
            id=id,
            fields_catalog_item=fields_catalog_item,
            fields_catalog_variant=fields_catalog_variant,
            filter=filter,
            include=include,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_items_for_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-categories/{id}/items",
            summary="Get Items for Catalog Category",
            description="Get all items in a category with the given category ID.\n\nItems can be sorted by the following fields, in ascending and descending order: `created`\n\nReturns a maximum of 100 items per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "category.id": {"operators": ["equals"]},
                "title": {"operators": ["contains"]},
                "published": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    get_catalog_category_items = _deprecated_alias(
        "get_catalog_category_items", "get_items_for_catalog_category"
    )

    async def get_variant_ids_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogItemVariantsRelationshipsResponseCollection | _D:
        """Get Variant IDs for Catalog Item.

        Get all variants related to the given item ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/relationships/variants"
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
            "GetCatalogItemVariantsRelationshipsResponseCollection | _D",
            _to_response(
                GetCatalogItemVariantsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_variant_ids_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogItemVariantsRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/catalog-items/{id}/relationships/variants`, calling `get_variant_ids_for_catalog_item`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_variant_ids_for_catalog_item(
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

    async def iter_variant_ids_for_catalog_item_items(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogVariantResourceIdentifier | _D]:
        """Iterate every resource of `/api/catalog-items/{id}/relationships/variants`, across pages: the
        items of each page `iter_variant_ids_for_catalog_item` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_variant_ids_for_catalog_item`).
        """
        async for page in self.iter_variant_ids_for_catalog_item(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_variant_ids_for_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-items/{id}/relationships/variants",
            summary="Get Variant IDs for Catalog Item",
            description="Get all variants related to the given item ID.\n\nVariants can be sorted by the following fields, in ascending and descending order: `created`\n\nReturns a maximum of 100 variants per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "item.id": {"operators": ["equals"]},
                "sku": {"operators": ["equals"]},
                "title": {"operators": ["contains"]},
                "published": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    get_catalog_item_relationships_variants = _deprecated_alias(
        "get_catalog_item_relationships_variants", "get_variant_ids_for_catalog_item"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_variants_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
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
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCatalogVariantResponseCollection | _D:
        """Get Variants for Catalog Item.

        Get all variants related to the given item ID.

        Scopes: `catalogs:read`.
        Rate limit: Burst: 350/s · Steady: 3500/m.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/variants"
        params: dict[str, Any] = {}
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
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
            "GetCatalogVariantResponseCollection | _D",
            _to_response(
                GetCatalogVariantResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_variants_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetCatalogVariantResponseCollection | _D]:
        """Iterate every page of `/api/catalog-items/{id}/variants`, calling `get_variants_for_catalog_item`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_variants_for_catalog_item(
                id=id,
                fields_catalog_variant=fields_catalog_variant,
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

    async def iter_variants_for_catalog_item_items(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        *,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `ids`: `any` (string) `item.id`: `equals` (string) `sku`: `equals` (string) `title`: `contains` (string) `published`: `equals` (boolean)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created", "-created"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[CatalogVariantResponseResource | _D]:
        """Iterate every resource of `/api/catalog-items/{id}/variants`, across pages: the
        items of each page `iter_variants_for_catalog_item` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_variants_for_catalog_item`).
        """
        async for page in self.iter_variants_for_catalog_item(
            id=id,
            fields_catalog_variant=fields_catalog_variant,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_variants_for_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/catalog-items/{id}/variants",
            summary="Get Variants for Catalog Item",
            description="Get all variants related to the given item ID.\n\nVariants can be sorted by the following fields, in ascending and descending order: `created`\n\nReturns a maximum of 100 variants per request.",
            scopes=("catalogs:read",),
            rate_limits=("Burst: 350/s", "Steady: 3500/m"),
            filter_schema={
                "ids": {"operators": ["any"]},
                "item.id": {"operators": ["equals"]},
                "sku": {"operators": ["equals"]},
                "title": {"operators": ["contains"]},
                "published": {"operators": ["equals"], "type": "bool"},
            },
        ),
    )

    get_catalog_item_variants = _deprecated_alias(
        "get_catalog_item_variants", "get_variants_for_catalog_item"
    )

    async def remove_categories_from_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogItemCategoryOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Categories from Catalog Item.

        Delete catalog category relationships for the given item ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/relationships/categories"
        payload = _build_body(
            CatalogItemCategoryOp,
            body,
            resource_type="catalog-category",
            ids=ids,
            required=True,
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_categories_from_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/catalog-items/{id}/relationships/categories",
            summary="Remove Categories from Catalog Item",
            description="Delete catalog category relationships for the given item ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    delete_catalog_item_relationships_categories = _deprecated_alias(
        "delete_catalog_item_relationships_categories",
        "remove_categories_from_catalog_item",
    )

    async def remove_items_from_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogCategoryItemOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Remove Items from Catalog Category.

        Delete item relationships for the given category ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}/relationships/items"
        payload = _build_body(
            CatalogCategoryItemOp,
            body,
            resource_type="catalog-item",
            ids=ids,
            required=True,
        )
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        remove_items_from_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/catalog-categories/{id}/relationships/items",
            summary="Remove Items from Catalog Category",
            description="Delete item relationships for the given category ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    delete_catalog_category_relationships_items = _deprecated_alias(
        "delete_catalog_category_relationships_items",
        "remove_items_from_catalog_category",
    )

    @requires_dict_responses_for_sparse_fields
    async def update_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogCategoryUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCatalogCategoryAttributes
        | CatalogCategoryUpdateQueryAttributes
        | None = None,
        relationships: UpdateCatalogCategoryRelationships | None = None,
        fields_catalog_category: Annotated[
            list[_CatalogCategoryFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchCatalogCategoryResponse | _D | None:
        """Update Catalog Category.

        Update a catalog category with the given category ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_catalog_category is not None:
            params["fields[catalog-category]"] = ",".join(
                str(_x) for _x in fields_catalog_category
            )
        payload = _build_body(
            CatalogCategoryUpdateQuery,
            body,
            resource_type="catalog-category",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"items": ("items", "catalog-item", True)},
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchCatalogCategoryResponse | _D | None",
            _to_response(
                PatchCatalogCategoryResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/catalog-categories/{id}",
            summary="Update Catalog Category",
            description="Update a catalog category with the given category ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogItemUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCatalogItemAttributes
        | CatalogItemUpdateQueryAttributes
        | None = None,
        relationships: UpdateCatalogItemRelationships | None = None,
        fields_catalog_item: Annotated[
            list[_CatalogItemFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchCatalogItemResponse | _D | None:
        """Update Catalog Item.

        Update a catalog item with the given item ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/catalog-items/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_catalog_item is not None:
            params["fields[catalog-item]"] = ",".join(
                str(_x) for _x in fields_catalog_item
            )
        payload = _build_body(
            CatalogItemUpdateQuery,
            body,
            resource_type="catalog-item",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"categories": ("categories", "catalog-category", True)},
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchCatalogItemResponse | _D | None",
            _to_response(
                PatchCatalogItemResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/catalog-items/{id}",
            summary="Update Catalog Item",
            description="Update a catalog item with the given item ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_catalog_variant(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogVariantUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCatalogVariantAttributes
        | CatalogVariantUpdateQueryAttributes
        | None = None,
        fields_catalog_variant: Annotated[
            list[_CatalogVariantFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchCatalogVariantResponse | _D | None:
        """Update Catalog Variant.

        Update a catalog item variant with the given variant ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/catalog-variants/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_catalog_variant is not None:
            params["fields[catalog-variant]"] = ",".join(
                str(_x) for _x in fields_catalog_variant
            )
        payload = _build_body(
            CatalogVariantUpdateQuery,
            body,
            resource_type="catalog-variant",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchCatalogVariantResponse | _D | None",
            _to_response(
                PatchCatalogVariantResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_catalog_variant,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/catalog-variants/{id}",
            summary="Update Catalog Variant",
            description="Update a catalog item variant with the given variant ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    async def update_categories_for_catalog_item(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogItemCategoryOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Categories for Catalog Item.

        Update catalog category relationships for the given item ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/catalog-items/{_path_segment(id)}/relationships/categories"
        payload = _build_body(
            CatalogItemCategoryOp,
            body,
            resource_type="catalog-category",
            ids=ids,
            required=True,
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_categories_for_catalog_item,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/catalog-items/{id}/relationships/categories",
            summary="Update Categories for Catalog Item",
            description="Update catalog category relationships for the given item ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    update_catalog_item_relationships_categories = _deprecated_alias(
        "update_catalog_item_relationships_categories",
        "update_categories_for_catalog_item",
    )

    async def update_items_for_catalog_category(
        self,
        id: Annotated[
            str,
            Field(
                description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`."
            ),
        ],
        body: CatalogCategoryItemOp | dict[str, Any] | None = None,
        *,
        ids: list[str] | tuple[str, ...] | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Items for Catalog Category.

        Update item relationships for the given category ID.

        Scopes: `catalogs:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the related resources' IDs as `ids=`, or the whole document as `body=`.
        """
        path = f"/api/catalog-categories/{_path_segment(id)}/relationships/items"
        payload = _build_body(
            CatalogCategoryItemOp,
            body,
            resource_type="catalog-item",
            ids=ids,
            required=True,
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_items_for_catalog_category,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/catalog-categories/{id}/relationships/items",
            summary="Update Items for Catalog Category",
            description="Update item relationships for the given category ID.",
            scopes=("catalogs:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    update_catalog_category_relationships_items = _deprecated_alias(
        "update_catalog_category_relationships_items",
        "update_items_for_catalog_category",
    )
