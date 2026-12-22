# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class CatalogCategoryCreateQueryAttributesParam(TypedDict, total=False):
    external_id: Required[str]
    name: Required[str]
    integration_type: Literal["$custom"] | None
    catalog_type: str | None


class CatalogItemResourceIdentifierParam(TypedDict, total=False):
    type: Literal["catalog-item"]
    id: Required[str]


class CatalogCategoryCreateQueryRelationshipsItemsParam(TypedDict, total=False):
    data: Required[Sequence[CatalogItemResourceIdentifierParam]]


class CatalogCategoryCreateQueryRelationshipsParam(TypedDict, total=False):
    items: CatalogCategoryCreateQueryRelationshipsItemsParam


class CatalogCategoryCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-category"]
    attributes: Required[CatalogCategoryCreateQueryAttributesParam]
    relationships: CatalogCategoryCreateQueryRelationshipsParam


class CatalogCategoryCreateJobCreateQueryCategoriesParam(TypedDict, total=False):
    """Array of catalog categories to create."""

    data: Required[Sequence[CatalogCategoryCreateQueryResourceObjectParam]]


class BulkCreateCatalogCategoriesAttributes(TypedDict, total=False):
    categories: Required[CatalogCategoryCreateJobCreateQueryCategoriesParam]


class CatalogItemCreateQueryAttributesParam(TypedDict, total=False):
    external_id: Required[str]
    integration_type: Literal["$custom"] | None
    title: Required[str]
    price: float | None
    catalog_type: str | None
    description: Required[str]
    url: Required[str]
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class CatalogCategoryResourceIdentifierParam(TypedDict, total=False):
    type: Literal["catalog-category"]
    id: Required[str]


class CatalogItemCreateQueryRelationshipsCategoriesParam(TypedDict, total=False):
    data: Required[Sequence[CatalogCategoryResourceIdentifierParam]]


class CatalogItemCreateQueryRelationshipsParam(TypedDict, total=False):
    categories: CatalogItemCreateQueryRelationshipsCategoriesParam


class CatalogItemCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-item"]
    attributes: Required[CatalogItemCreateQueryAttributesParam]
    relationships: CatalogItemCreateQueryRelationshipsParam


class CatalogItemCreateJobCreateQueryItemsParam(TypedDict, total=False):
    """Array of catalog items to create."""

    data: Required[Sequence[CatalogItemCreateQueryResourceObjectParam]]


class BulkCreateCatalogItemsAttributes(TypedDict, total=False):
    items: Required[CatalogItemCreateJobCreateQueryItemsParam]


class CatalogVariantCreateQueryAttributesParam(TypedDict, total=False):
    external_id: Required[str]
    catalog_type: str | None
    integration_type: Literal["$custom"] | None
    title: Required[str]
    description: Required[str]
    sku: Required[str]
    inventory_policy: Literal[0, 1, 2] | None
    inventory_quantity: Required[float]
    price: Required[float]
    url: Required[str]
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class CatalogItemResourceIdentifierParam2(TypedDict, total=False):
    type: Literal["catalog-item"]
    id: Required[str]


class CatalogVariantCreateQueryRelationshipsItemParam(TypedDict, total=False):
    data: Required[CatalogItemResourceIdentifierParam2]


class CatalogVariantCreateQueryRelationshipsParam(TypedDict, total=False):
    item: Required[CatalogVariantCreateQueryRelationshipsItemParam]


class CatalogVariantCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-variant"]
    attributes: Required[CatalogVariantCreateQueryAttributesParam]
    relationships: Required[CatalogVariantCreateQueryRelationshipsParam]


class CatalogVariantCreateJobCreateQueryVariantsParam(TypedDict, total=False):
    """Array of catalog variants to create."""

    data: Required[Sequence[CatalogVariantCreateQueryResourceObjectParam]]


class BulkCreateCatalogVariantsAttributes(TypedDict, total=False):
    variants: Required[CatalogVariantCreateJobCreateQueryVariantsParam]


class CatalogCategoryDeleteQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-category"]
    id: Required[str]


class CatalogCategoryDeleteJobCreateQueryCategoriesParam(TypedDict, total=False):
    """Array of catalog categories to delete."""

    data: Required[Sequence[CatalogCategoryDeleteQueryResourceObjectParam]]


class BulkDeleteCatalogCategoriesAttributes(TypedDict, total=False):
    categories: Required[CatalogCategoryDeleteJobCreateQueryCategoriesParam]


class CatalogItemDeleteQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-item"]
    id: Required[str]


class CatalogItemDeleteJobCreateQueryItemsParam(TypedDict, total=False):
    """Array of catalog items to delete."""

    data: Required[Sequence[CatalogItemDeleteQueryResourceObjectParam]]


class BulkDeleteCatalogItemsAttributes(TypedDict, total=False):
    items: Required[CatalogItemDeleteJobCreateQueryItemsParam]


class CatalogVariantDeleteQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-variant"]
    id: Required[str]


class CatalogVariantDeleteJobCreateQueryVariantsParam(TypedDict, total=False):
    """Array of catalog variants to delete."""

    data: Required[Sequence[CatalogVariantDeleteQueryResourceObjectParam]]


class BulkDeleteCatalogVariantsAttributes(TypedDict, total=False):
    variants: Required[CatalogVariantDeleteJobCreateQueryVariantsParam]


class CatalogCategoryUpdateQueryAttributesParam(TypedDict, total=False):
    name: str | None


class CatalogItemResourceIdentifierParam3(TypedDict, total=False):
    type: Literal["catalog-item"]
    id: Required[str]


class CatalogCategoryUpdateQueryRelationshipsItemsParam(TypedDict, total=False):
    data: Required[Sequence[CatalogItemResourceIdentifierParam3]]


