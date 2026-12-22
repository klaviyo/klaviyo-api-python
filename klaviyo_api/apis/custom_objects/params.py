# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class DataSourceRecordAttributesParam(TypedDict, total=False):
    record: Required[Mapping[str, Any]]


class DataSourceRecordResourceObjectParam(TypedDict, total=False):
    type: Literal["data-source-record"]
    attributes: Required[DataSourceRecordAttributesParam]


class DataSourceRecordBulkCreateJobCreateQueryDataSourceRecordsParam(
    TypedDict, total=False
):
    """The records to ingest."""

    data: Required[Sequence[DataSourceRecordResourceObjectParam]]


BulkCreateDataSourceRecordsAttributes = TypedDict(
    "BulkCreateDataSourceRecordsAttributes",
    {
        "data-source-records": "Required[DataSourceRecordBulkCreateJobCreateQueryDataSourceRecordsParam]"
    },
    total=False,
)


BulkCreateDataSourceRecordsRelationships = TypedDict(
    "BulkCreateDataSourceRecordsRelationships",
    {"data-source": "Required[str]"},
    total=False,
)


BulkDeleteObjectRecordsRelationships = TypedDict(
    "BulkDeleteObjectRecordsRelationships",
    {"object-records": "Required[list[str] | tuple[str, ...]]"},
    total=False,
)


class CreateDataSourceAttributes(TypedDict, total=False):
    title: Required[str]
    visibility: Literal["private", "shared"] | None
    description: str | None
    namespace: str | None


class DataSourceRecordCreateJobCreateQueryDataSourceRecordParam(TypedDict, total=False):
    """The records to ingest."""

    data: Required[DataSourceRecordResourceObjectParam]


CreateDataSourceRecordAttributes = TypedDict(
    "CreateDataSourceRecordAttributes",
    {
        "data-source-record": "Required[DataSourceRecordCreateJobCreateQueryDataSourceRecordParam]"
    },
    total=False,
)


CreateDataSourceRecordRelationships = TypedDict(
    "CreateDataSourceRecordRelationships", {"data-source": "Required[str]"}, total=False
)


class APISchemaPropertyParam(TypedDict, total=False):
    id: Required[int]
    name: Required[str]
    type: Required[
        Literal["boolean", "float", "int", "list_str", "string", "timestamp"]
    ]
    description: str | None


class ConstantPropertyMappingParam(TypedDict, total=False):
    id: Required[int]
    type: Required[Literal["constant"]]
    value: Required[int | float | str | bool]


class PropertySourceParam(TypedDict, total=False):
    source_id: Required[str]
    id_path: Required[str]
    data_path: Required[str]


class SimplePropertyMappingParam(TypedDict, total=False):
    id: Required[int]
    type: Required[Literal["simple"]]
    source: Required[PropertySourceParam]


class CustomObjectRelationshipSourceParam(TypedDict, total=False):
    source_id: Required[str]
    type: Required[Literal["custom-object"]]
    id_path: Required[str]
    related_id_path: Required[str]
    update_strategy: Literal["additive", "replace_from_origin"] | None


class RelatedIdPathParam(TypedDict, total=False):
    identifier_type: Required[
        Literal["anonymous", "email", "external-id", "klaviyo-id", "phone"]
    ]
    path: Required[str]


class ProfileRelationshipSourceParam(TypedDict, total=False):
    source_id: Required[str]
    type: Required[Literal["profile"]]
    id_path: Required[str]
    related_id_paths: Required[Sequence[RelatedIdPathParam]]
    update_strategy: Literal["additive", "replace_from_origin"] | None


class SimpleRelationshipMappingParam(TypedDict, total=False):
    relationship_id: Required[str]
    type: Literal["simple"]
    source: Required[
        CustomObjectRelationshipSourceParam | ProfileRelationshipSourceParam
    ]


class SourceMappingCreateQueryAttributesParam(TypedDict, total=False):
    property_mappings: (
        Sequence[ConstantPropertyMappingParam | SimplePropertyMappingParam] | None
    )
    relationship_mappings: Sequence[SimpleRelationshipMappingParam] | None


class SourceMappingCreateQueryResourceObjectParam(TypedDict, total=False):
    type: Literal["source-mapping"]
    attributes: Required[SourceMappingCreateQueryAttributesParam]


class SchemaCreateQuerySourceMappingParam(TypedDict, total=False):
    """The source mapping to create with this object schema"""

    data: Required[SourceMappingCreateQueryResourceObjectParam]


CreateObjectSchemaAttributes = TypedDict(
    "CreateObjectSchemaAttributes",
    {
        "title": "Required[str]",
        "properties": "Required[Sequence[APISchemaPropertyParam]]",
        "description": "str | None",
        "status": "Literal['active', 'draft'] | None",
        "required": "list[str] | tuple[str, ...] | None",
        "source-mapping": "SchemaCreateQuerySourceMappingParam | None",
    },
    total=False,
)


CreateObjectSchemaRelationships = TypedDict(
    "CreateObjectSchemaRelationships", {"object-type": "str"}, total=False
)


class EmbeddedSchemaSourceMappingParam(TypedDict, total=False):
    """The source mapping to create with this object schema"""

    data: Required[SourceMappingCreateQueryResourceObjectParam]


EmbeddedSchemaAttributesParam = TypedDict(
    "EmbeddedSchemaAttributesParam",
    {
        "properties": "Sequence[APISchemaPropertyParam] | None",
        "status": "Literal['active', 'draft'] | None",
        "required": "list[str] | tuple[str, ...] | None",
        "source-mapping": "EmbeddedSchemaSourceMappingParam | None",
    },
    total=False,
)


class EmbeddedObjectSchemaResourceObjectParam(TypedDict, total=False):
    type: Literal["object-schema"]
    attributes: Required[EmbeddedSchemaAttributesParam]


class TypeCreateQuerySchemaParam(TypedDict, total=False):
    """The object schema to create with this object type"""

    data: Required[EmbeddedObjectSchemaResourceObjectParam]


CreateObjectTypeAttributes = TypedDict(
    "CreateObjectTypeAttributes",
    {
        "title": "Required[str]",
        "description": "str | None",
        "visibility": "Literal['private', 'shared'] | None",
        "namespace": "str | None",
        "object-schema": "TypeCreateQuerySchemaParam | None",
    },
    total=False,
)


class UpdateObjectSchemaAttributes(TypedDict, total=False):
    title: str | None
    properties: Sequence[APISchemaPropertyParam] | None
    description: str | None
    status: Literal["active", "draft"] | None
    required: list[str] | tuple[str, ...] | None


class UpdateSourceMappingAttributes(TypedDict, total=False):
    property_mappings: (
        Sequence[ConstantPropertyMappingParam | SimplePropertyMappingParam] | None
    )
    relationship_mappings: Sequence[SimpleRelationshipMappingParam] | None
