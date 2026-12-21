from __future__ import annotations
from enum import Enum, IntEnum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class AgentHints(KlaviyoModel):
    """
    Optional hints emitted by the API for agent callers
    """

    next_steps: Annotated[
        list[str] | None,
        Field(
            description="Suggested follow-up actions for agents to take after this response"
        ),
    ] = None


class CatalogCategoryCreateJobResponseStatus(OpenStrEnum):
    """
    Status of the asynchronous job.
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class CatalogCategoryCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="The ID of the catalog category in an external system.",
            examples=["SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ]
    name: Annotated[
        str,
        Field(
            description="The name of the catalog category.",
            examples=["Sample Data Category Apparel"],
        ),
    ]
    integration_type: Annotated[
        Literal["$custom"] | None,
        Field(
            description='The integration type. Currently only "$custom" is supported.',
            examples=["$custom"],
            title="CatalogCategoryCreateQueryIntegrationType",
        ),
    ] = "$custom"
    catalog_type: Annotated[
        str | None,
        Field(
            description='The type of catalog. Currently only "$default" is supported.',
            examples=["$default"],
        ),
    ] = "$default"


class CatalogCategoryEnum(RootModel[Literal["catalog-category"]]):
    root: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")]


class CatalogCategoryResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog category in an external system.",
            examples=["SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ] = None
    name: Annotated[
        str | None,
        Field(
            description="The name of the catalog category.",
            examples=["Sample Data Category Apparel"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog category was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogCategoryResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    id: str


class CatalogCategoryUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(
            description="The name of the catalog category.",
            examples=["Sample Data Category Apparel"],
        ),
    ] = None


class CatalogItemCategoryOp(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[CatalogCategoryResourceIdentifier]


class CatalogItemCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="The ID of the catalog item in an external system.",
            examples=["SAMPLE-DATA-ITEM-1"],
        ),
    ]
    integration_type: Annotated[
        Literal["$custom"] | None,
        Field(
            description='The integration type. Currently only "$custom" is supported.',
            examples=["$custom"],
            title="CatalogItemCreateQueryIntegrationType",
        ),
    ] = "$custom"
    title: Annotated[
        str,
        Field(
            description="The title of the catalog item.",
            examples=["Ocean Blue Shirt (Sample)"],
        ),
    ]
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item, which is what gets displayed for the item when included in emails. For most price-update use cases, you will also want to update the `price` on any child variants, using the [Update Catalog Variant Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_variant).",
            examples=[42],
        ),
    ] = None
    catalog_type: Annotated[
        str | None,
        Field(
            description='The type of catalog. Currently only "$default" is supported.',
            examples=["$default"],
        ),
    ] = "$default"
    description: Annotated[
        str,
        Field(
            description="A description of the catalog item.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ]
    url: Annotated[
        str,
        Field(
            description="URL pointing to the location of the catalog item on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ]
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="CatalogItemCreateQueryCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item is published.",
            examples=[True],
        ),
    ] = True


class CatalogItemCreateQueryRelationshipsCategories(CatalogItemCategoryOp):
    pass


class CatalogItemCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    categories: Annotated[
        CatalogItemCreateQueryRelationshipsCategories | None,
        Field(title="CatalogItemCreateQueryRelationshipsCategories"),
    ] = None


class CatalogItemEnum(RootModel[Literal["catalog-item"]]):
    root: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")]


class CatalogItemResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog item in an external system.",
            examples=["SAMPLE-DATA-ITEM-1"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item.",
            examples=["Ocean Blue Shirt (Sample)"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item, which is what gets displayed for the item when included in emails. For most price-update use cases, you will also want to update the `price` on any child variants, using the [Update Catalog Variant Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_variant).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="CatalogItemResponseCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item is published.",
            examples=[True],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogItemResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    id: str


class CatalogItemUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item.",
            examples=["Ocean Blue Shirt (Sample)"],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item, which is what gets displayed for the item when included in emails. For most price-update use cases, you will also want to update the `price` on any child variants, using the [Update Catalog Variant Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_variant).",
            examples=[42],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item.",
            examples=["A description of the catalog item."],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="CatalogItemUpdateQueryCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item is published.",
            examples=[True],
        ),
    ] = None


class CatalogItemUpdateQueryRelationshipsCategories(CatalogItemCategoryOp):
    pass


class CatalogItemUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    categories: Annotated[
        CatalogItemUpdateQueryRelationshipsCategories | None,
        Field(title="CatalogItemUpdateQueryRelationshipsCategories"),
    ] = None


class CatalogItemUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1"],
        ),
    ]
    attributes: Annotated[
        CatalogItemUpdateQueryAttributes,
        Field(title="CatalogItemUpdateQueryAttributes"),
    ]
    relationships: Annotated[
        CatalogItemUpdateQueryRelationships | None,
        Field(title="CatalogItemUpdateQueryRelationships"),
    ] = None


class InventoryPolicy(IntEnum):
    """
    This field controls the visibility of this catalog item variant in product feeds/blocks. This field supports the following values:
    `1`: a product will not appear in dynamic product recommendation feeds and blocks if it is out of stock.
    `0` or `2`: a product can appear in dynamic product recommendation feeds and blocks regardless of inventory quantity.
    """

    integer_0 = 0
    integer_1 = 1
    integer_2 = 2


class CatalogVariantCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="The ID of the catalog item variant in an external system.",
            examples=["SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ]
    catalog_type: Annotated[
        str | None,
        Field(
            description='The type of catalog. Currently only "$default" is supported.',
            examples=["$default"],
        ),
    ] = "$default"
    integration_type: Annotated[
        Literal["$custom"] | None,
        Field(
            description='The integration type. Currently only "$custom" is supported.',
            examples=["$custom"],
            title="CatalogVariantCreateQueryIntegrationType",
        ),
    ] = "$custom"
    title: Annotated[
        str,
        Field(
            description="The title of the catalog item variant.",
            examples=["Ocean Blue Shirt (Sample) Variant Medium"],
        ),
    ]
    description: Annotated[
        str,
        Field(
            description="A description of the catalog item variant.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ]
    sku: Annotated[
        str,
        Field(description="The SKU of the catalog item variant.", examples=["OBS-MD"]),
    ]
    inventory_policy: Annotated[
        InventoryPolicy | None,
        Field(
            description="This field controls the visibility of this catalog item variant in product feeds/blocks. This field supports the following values:\n`1`: a product will not appear in dynamic product recommendation feeds and blocks if it is out of stock.\n`0` or `2`: a product can appear in dynamic product recommendation feeds and blocks regardless of inventory quantity.",
            examples=[2],
        ),
    ] = 0
    inventory_quantity: Annotated[
        float,
        Field(
            description="The quantity of the catalog item variant currently in stock.",
            examples=[25],
        ),
    ]
    price: Annotated[
        float,
        Field(
            description="This field can be used to set the price on the catalog item variant, which is what gets displayed for the item variant when included in emails. For most price-update use cases, you will also want to update the `price` on any parent items using the [Update Catalog Item Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_item).",
            examples=[42],
        ),
    ]
    url: Annotated[
        str,
        Field(
            description="URL pointing to the location of the catalog item variant on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ]
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item variant.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item variant.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item variant.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item variant. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="CatalogVariantCreateQueryCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item variant is published.",
            examples=[True],
        ),
    ] = True


class CatalogVariantCreateQueryRelationshipsItem(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CatalogItemResourceIdentifier, Field(title="CatalogItemResourceIdentifier")
    ]


class CatalogVariantCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    item: Annotated[
        CatalogVariantCreateQueryRelationshipsItem,
        Field(title="CatalogVariantCreateQueryRelationshipsItem"),
    ]


class CatalogVariantEnum(RootModel[Literal["catalog-variant"]]):
    root: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")]


class CatalogVariantResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog item variant in an external system.",
            examples=["SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item variant.",
            examples=["Ocean Blue Shirt (Sample) Variant Medium"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item variant.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    sku: Annotated[
        str | None,
        Field(description="The SKU of the catalog item variant.", examples=["OBS-MD"]),
    ] = None
    inventory_policy: Annotated[
        InventoryPolicy | None,
        Field(
            description="This field controls the visibility of this catalog item variant in product feeds/blocks. This field supports the following values:\n`1`: a product will not appear in dynamic product recommendation feeds and blocks if it is out of stock.\n`0` or `2`: a product can appear in dynamic product recommendation feeds and blocks regardless of inventory quantity.",
            examples=[2],
        ),
    ] = 0
    inventory_quantity: Annotated[
        float | None,
        Field(
            description="The quantity of the catalog item variant currently in stock.",
            examples=[25],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item variant, which is what gets displayed for the item variant when included in emails. For most price-update use cases, you will also want to update the `price` on any parent items using the [Update Catalog Item Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_item).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item variant on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item variant.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item variant.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item variant.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item variant. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="CatalogVariantResponseCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item variant is published.",
            examples=[True],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item  variant was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item variant was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogVariantResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    id: str


class CatalogVariantUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item variant.",
            examples=["Ocean Blue Shirt (Sample) Variant Medium"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item variant.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    sku: Annotated[
        str | None,
        Field(description="The SKU of the catalog item variant.", examples=["OBS-MD"]),
    ] = None
    inventory_policy: Annotated[
        InventoryPolicy | None,
        Field(
            description="This field controls the visibility of this catalog item variant in product feeds/blocks. This field supports the following values:\n`1`: a product will not appear in dynamic product recommendation feeds and blocks if it is out of stock.\n`0` or `2`: a product can appear in dynamic product recommendation feeds and blocks regardless of inventory quantity.",
            examples=[2],
        ),
    ] = 0
    inventory_quantity: Annotated[
        float | None,
        Field(
            description="The quantity of the catalog item variant currently in stock.",
            examples=[25],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item variant, which is what gets displayed for the item variant when included in emails. For most price-update use cases, you will also want to update the `price` on any parent items using the [Update Catalog Item Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_item).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item variant on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item variant.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item variant.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item variant.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item variant. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="CatalogVariantUpdateQueryCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item variant is published.",
            examples=[True],
        ),
    ] = None


class CatalogVariantUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ]
    attributes: Annotated[
        CatalogVariantUpdateQueryAttributes,
        Field(title="CatalogVariantUpdateQueryAttributes"),
    ]


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class ErrorSource(KlaviyoModel):
    pointer: Annotated[
        str | None,
        Field(
            description="A pointer to the source of the error in the request payload.",
            examples=["/data"],
        ),
    ] = "/data"


class Links(KlaviyoModel):
    self: str


class PatchCatalogCategoryResponseAttributes(CatalogCategoryResponseAttributes):
    pass


class PatchCatalogItemResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog item in an external system.",
            examples=["SAMPLE-DATA-ITEM-1"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item.",
            examples=["Ocean Blue Shirt (Sample)"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item, which is what gets displayed for the item when included in emails. For most price-update use cases, you will also want to update the `price` on any child variants, using the [Update Catalog Variant Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_variant).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="PatchCatalogItemResponseCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item is published.",
            examples=[True],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PatchCatalogVariantResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog item variant in an external system.",
            examples=["SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item variant.",
            examples=["Ocean Blue Shirt (Sample) Variant Medium"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item variant.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    sku: Annotated[
        str | None,
        Field(description="The SKU of the catalog item variant.", examples=["OBS-MD"]),
    ] = None
    inventory_policy: Annotated[
        InventoryPolicy | None,
        Field(
            description="This field controls the visibility of this catalog item variant in product feeds/blocks. This field supports the following values:\n`1`: a product will not appear in dynamic product recommendation feeds and blocks if it is out of stock.\n`0` or `2`: a product can appear in dynamic product recommendation feeds and blocks regardless of inventory quantity.",
            examples=[2],
        ),
    ] = 0
    inventory_quantity: Annotated[
        float | None,
        Field(
            description="The quantity of the catalog item variant currently in stock.",
            examples=[25],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item variant, which is what gets displayed for the item variant when included in emails. For most price-update use cases, you will also want to update the `price` on any parent items using the [Update Catalog Item Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_item).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item variant on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item variant.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item variant.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item variant.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item variant. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="PatchCatalogVariantResponseCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item variant is published.",
            examples=[True],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item  variant was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item variant was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogCategoryResponseAttributes(CatalogCategoryResponseAttributes):
    pass


class PostCatalogItemResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog item in an external system.",
            examples=["SAMPLE-DATA-ITEM-1"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item.",
            examples=["Ocean Blue Shirt (Sample)"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item, which is what gets displayed for the item when included in emails. For most price-update use cases, you will also want to update the `price` on any child variants, using the [Update Catalog Variant Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_variant).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="PostCatalogItemResponseCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item is published.",
            examples=[True],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogVariantResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str | None,
        Field(
            description="The ID of the catalog item variant in an external system.",
            examples=["SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of the catalog item variant.",
            examples=["Ocean Blue Shirt (Sample) Variant Medium"],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="A description of the catalog item variant.",
            examples=[
                "Ocean blue cotton shirt with a narrow collar and buttons down the front and long sleeves. Comfortable fit and titled kaleidoscope patterns."
            ],
        ),
    ] = None
    sku: Annotated[
        str | None,
        Field(description="The SKU of the catalog item variant.", examples=["OBS-MD"]),
    ] = None
    inventory_policy: Annotated[
        InventoryPolicy | None,
        Field(
            description="This field controls the visibility of this catalog item variant in product feeds/blocks. This field supports the following values:\n`1`: a product will not appear in dynamic product recommendation feeds and blocks if it is out of stock.\n`0` or `2`: a product can appear in dynamic product recommendation feeds and blocks regardless of inventory quantity.",
            examples=[2],
        ),
    ] = 0
    inventory_quantity: Annotated[
        float | None,
        Field(
            description="The quantity of the catalog item variant currently in stock.",
            examples=[25],
        ),
    ] = None
    price: Annotated[
        float | None,
        Field(
            description="This field can be used to set the price on the catalog item variant, which is what gets displayed for the item variant when included in emails. For most price-update use cases, you will also want to update the `price` on any parent items using the [Update Catalog Item Endpoint](https://developers.klaviyo.com/en/reference/update_catalog_item).",
            examples=[42],
        ),
    ] = None
    url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of the catalog item variant on your website.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    image_full_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of a full image of the catalog item variant.",
            examples=["https://via.placeholder.com/300"],
        ),
    ] = None
    image_thumbnail_url: Annotated[
        str | None,
        Field(
            description="URL pointing to the location of an image thumbnail of the catalog item variant.",
            examples=["https://via.placeholder.com/150"],
        ),
    ] = None
    images: Annotated[
        list[str] | None,
        Field(
            description="List of URLs pointing to the locations of images of the catalog item variant.",
            examples=[["https://via.placeholder.com/150"]],
        ),
    ] = None
    custom_metadata: Annotated[
        dict[str, Any] | None,
        Field(
            description="Flat JSON blob to provide custom metadata about the catalog item variant. May not exceed 100kb.",
            examples=[{"Top Pick": True}],
            title="PostCatalogVariantResponseCustomMetadata",
        ),
    ] = None
    published: Annotated[
        bool | None,
        Field(
            description="Boolean value indicating whether the catalog item variant is published.",
            examples=[True],
        ),
    ] = None
    created: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item  variant was created, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time when the catalog item variant was last updated, in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class ProfileIdentifierDTOResourceAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    email: Annotated[
        str | None,
        Field(
            description="Individual's email address",
            examples=["sarah.mason@klaviyo-demo.com"],
        ),
    ] = None
    phone_number: Annotated[
        str | None,
        Field(
            description="Individual's phone number in E.164 format",
            examples=["+15005550006"],
        ),
    ] = None
    external_id: Annotated[
        str | None,
        Field(
            description="A unique identifier used by customers to associate Klaviyo profiles with profiles in an external system, such as a point-of-sale system. Format varies based on the external system."
        ),
    ] = None


class ProfileIdentifierDTOResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")] = "profile"
    id: Annotated[
        str | None,
        Field(
            description="Primary key that uniquely identifies this profile. Generated by Klaviyo.",
            examples=["01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    attributes: Annotated[
        ProfileIdentifierDTOResourceAttributes,
        Field(title="ProfileIdentifierDTOResourceAttributes"),
    ]


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class ServerBISSubscriptionCreateQueryChannels(StrEnum):
    """
    The different channel types that a profile could subscribe to BIS notifications for
    """

    email = "EMAIL"
    push = "PUSH"
    sms = "SMS"
    whatsapp = "WHATSAPP"


class ServerBISSubscriptionCreateQueryProfile(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileIdentifierDTOResource


class ServerBISSubscriptionCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    channels: Annotated[
        list[ServerBISSubscriptionCreateQueryChannels],
        Field(
            description="The channel(s) through which the profile would like to receive the back in stock notification. This can be leveraged within a back in stock flow to notify the subscriber through their preferred channel(s).",
            examples=[["EMAIL", "SMS"]],
        ),
    ]
    profile: Annotated[
        ServerBISSubscriptionCreateQueryProfile | None,
        Field(
            examples=[
                {
                    "data": {
                        "type": "profile",
                        "attributes": {
                            "id": "01GDDKASAP8TKDDA2GRZDSVP4H",
                            "email": "sarah.mason@klaviyo-demo.com",
                            "phone_number": "+15005550006",
                            "external_id": "63f64a2b-c6bf-40c7-b81f-bed08162edbe",
                        },
                    }
                }
            ],
            title="ServerBISSubscriptionCreateQueryProfile",
        ),
    ] = None


class ServerBISSubscriptionCreateQueryRelationshipsVariant(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        CatalogVariantResourceIdentifier,
        Field(title="CatalogVariantResourceIdentifier"),
    ]


class ServerBISSubscriptionCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    variant: Annotated[
        ServerBISSubscriptionCreateQueryRelationshipsVariant,
        Field(title="ServerBISSubscriptionCreateQueryRelationshipsVariant"),
    ]


class ServerBISSubscriptionCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["back-in-stock-subscription"],
        Field(title="BackInStockSubscriptionEnum"),
    ] = "back-in-stock-subscription"
    attributes: Annotated[
        ServerBISSubscriptionCreateQueryAttributes,
        Field(title="ServerBISSubscriptionCreateQueryAttributes"),
    ]
    relationships: Annotated[
        ServerBISSubscriptionCreateQueryRelationships,
        Field(title="ServerBISSubscriptionCreateQueryRelationships"),
    ]


class APIJobErrorPayload(KlaviyoModel):
    id: Annotated[
        str,
        Field(
            description="Unique identifier for the error.",
            examples=["e4eebb08-b055-4a6f-bb13-c8cb69c9eb94"],
        ),
    ]
    code: Annotated[
        str,
        Field(
            description="A code for classifying the error type.", examples=["invalid"]
        ),
    ]
    title: Annotated[
        str,
        Field(
            description="A high-level message about the error.",
            examples=["Invalid input"],
        ),
    ]
    detail: Annotated[
        str,
        Field(
            description="Specific details about the error.",
            examples=["The payload provided in the request is invalid."],
        ),
    ]
    source: Annotated[
        ErrorSource,
        Field(description="Additional information on the source of the error."),
    ]


class CatalogCategoryCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogCategoryCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogCategoryCreateJobResponseRelationshipsCategories(KlaviyoModel):
    data: (
        list[CatalogCategoryResponseResource | CatalogCategoryResourceIdentifier] | None
    ) = None
    links: RelationshipLinks | None = None


class CatalogCategoryCreateJobResponseRelationships(KlaviyoModel):
    categories: Annotated[
        CatalogCategoryCreateJobResponseRelationshipsCategories | None,
        Field(title="CatalogCategoryCreateJobResponseRelationshipsCategories"),
    ] = None


class CatalogCategoryCreateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-category-bulk-create-job"],
        Field(title="CatalogCategoryBulkCreateJobEnum"),
    ] = "catalog-category-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogCategoryCreateJobResponseAttributes,
        Field(title="CatalogCategoryCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogCategoryCreateJobResponseRelationships | None,
        Field(title="CatalogCategoryCreateJobResponseRelationships"),
    ] = None
    links: Links


class CatalogCategoryCreateQueryRelationshipsItems(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[CatalogItemResourceIdentifier]


class CatalogCategoryCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    items: Annotated[
        CatalogCategoryCreateQueryRelationshipsItems | None,
        Field(title="CatalogCategoryCreateQueryRelationshipsItems"),
    ] = None


class CatalogCategoryCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    attributes: Annotated[
        CatalogCategoryCreateQueryAttributes,
        Field(title="CatalogCategoryCreateQueryAttributes"),
    ]
    relationships: Annotated[
        CatalogCategoryCreateQueryRelationships | None,
        Field(title="CatalogCategoryCreateQueryRelationships"),
    ] = None


class CatalogCategoryDeleteJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogCategoryDeleteJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogCategoryDeleteJobResponseRelationshipsCategories(
    CatalogCategoryCreateJobResponseRelationshipsCategories
):
    pass


class CatalogCategoryDeleteJobResponseRelationships(KlaviyoModel):
    categories: Annotated[
        CatalogCategoryDeleteJobResponseRelationshipsCategories | None,
        Field(title="CatalogCategoryDeleteJobResponseRelationshipsCategories"),
    ] = None


class CatalogCategoryDeleteJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-category-bulk-delete-job"],
        Field(title="CatalogCategoryBulkDeleteJobEnum"),
    ] = "catalog-category-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogCategoryDeleteJobResponseAttributes,
        Field(title="CatalogCategoryDeleteJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogCategoryDeleteJobResponseRelationships | None,
        Field(title="CatalogCategoryDeleteJobResponseRelationships"),
    ] = None
    links: Links


class CatalogCategoryDeleteQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ]


class CatalogCategoryItemOp(CatalogCategoryCreateQueryRelationshipsItems):
    pass


class CatalogCategoryResponseRelationshipsItems(KlaviyoModel):
    data: list[CatalogItemResponseResource | CatalogItemResourceIdentifier] | None = (
        None
    )
    links: RelationshipLinks | None = None


class CatalogCategoryResponseRelationships(KlaviyoModel):
    items: Annotated[
        CatalogCategoryResponseRelationshipsItems | None,
        Field(title="CatalogCategoryResponseRelationshipsItems"),
    ] = None


class CatalogCategoryResponseResource(KlaviyoModel):
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ]
    attributes: Annotated[
        CatalogCategoryResponseAttributes,
        Field(title="CatalogCategoryResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogCategoryResponseRelationships | None,
        Field(title="CatalogCategoryResponseRelationships"),
    ] = None
    links: Links


class CatalogCategoryUpdateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogCategoryUpdateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogCategoryUpdateJobResponseRelationshipsCategories(
    CatalogCategoryCreateJobResponseRelationshipsCategories
):
    pass


class CatalogCategoryUpdateJobResponseRelationships(KlaviyoModel):
    categories: Annotated[
        CatalogCategoryUpdateJobResponseRelationshipsCategories | None,
        Field(title="CatalogCategoryUpdateJobResponseRelationshipsCategories"),
    ] = None


class CatalogCategoryUpdateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-category-bulk-update-job"],
        Field(title="CatalogCategoryBulkUpdateJobEnum"),
    ] = "catalog-category-bulk-update-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogCategoryUpdateJobResponseAttributes,
        Field(title="CatalogCategoryUpdateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogCategoryUpdateJobResponseRelationships | None,
        Field(title="CatalogCategoryUpdateJobResponseRelationships"),
    ] = None
    links: Links


class CatalogCategoryUpdateQueryRelationshipsItems(
    CatalogCategoryCreateQueryRelationshipsItems
):
    pass


class CatalogCategoryUpdateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    items: Annotated[
        CatalogCategoryUpdateQueryRelationshipsItems | None,
        Field(title="CatalogCategoryUpdateQueryRelationshipsItems"),
    ] = None


class CatalogCategoryUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ]
    attributes: Annotated[
        CatalogCategoryUpdateQueryAttributes,
        Field(title="CatalogCategoryUpdateQueryAttributes"),
    ]
    relationships: Annotated[
        CatalogCategoryUpdateQueryRelationships | None,
        Field(title="CatalogCategoryUpdateQueryRelationships"),
    ] = None


class CatalogItemCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogItemCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogItemCreateJobResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class CatalogItemCreateJobResponseRelationships(KlaviyoModel):
    items: Annotated[
        CatalogItemCreateJobResponseRelationshipsItems | None,
        Field(title="CatalogItemCreateJobResponseRelationshipsItems"),
    ] = None


class CatalogItemCreateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-item-bulk-create-job"],
        Field(title="CatalogItemBulkCreateJobEnum"),
    ] = "catalog-item-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogItemCreateJobResponseAttributes,
        Field(title="CatalogItemCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogItemCreateJobResponseRelationships | None,
        Field(title="CatalogItemCreateJobResponseRelationships"),
    ] = None
    links: Links


class CatalogItemCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    attributes: Annotated[
        CatalogItemCreateQueryAttributes,
        Field(title="CatalogItemCreateQueryAttributes"),
    ]
    relationships: Annotated[
        CatalogItemCreateQueryRelationships | None,
        Field(title="CatalogItemCreateQueryRelationships"),
    ] = None


class CatalogItemDeleteJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogItemDeleteJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogItemDeleteJobResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class CatalogItemDeleteJobResponseRelationships(KlaviyoModel):
    items: Annotated[
        CatalogItemDeleteJobResponseRelationshipsItems | None,
        Field(title="CatalogItemDeleteJobResponseRelationshipsItems"),
    ] = None


class CatalogItemDeleteJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-item-bulk-delete-job"],
        Field(title="CatalogItemBulkDeleteJobEnum"),
    ] = "catalog-item-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogItemDeleteJobResponseAttributes,
        Field(title="CatalogItemDeleteJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogItemDeleteJobResponseRelationships | None,
        Field(title="CatalogItemDeleteJobResponseRelationships"),
    ] = None
    links: Links


class CatalogItemDeleteQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1"],
        ),
    ]


class CatalogItemResponseRelationshipsVariants(KlaviyoModel):
    data: (
        list[CatalogVariantResponseResource | CatalogVariantResourceIdentifier] | None
    ) = None
    links: RelationshipLinks | None = None


class CatalogItemResponseRelationships(KlaviyoModel):
    variants: Annotated[
        CatalogItemResponseRelationshipsVariants | None,
        Field(title="CatalogItemResponseRelationshipsVariants"),
    ] = None


class CatalogItemResponseResource(KlaviyoModel):
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1"],
        ),
    ]
    attributes: Annotated[
        CatalogItemResponseAttributes, Field(title="CatalogItemResponseAttributes")
    ]
    relationships: Annotated[
        CatalogItemResponseRelationships | None,
        Field(title="CatalogItemResponseRelationships"),
    ] = None
    links: Links


class CatalogItemUpdateJobCreateQueryItems(KlaviyoModel):
    """
    Array of catalog items to update.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogItemUpdateQueryResource]


class CatalogItemUpdateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    items: Annotated[
        CatalogItemUpdateJobCreateQueryItems,
        Field(
            description="Array of catalog items to update.",
            title="CatalogItemUpdateJobCreateQueryItems",
        ),
    ]


class CatalogItemUpdateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-item-bulk-update-job"],
        Field(title="CatalogItemBulkUpdateJobEnum"),
    ] = "catalog-item-bulk-update-job"
    attributes: Annotated[
        CatalogItemUpdateJobCreateQueryAttributes,
        Field(title="CatalogItemUpdateJobCreateQueryAttributes"),
    ]


class CatalogItemUpdateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogItemUpdateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogItemUpdateJobResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class CatalogItemUpdateJobResponseRelationships(KlaviyoModel):
    items: Annotated[
        CatalogItemUpdateJobResponseRelationshipsItems | None,
        Field(title="CatalogItemUpdateJobResponseRelationshipsItems"),
    ] = None


class CatalogItemUpdateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-item-bulk-update-job"],
        Field(title="CatalogItemBulkUpdateJobEnum"),
    ] = "catalog-item-bulk-update-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogItemUpdateJobResponseAttributes,
        Field(title="CatalogItemUpdateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogItemUpdateJobResponseRelationships | None,
        Field(title="CatalogItemUpdateJobResponseRelationships"),
    ] = None
    links: Links


class CatalogItemUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogItemUpdateQueryResource


class CatalogVariantCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogVariantCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogVariantCreateJobResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class CatalogVariantCreateJobResponseRelationships(KlaviyoModel):
    variants: Annotated[
        CatalogVariantCreateJobResponseRelationshipsVariants | None,
        Field(title="CatalogVariantCreateJobResponseRelationshipsVariants"),
    ] = None


class CatalogVariantCreateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-variant-bulk-create-job"],
        Field(title="CatalogVariantBulkCreateJobEnum"),
    ] = "catalog-variant-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogVariantCreateJobResponseAttributes,
        Field(title="CatalogVariantCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogVariantCreateJobResponseRelationships | None,
        Field(title="CatalogVariantCreateJobResponseRelationships"),
    ] = None
    links: Links


class CatalogVariantCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    attributes: Annotated[
        CatalogVariantCreateQueryAttributes,
        Field(title="CatalogVariantCreateQueryAttributes"),
    ]
    relationships: Annotated[
        CatalogVariantCreateQueryRelationships,
        Field(title="CatalogVariantCreateQueryRelationships"),
    ]


class CatalogVariantDeleteJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogVariantDeleteJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogVariantDeleteJobResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class CatalogVariantDeleteJobResponseRelationships(KlaviyoModel):
    variants: Annotated[
        CatalogVariantDeleteJobResponseRelationshipsVariants | None,
        Field(title="CatalogVariantDeleteJobResponseRelationshipsVariants"),
    ] = None


class CatalogVariantDeleteJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-variant-bulk-delete-job"],
        Field(title="CatalogVariantBulkDeleteJobEnum"),
    ] = "catalog-variant-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogVariantDeleteJobResponseAttributes,
        Field(title="CatalogVariantDeleteJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogVariantDeleteJobResponseRelationships | None,
        Field(title="CatalogVariantDeleteJobResponseRelationships"),
    ] = None
    links: Links


class CatalogVariantDeleteQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ]


class CatalogVariantResponseRelationshipsItem(KlaviyoModel):
    data: Annotated[
        CatalogItemResponseResource | CatalogItemResourceIdentifier | None,
        Field(title="CatalogItemResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class CatalogVariantResponseRelationships(KlaviyoModel):
    item: Annotated[
        CatalogVariantResponseRelationshipsItem | None,
        Field(title="CatalogVariantResponseRelationshipsItem"),
    ] = None


class CatalogVariantResponseResource(KlaviyoModel):
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ]
    attributes: Annotated[
        CatalogVariantResponseAttributes,
        Field(title="CatalogVariantResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogVariantResponseRelationships | None,
        Field(title="CatalogVariantResponseRelationships"),
    ] = None
    links: Links


class CatalogVariantUpdateJobCreateQueryVariants(KlaviyoModel):
    """
    Array of catalog variants to update.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogVariantUpdateQueryResource]


class CatalogVariantUpdateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    variants: Annotated[
        CatalogVariantUpdateJobCreateQueryVariants,
        Field(
            description="Array of catalog variants to update.",
            title="CatalogVariantUpdateJobCreateQueryVariants",
        ),
    ]


class CatalogVariantUpdateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-variant-bulk-update-job"],
        Field(title="CatalogVariantBulkUpdateJobEnum"),
    ] = "catalog-variant-bulk-update-job"
    attributes: Annotated[
        CatalogVariantUpdateJobCreateQueryAttributes,
        Field(title="CatalogVariantUpdateJobCreateQueryAttributes"),
    ]


class CatalogVariantUpdateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CatalogVariantUpdateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CatalogVariantUpdateJobResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class CatalogVariantUpdateJobResponseRelationships(KlaviyoModel):
    variants: Annotated[
        CatalogVariantUpdateJobResponseRelationshipsVariants | None,
        Field(title="CatalogVariantUpdateJobResponseRelationshipsVariants"),
    ] = None


class CatalogVariantUpdateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["catalog-variant-bulk-update-job"],
        Field(title="CatalogVariantBulkUpdateJobEnum"),
    ] = "catalog-variant-bulk-update-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CatalogVariantUpdateJobResponseAttributes,
        Field(title="CatalogVariantUpdateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CatalogVariantUpdateJobResponseRelationships | None,
        Field(title="CatalogVariantUpdateJobResponseRelationships"),
    ] = None
    links: Links


class CatalogVariantUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogVariantUpdateQueryResource


class GetCatalogCategoryCreateJobResponseCollection(KlaviyoModel):
    data: list[CatalogCategoryCreateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryCreateJobResponse(KlaviyoModel):
    data: CatalogCategoryCreateJobResponseResource
    included: list[CatalogCategoryResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryDeleteJobResponse(KlaviyoModel):
    data: CatalogCategoryDeleteJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryDeleteJobResponseCollection(KlaviyoModel):
    data: list[CatalogCategoryDeleteJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryItemsRelationshipsResponseCollection(KlaviyoModel):
    data: list[CatalogItemResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryResponse(KlaviyoModel):
    data: CatalogCategoryResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryResponseCollection(KlaviyoModel):
    data: list[CatalogCategoryResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryUpdateJobResponseCollection(KlaviyoModel):
    data: list[CatalogCategoryUpdateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogCategoryUpdateJobResponse(KlaviyoModel):
    data: CatalogCategoryUpdateJobResponseResource
    included: list[CatalogCategoryResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemCategoriesRelationshipsResponseCollection(KlaviyoModel):
    data: list[CatalogCategoryResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemCreateJobResponseCollection(KlaviyoModel):
    data: list[CatalogItemCreateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemCreateJobResponse(KlaviyoModel):
    data: CatalogItemCreateJobResponseResource
    included: list[CatalogItemResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemDeleteJobResponse(KlaviyoModel):
    data: CatalogItemDeleteJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemDeleteJobResponseCollection(KlaviyoModel):
    data: list[CatalogItemDeleteJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemResponseCollection(KlaviyoModel):
    data: list[CatalogItemResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[CatalogVariantResponseResource] | None = None


class GetCatalogItemResponse(KlaviyoModel):
    data: CatalogItemResponseResource
    included: list[CatalogVariantResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemUpdateJobResponseCollection(KlaviyoModel):
    data: list[CatalogItemUpdateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemUpdateJobResponse(KlaviyoModel):
    data: CatalogItemUpdateJobResponseResource
    included: list[CatalogItemResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogItemVariantsRelationshipsResponseCollection(KlaviyoModel):
    data: list[CatalogVariantResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantCreateJobResponseCollection(KlaviyoModel):
    data: list[CatalogVariantCreateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantCreateJobResponse(KlaviyoModel):
    data: CatalogVariantCreateJobResponseResource
    included: list[CatalogVariantResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantDeleteJobResponse(KlaviyoModel):
    data: CatalogVariantDeleteJobResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantDeleteJobResponseCollection(KlaviyoModel):
    data: list[CatalogVariantDeleteJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantResponse(KlaviyoModel):
    data: CatalogVariantResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantResponseCollection(KlaviyoModel):
    data: list[CatalogVariantResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantUpdateJobResponseCollection(KlaviyoModel):
    data: list[CatalogVariantUpdateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCatalogVariantUpdateJobResponse(KlaviyoModel):
    data: CatalogVariantUpdateJobResponseResource
    included: list[CatalogVariantResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchCatalogCategoryResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class PatchCatalogCategoryResponseRelationships(KlaviyoModel):
    items: Annotated[
        PatchCatalogCategoryResponseRelationshipsItems | None,
        Field(title="PatchCatalogCategoryResponseRelationshipsItems"),
    ] = None


class PatchCatalogCategoryResponseData(KlaviyoModel):
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ]
    attributes: Annotated[
        PatchCatalogCategoryResponseAttributes,
        Field(title="PatchCatalogCategoryResponseAttributes"),
    ]
    relationships: Annotated[
        PatchCatalogCategoryResponseRelationships | None,
        Field(title="PatchCatalogCategoryResponseRelationships"),
    ] = None
    links: Links


class PatchCatalogCategoryResponse(KlaviyoModel):
    data: Annotated[
        PatchCatalogCategoryResponseData,
        Field(title="PatchCatalogCategoryResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchCatalogItemResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class PatchCatalogItemResponseRelationships(KlaviyoModel):
    variants: Annotated[
        PatchCatalogItemResponseRelationshipsVariants | None,
        Field(title="PatchCatalogItemResponseRelationshipsVariants"),
    ] = None


class PatchCatalogItemResponseData(KlaviyoModel):
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1"],
        ),
    ]
    attributes: Annotated[
        PatchCatalogItemResponseAttributes,
        Field(title="PatchCatalogItemResponseAttributes"),
    ]
    relationships: Annotated[
        PatchCatalogItemResponseRelationships | None,
        Field(title="PatchCatalogItemResponseRelationships"),
    ] = None
    links: Links


class PatchCatalogItemResponse(KlaviyoModel):
    data: Annotated[
        PatchCatalogItemResponseData, Field(title="PatchCatalogItemResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchCatalogVariantResponseRelationshipsItem(
    CatalogVariantResponseRelationshipsItem
):
    pass


class PatchCatalogVariantResponseRelationships(KlaviyoModel):
    item: Annotated[
        PatchCatalogVariantResponseRelationshipsItem | None,
        Field(title="PatchCatalogVariantResponseRelationshipsItem"),
    ] = None


class PatchCatalogVariantResponseData(KlaviyoModel):
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ]
    attributes: Annotated[
        PatchCatalogVariantResponseAttributes,
        Field(title="PatchCatalogVariantResponseAttributes"),
    ]
    relationships: Annotated[
        PatchCatalogVariantResponseRelationships | None,
        Field(title="PatchCatalogVariantResponseRelationships"),
    ] = None
    links: Links


class PatchCatalogVariantResponse(KlaviyoModel):
    data: Annotated[
        PatchCatalogVariantResponseData, Field(title="PatchCatalogVariantResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogCategoryCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogCategoryCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogCategoryCreateJobResponseRelationshipsCategories(
    CatalogCategoryCreateJobResponseRelationshipsCategories
):
    pass


class PostCatalogCategoryCreateJobResponseRelationships(KlaviyoModel):
    categories: Annotated[
        PostCatalogCategoryCreateJobResponseRelationshipsCategories | None,
        Field(title="PostCatalogCategoryCreateJobResponseRelationshipsCategories"),
    ] = None


class PostCatalogCategoryCreateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-category-bulk-create-job"],
        Field(title="CatalogCategoryBulkCreateJobEnum"),
    ] = "catalog-category-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogCategoryCreateJobResponseAttributes,
        Field(title="PostCatalogCategoryCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogCategoryCreateJobResponseRelationships | None,
        Field(title="PostCatalogCategoryCreateJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogCategoryCreateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogCategoryCreateJobResponseData,
        Field(title="PostCatalogCategoryCreateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogCategoryDeleteJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogCategoryDeleteJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogCategoryDeleteJobResponseRelationshipsCategories(
    CatalogCategoryCreateJobResponseRelationshipsCategories
):
    pass


class PostCatalogCategoryDeleteJobResponseRelationships(KlaviyoModel):
    categories: Annotated[
        PostCatalogCategoryDeleteJobResponseRelationshipsCategories | None,
        Field(title="PostCatalogCategoryDeleteJobResponseRelationshipsCategories"),
    ] = None


class PostCatalogCategoryDeleteJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-category-bulk-delete-job"],
        Field(title="CatalogCategoryBulkDeleteJobEnum"),
    ] = "catalog-category-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogCategoryDeleteJobResponseAttributes,
        Field(title="PostCatalogCategoryDeleteJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogCategoryDeleteJobResponseRelationships | None,
        Field(title="PostCatalogCategoryDeleteJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogCategoryDeleteJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogCategoryDeleteJobResponseData,
        Field(title="PostCatalogCategoryDeleteJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogCategoryResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class PostCatalogCategoryResponseRelationships(KlaviyoModel):
    items: Annotated[
        PostCatalogCategoryResponseRelationshipsItems | None,
        Field(title="PostCatalogCategoryResponseRelationshipsItems"),
    ] = None


class PostCatalogCategoryResponseData(KlaviyoModel):
    type: Annotated[Literal["catalog-category"], Field(title="CatalogCategoryEnum")] = (
        "catalog-category"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog category ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-CATEGORY-APPAREL"],
        ),
    ]
    attributes: Annotated[
        PostCatalogCategoryResponseAttributes,
        Field(title="PostCatalogCategoryResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogCategoryResponseRelationships | None,
        Field(title="PostCatalogCategoryResponseRelationships"),
    ] = None
    links: Links


class PostCatalogCategoryResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogCategoryResponseData, Field(title="PostCatalogCategoryResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogCategoryUpdateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogCategoryUpdateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogCategoryUpdateJobResponseRelationshipsCategories(
    CatalogCategoryCreateJobResponseRelationshipsCategories
):
    pass


class PostCatalogCategoryUpdateJobResponseRelationships(KlaviyoModel):
    categories: Annotated[
        PostCatalogCategoryUpdateJobResponseRelationshipsCategories | None,
        Field(title="PostCatalogCategoryUpdateJobResponseRelationshipsCategories"),
    ] = None


class PostCatalogCategoryUpdateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-category-bulk-update-job"],
        Field(title="CatalogCategoryBulkUpdateJobEnum"),
    ] = "catalog-category-bulk-update-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogCategoryUpdateJobResponseAttributes,
        Field(title="PostCatalogCategoryUpdateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogCategoryUpdateJobResponseRelationships | None,
        Field(title="PostCatalogCategoryUpdateJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogCategoryUpdateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogCategoryUpdateJobResponseData,
        Field(title="PostCatalogCategoryUpdateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogItemCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogItemCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogItemCreateJobResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class PostCatalogItemCreateJobResponseRelationships(KlaviyoModel):
    items: Annotated[
        PostCatalogItemCreateJobResponseRelationshipsItems | None,
        Field(title="PostCatalogItemCreateJobResponseRelationshipsItems"),
    ] = None


class PostCatalogItemCreateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-item-bulk-create-job"],
        Field(title="CatalogItemBulkCreateJobEnum"),
    ] = "catalog-item-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogItemCreateJobResponseAttributes,
        Field(title="PostCatalogItemCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogItemCreateJobResponseRelationships | None,
        Field(title="PostCatalogItemCreateJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogItemCreateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogItemCreateJobResponseData,
        Field(title="PostCatalogItemCreateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogItemDeleteJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogItemDeleteJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogItemDeleteJobResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class PostCatalogItemDeleteJobResponseRelationships(KlaviyoModel):
    items: Annotated[
        PostCatalogItemDeleteJobResponseRelationshipsItems | None,
        Field(title="PostCatalogItemDeleteJobResponseRelationshipsItems"),
    ] = None


class PostCatalogItemDeleteJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-item-bulk-delete-job"],
        Field(title="CatalogItemBulkDeleteJobEnum"),
    ] = "catalog-item-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogItemDeleteJobResponseAttributes,
        Field(title="PostCatalogItemDeleteJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogItemDeleteJobResponseRelationships | None,
        Field(title="PostCatalogItemDeleteJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogItemDeleteJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogItemDeleteJobResponseData,
        Field(title="PostCatalogItemDeleteJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogItemResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class PostCatalogItemResponseRelationships(KlaviyoModel):
    variants: Annotated[
        PostCatalogItemResponseRelationshipsVariants | None,
        Field(title="PostCatalogItemResponseRelationshipsVariants"),
    ] = None


class PostCatalogItemResponseData(KlaviyoModel):
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")] = (
        "catalog-item"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog item ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1"],
        ),
    ]
    attributes: Annotated[
        PostCatalogItemResponseAttributes,
        Field(title="PostCatalogItemResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogItemResponseRelationships | None,
        Field(title="PostCatalogItemResponseRelationships"),
    ] = None
    links: Links


class PostCatalogItemResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogItemResponseData, Field(title="PostCatalogItemResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogItemUpdateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogItemUpdateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogItemUpdateJobResponseRelationshipsItems(
    CatalogCategoryResponseRelationshipsItems
):
    pass


class PostCatalogItemUpdateJobResponseRelationships(KlaviyoModel):
    items: Annotated[
        PostCatalogItemUpdateJobResponseRelationshipsItems | None,
        Field(title="PostCatalogItemUpdateJobResponseRelationshipsItems"),
    ] = None


class PostCatalogItemUpdateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-item-bulk-update-job"],
        Field(title="CatalogItemBulkUpdateJobEnum"),
    ] = "catalog-item-bulk-update-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogItemUpdateJobResponseAttributes,
        Field(title="PostCatalogItemUpdateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogItemUpdateJobResponseRelationships | None,
        Field(title="PostCatalogItemUpdateJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogItemUpdateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogItemUpdateJobResponseData,
        Field(title="PostCatalogItemUpdateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogVariantCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogVariantCreateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogVariantCreateJobResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class PostCatalogVariantCreateJobResponseRelationships(KlaviyoModel):
    variants: Annotated[
        PostCatalogVariantCreateJobResponseRelationshipsVariants | None,
        Field(title="PostCatalogVariantCreateJobResponseRelationshipsVariants"),
    ] = None


class PostCatalogVariantCreateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-variant-bulk-create-job"],
        Field(title="CatalogVariantBulkCreateJobEnum"),
    ] = "catalog-variant-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogVariantCreateJobResponseAttributes,
        Field(title="PostCatalogVariantCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogVariantCreateJobResponseRelationships | None,
        Field(title="PostCatalogVariantCreateJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogVariantCreateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogVariantCreateJobResponseData,
        Field(title="PostCatalogVariantCreateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogVariantDeleteJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogVariantDeleteJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogVariantDeleteJobResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class PostCatalogVariantDeleteJobResponseRelationships(KlaviyoModel):
    variants: Annotated[
        PostCatalogVariantDeleteJobResponseRelationshipsVariants | None,
        Field(title="PostCatalogVariantDeleteJobResponseRelationshipsVariants"),
    ] = None


class PostCatalogVariantDeleteJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-variant-bulk-delete-job"],
        Field(title="CatalogVariantBulkDeleteJobEnum"),
    ] = "catalog-variant-bulk-delete-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogVariantDeleteJobResponseAttributes,
        Field(title="PostCatalogVariantDeleteJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogVariantDeleteJobResponseRelationships | None,
        Field(title="PostCatalogVariantDeleteJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogVariantDeleteJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogVariantDeleteJobResponseData,
        Field(title="PostCatalogVariantDeleteJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogVariantResponseRelationshipsItem(
    CatalogVariantResponseRelationshipsItem
):
    pass


class PostCatalogVariantResponseRelationships(KlaviyoModel):
    item: Annotated[
        PostCatalogVariantResponseRelationshipsItem | None,
        Field(title="PostCatalogVariantResponseRelationshipsItem"),
    ] = None


class PostCatalogVariantResponseData(KlaviyoModel):
    type: Annotated[Literal["catalog-variant"], Field(title="CatalogVariantEnum")] = (
        "catalog-variant"
    )
    id: Annotated[
        str,
        Field(
            description="The catalog variant ID is a compound ID (string), with format: `{integration}:::{catalog}:::{external_id}`. Currently, the only supported integration type is `$custom`, and the only supported catalog is `$default`.",
            examples=["$custom:::$default:::SAMPLE-DATA-ITEM-1-VARIANT-MEDIUM"],
        ),
    ]
    attributes: Annotated[
        PostCatalogVariantResponseAttributes,
        Field(title="PostCatalogVariantResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogVariantResponseRelationships | None,
        Field(title="PostCatalogVariantResponseRelationships"),
    ] = None
    links: Links


class PostCatalogVariantResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogVariantResponseData, Field(title="PostCatalogVariantResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCatalogVariantUpdateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CatalogCategoryCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCatalogVariantUpdateJobResponseStatus",
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time the job was created in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    total_count: Annotated[
        int,
        Field(
            description="The total number of operations to be processed by the job. See `completed_count` for the job's current progress.",
            examples=[10],
        ),
    ]
    completed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have been completed by the job.",
            examples=[9],
        ),
    ] = 0
    failed_count: Annotated[
        int | None,
        Field(
            description="The total number of operations that have failed as part of the job.",
            examples=[1],
        ),
    ] = 0
    completed_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job was completed in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    errors: Annotated[
        list[APIJobErrorPayload] | None,
        Field(
            description="Array of errors encountered during the processing of the job."
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="Date and time the job expires in ISO 8601 format (YYYY-MM-DDTHH:MM:SS.mmmmmm).",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class PostCatalogVariantUpdateJobResponseRelationshipsVariants(
    CatalogItemResponseRelationshipsVariants
):
    pass


class PostCatalogVariantUpdateJobResponseRelationships(KlaviyoModel):
    variants: Annotated[
        PostCatalogVariantUpdateJobResponseRelationshipsVariants | None,
        Field(title="PostCatalogVariantUpdateJobResponseRelationshipsVariants"),
    ] = None


class PostCatalogVariantUpdateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["catalog-variant-bulk-update-job"],
        Field(title="CatalogVariantBulkUpdateJobEnum"),
    ] = "catalog-variant-bulk-update-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCatalogVariantUpdateJobResponseAttributes,
        Field(title="PostCatalogVariantUpdateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCatalogVariantUpdateJobResponseRelationships | None,
        Field(title="PostCatalogVariantUpdateJobResponseRelationships"),
    ] = None
    links: Links


class PostCatalogVariantUpdateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCatalogVariantUpdateJobResponseData,
        Field(title="PostCatalogVariantUpdateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class ServerBISSubscriptionCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ServerBISSubscriptionCreateQueryResource


class CatalogCategoryCreateJobCreateQueryCategories(KlaviyoModel):
    """
    Array of catalog categories to create.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogCategoryCreateQueryResource]


class CatalogCategoryCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    categories: Annotated[
        CatalogCategoryCreateJobCreateQueryCategories,
        Field(
            description="Array of catalog categories to create.",
            title="CatalogCategoryCreateJobCreateQueryCategories",
        ),
    ]


class CatalogCategoryCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-category-bulk-create-job"],
        Field(title="CatalogCategoryBulkCreateJobEnum"),
    ] = "catalog-category-bulk-create-job"
    attributes: Annotated[
        CatalogCategoryCreateJobCreateQueryAttributes,
        Field(title="CatalogCategoryCreateJobCreateQueryAttributes"),
    ]


class CatalogCategoryCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogCategoryCreateQueryResource


class CatalogCategoryDeleteJobCreateQueryCategories(KlaviyoModel):
    """
    Array of catalog categories to delete.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogCategoryDeleteQueryResource]


class CatalogCategoryDeleteJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    categories: Annotated[
        CatalogCategoryDeleteJobCreateQueryCategories,
        Field(
            description="Array of catalog categories to delete.",
            title="CatalogCategoryDeleteJobCreateQueryCategories",
        ),
    ]


class CatalogCategoryDeleteJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-category-bulk-delete-job"],
        Field(title="CatalogCategoryBulkDeleteJobEnum"),
    ] = "catalog-category-bulk-delete-job"
    attributes: Annotated[
        CatalogCategoryDeleteJobCreateQueryAttributes,
        Field(title="CatalogCategoryDeleteJobCreateQueryAttributes"),
    ]


class CatalogCategoryUpdateJobCreateQueryCategories(KlaviyoModel):
    """
    Array of catalog categories to update.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogCategoryUpdateQueryResource]


class CatalogCategoryUpdateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    categories: Annotated[
        CatalogCategoryUpdateJobCreateQueryCategories,
        Field(
            description="Array of catalog categories to update.",
            title="CatalogCategoryUpdateJobCreateQueryCategories",
        ),
    ]


class CatalogCategoryUpdateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-category-bulk-update-job"],
        Field(title="CatalogCategoryBulkUpdateJobEnum"),
    ] = "catalog-category-bulk-update-job"
    attributes: Annotated[
        CatalogCategoryUpdateJobCreateQueryAttributes,
        Field(title="CatalogCategoryUpdateJobCreateQueryAttributes"),
    ]


class CatalogCategoryUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogCategoryUpdateQueryResource


class CatalogItemCreateJobCreateQueryItems(KlaviyoModel):
    """
    Array of catalog items to create.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogItemCreateQueryResource]


class CatalogItemCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    items: Annotated[
        CatalogItemCreateJobCreateQueryItems,
        Field(
            description="Array of catalog items to create.",
            title="CatalogItemCreateJobCreateQueryItems",
        ),
    ]


class CatalogItemCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-item-bulk-create-job"],
        Field(title="CatalogItemBulkCreateJobEnum"),
    ] = "catalog-item-bulk-create-job"
    attributes: Annotated[
        CatalogItemCreateJobCreateQueryAttributes,
        Field(title="CatalogItemCreateJobCreateQueryAttributes"),
    ]


class CatalogItemCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogItemCreateQueryResource


class CatalogItemDeleteJobCreateQueryItems(KlaviyoModel):
    """
    Array of catalog items to delete.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogItemDeleteQueryResource]


class CatalogItemDeleteJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    items: Annotated[
        CatalogItemDeleteJobCreateQueryItems,
        Field(
            description="Array of catalog items to delete.",
            title="CatalogItemDeleteJobCreateQueryItems",
        ),
    ]


class CatalogItemDeleteJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-item-bulk-delete-job"],
        Field(title="CatalogItemBulkDeleteJobEnum"),
    ] = "catalog-item-bulk-delete-job"
    attributes: Annotated[
        CatalogItemDeleteJobCreateQueryAttributes,
        Field(title="CatalogItemDeleteJobCreateQueryAttributes"),
    ]


class CatalogItemUpdateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogItemUpdateJobCreateQueryResource


class CatalogVariantCreateJobCreateQueryVariants(KlaviyoModel):
    """
    Array of catalog variants to create.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogVariantCreateQueryResource]


class CatalogVariantCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    variants: Annotated[
        CatalogVariantCreateJobCreateQueryVariants,
        Field(
            description="Array of catalog variants to create.",
            title="CatalogVariantCreateJobCreateQueryVariants",
        ),
    ]


class CatalogVariantCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-variant-bulk-create-job"],
        Field(title="CatalogVariantBulkCreateJobEnum"),
    ] = "catalog-variant-bulk-create-job"
    attributes: Annotated[
        CatalogVariantCreateJobCreateQueryAttributes,
        Field(title="CatalogVariantCreateJobCreateQueryAttributes"),
    ]


class CatalogVariantCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogVariantCreateQueryResource


class CatalogVariantDeleteJobCreateQueryVariants(KlaviyoModel):
    """
    Array of catalog variants to delete.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CatalogVariantDeleteQueryResource]


class CatalogVariantDeleteJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    variants: Annotated[
        CatalogVariantDeleteJobCreateQueryVariants,
        Field(
            description="Array of catalog variants to delete.",
            title="CatalogVariantDeleteJobCreateQueryVariants",
        ),
    ]


class CatalogVariantDeleteJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["catalog-variant-bulk-delete-job"],
        Field(title="CatalogVariantBulkDeleteJobEnum"),
    ] = "catalog-variant-bulk-delete-job"
    attributes: Annotated[
        CatalogVariantDeleteJobCreateQueryAttributes,
        Field(title="CatalogVariantDeleteJobCreateQueryAttributes"),
    ]


class CatalogVariantUpdateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogVariantUpdateJobCreateQueryResource


class CatalogCategoryCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogCategoryCreateJobCreateQueryResource


class CatalogCategoryDeleteJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogCategoryDeleteJobCreateQueryResource


class CatalogCategoryUpdateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogCategoryUpdateJobCreateQueryResource


class CatalogItemCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogItemCreateJobCreateQueryResource


class CatalogItemDeleteJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogItemDeleteJobCreateQueryResource


class CatalogVariantCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogVariantCreateJobCreateQueryResource


class CatalogVariantDeleteJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CatalogVariantDeleteJobCreateQueryResource