class CatalogCategoryUpdateQueryRelationshipsParam(TypedDict, total=False):
    items: CatalogCategoryUpdateQueryRelationshipsItemsParam


class CatalogCategoryUpdateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-category"]
    id: Required[str]
    attributes: Required[CatalogCategoryUpdateQueryAttributesParam]
    relationships: CatalogCategoryUpdateQueryRelationshipsParam


class CatalogCategoryUpdateJobCreateQueryCategoriesParam(TypedDict, total=False):
    """Array of catalog categories to update."""

    data: Required[Sequence[CatalogCategoryUpdateQueryResourceObjectParam]]


class BulkUpdateCatalogCategoriesAttributes(TypedDict, total=False):
    categories: Required[CatalogCategoryUpdateJobCreateQueryCategoriesParam]


class CatalogItemUpdateQueryAttributesParam(TypedDict, total=False):
    title: str | None
    price: float | None
    description: str | None
    url: str | None
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class CatalogCategoryResourceIdentifierParam2(TypedDict, total=False):
    type: Literal["catalog-category"]
    id: Required[str]


class CatalogItemUpdateQueryRelationshipsCategoriesParam(TypedDict, total=False):
    data: Required[Sequence[CatalogCategoryResourceIdentifierParam2]]


class CatalogItemUpdateQueryRelationshipsParam(TypedDict, total=False):
    categories: CatalogItemUpdateQueryRelationshipsCategoriesParam


class CatalogItemUpdateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-item"]
    id: Required[str]
    attributes: Required[CatalogItemUpdateQueryAttributesParam]
    relationships: CatalogItemUpdateQueryRelationshipsParam


class CatalogItemUpdateJobCreateQueryItemsParam(TypedDict, total=False):
    """Array of catalog items to update."""

    data: Required[Sequence[CatalogItemUpdateQueryResourceObjectParam]]


class BulkUpdateCatalogItemsAttributes(TypedDict, total=False):
    items: Required[CatalogItemUpdateJobCreateQueryItemsParam]


class CatalogVariantUpdateQueryAttributesParam(TypedDict, total=False):
    title: str | None
    description: str | None
    sku: str | None
    inventory_policy: Literal[0, 1, 2] | None
    inventory_quantity: float | None
    price: float | None
    url: str | None
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class CatalogVariantUpdateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["catalog-variant"]
    id: Required[str]
    attributes: Required[CatalogVariantUpdateQueryAttributesParam]


class CatalogVariantUpdateJobCreateQueryVariantsParam(TypedDict, total=False):
    """Array of catalog variants to update."""

    data: Required[Sequence[CatalogVariantUpdateQueryResourceObjectParam]]


class BulkUpdateCatalogVariantsAttributes(TypedDict, total=False):
    variants: Required[CatalogVariantUpdateJobCreateQueryVariantsParam]


class ProfileIdentifierDTOResourceAttributesParam(TypedDict, total=False):
    email: str | None
    phone_number: str | None
    external_id: str | None


class ProfileIdentifierDTOResourceObjectParam(TypedDict, total=False):
    type: Literal["profile"]
    id: str | None
    attributes: Required[ProfileIdentifierDTOResourceAttributesParam]


class ServerBISSubscriptionCreateQueryProfileParam(TypedDict, total=False):
    data: Required[ProfileIdentifierDTOResourceObjectParam]


class CreateBackInStockSubscriptionAttributes(TypedDict, total=False):
    channels: Required[Sequence[Literal["EMAIL", "PUSH", "SMS", "WHATSAPP"]]]
    profile: ServerBISSubscriptionCreateQueryProfileParam | None


class CreateBackInStockSubscriptionRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    variant: Required[str]


class CreateCatalogCategoryAttributes(TypedDict, total=False):
    external_id: Required[str]
    name: Required[str]
    integration_type: Literal["$custom"] | None
    catalog_type: str | None


class CreateCatalogCategoryRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    items: list[str] | tuple[str, ...]


class CreateCatalogItemAttributes(TypedDict, total=False):
    external_id: Required[str]
    integration_type: Literal["$custom"] | None
    title: Required[str]
    price: float | None
    catalog_type: str | None
    description: Required[str]
    url: Required[str]
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class CreateCatalogItemRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    categories: list[str] | tuple[str, ...]


class CreateCatalogVariantAttributes(TypedDict, total=False):
    external_id: Required[str]
    catalog_type: str | None
    integration_type: Literal["$custom"] | None
    title: Required[str]
    description: Required[str]
    sku: Required[str]
    inventory_policy: Literal[0, 1, 2] | None
    inventory_quantity: Required[float]
    price: Required[float]
    url: Required[str]
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class CreateCatalogVariantRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    item: Required[str]


class UpdateCatalogCategoryAttributes(TypedDict, total=False):
    name: str | None


class UpdateCatalogCategoryRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    items: list[str] | tuple[str, ...]


class UpdateCatalogItemAttributes(TypedDict, total=False):
    title: str | None
    price: float | None
    description: str | None
    url: str | None
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None


class UpdateCatalogItemRelationships(TypedDict, total=False):
    """Related resources, by ID."""

    categories: list[str] | tuple[str, ...]


class UpdateCatalogVariantAttributes(TypedDict, total=False):
    title: str | None
    description: str | None
    sku: str | None
    inventory_policy: Literal[0, 1, 2] | None
    inventory_quantity: float | None
    price: float | None
    url: str | None
    image_full_url: str | None
    image_thumbnail_url: str | None
    images: list[str] | tuple[str, ...] | None
    custom_metadata: Mapping[str, Any] | None
    published: bool | None
