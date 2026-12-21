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
    DataSourceCreateQuery,
    DataSourceCreateQueryAttributes,
    DataSourceRecordBulkCreateJobCreateQuery,
    DataSourceRecordBulkCreateJobCreateQueryAttributes,
    DataSourceRecordCreateJobCreateQuery,
    DataSourceRecordCreateJobCreateQueryAttributes,
    DataSourceResponseResource,
    GetDataSourceResponse,
    GetDataSourceResponseCollection,
    GetIngestionLogResponseCollection,
    GetRecordResponse,
    GetRecordResponseCollection,
    GetSchemaProfileSchemasRelationshipsResponseCollection,
    GetSchemaResponse,
    GetSchemaResponseCollection,
    GetSchemaSchemasRelationshipsResponseCollection,
    GetSchemaSourceMappingRelationshipResponse,
    GetSourceMappingResponse,
    GetTypeCurrentSchemaRelationshipResponse,
    GetTypeDraftSchemaRelationshipResponse,
    GetTypeIngestionLogsRelationshipsResponseCollection,
    GetTypeProfileTypesRelationshipsResponseCollection,
    GetTypeRecordsRelationshipsResponseCollection,
    GetTypeResponse,
    GetTypeResponseCollection,
    GetTypeSchemaVersionsRelationshipsResponseCollection,
    GetTypeTypesRelationshipsResponseCollection,
    IngestionLogResourceIdentifier,
    IngestionLogResponseResource,
    PatchSchemaResponse,
    PatchSourceMappingResponse,
    PostDataSourceResponse,
    PostSchemaResponse,
    PostTypeResponse,
    ProfileSchemaRelationshipCreateQuery,
    ProfileSchemaRelationshipDeleteQuery,
    ProfileSchemaRelationshipPartialUpdateQuery,
    RecordDeleteJobCreateQuery,
    RecordResourceIdentifier,
    RecordResponseResource,
    SchemaCreateQuery,
    SchemaCreateQueryAttributes,
    SchemaPartialUpdateQuery,
    SchemaPartialUpdateQueryAttributes,
    SchemaRelationshipCreateQuery,
    SchemaRelationshipDeleteQuery,
    SchemaRelationshipPartialUpdateQuery,
    SourceMappingPartialUpdateQuery,
    SourceMappingPartialUpdateQueryAttributes,
    TypeCreateQuery,
    TypeCreateQueryAttributes,
)

from .params import (
    BulkCreateDataSourceRecordsAttributes,
    BulkCreateDataSourceRecordsRelationships,
    BulkDeleteObjectRecordsRelationships,
    CreateDataSourceAttributes,
    CreateDataSourceRecordAttributes,
    CreateDataSourceRecordRelationships,
    CreateObjectSchemaAttributes,
    CreateObjectSchemaRelationships,
    CreateObjectTypeAttributes,
    UpdateObjectSchemaAttributes,
    UpdateSourceMappingAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_DataSourceFields = Literal["description", "id", "namespace", "title", "visibility"]
_ObjectRecordFields = Literal["id", "record_properties"]
_ObjectSchemaFields = Literal[
    "description",
    "id",
    "properties",
    "published_at",
    "required",
    "status",
    "title",
    "visibility",
]
_ObjectTypeFields = Literal[
    "created_at", "description", "id", "namespace", "status", "title", "updated_at"
]
_SourceMappingFields = Literal["id", "property_mappings", "relationship_mappings"]


class AsyncCustomObjects(Generic[_D]):
    """Klaviyo CustomObjects endpoints. Accessed as `client.CustomObjects` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def bulk_create_data_source_records(
        self,
        body: DataSourceRecordBulkCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: BulkCreateDataSourceRecordsAttributes
        | DataSourceRecordBulkCreateJobCreateQueryAttributes
        | None = None,
        relationships: BulkCreateDataSourceRecordsRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Bulk Create Data Source Records.

        Create a bulk data source record import job to create a batch of records.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/data-source-record-bulk-create-jobs"
        payload = _build_body(
            DataSourceRecordBulkCreateJobCreateQuery,
            body,
            resource_type="data-source-record-bulk-create-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"data-source": ("data-source", "data-source", False)},
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        bulk_create_data_source_records,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/data-source-record-bulk-create-jobs",
            summary="Bulk Create Data Source Records",
            description="Create a bulk data source record import job to create a batch of records.\n\nAccepts up to 500 records per request. The maximum allowed payload size is 4MB. The maximum allowed payload size per-record is 512KB.\n\nTo learn more, see our Custom Objects API overview.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 15/m"),
        ),
    )

    create_data_source_record_bulk_create_job = _deprecated_alias(
        "create_data_source_record_bulk_create_job", "bulk_create_data_source_records"
    )

    async def bulk_delete_object_records(
        self,
        body: RecordDeleteJobCreateQuery | dict[str, Any] | None = None,
        *,
        relationships: BulkDeleteObjectRecordsRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Bulk Delete Object Records.

        Delete a batch of object records.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/object-record-bulk-delete-jobs"
        payload = _build_body(
            RecordDeleteJobCreateQuery,
            body,
            resource_type="object-record-bulk-delete-job",
            relationships=relationships,
            relationship_spec={
                "object-records": ("object-records", "object-record", True)
            },
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        bulk_delete_object_records,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-record-bulk-delete-jobs",
            summary="Bulk Delete Object Records",
            description="Delete a batch of object records.\n\nAccepts up to 500 object record IDs per request. The maximum allowed payload size is 5MB.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_object_record_bulk_delete_job = _deprecated_alias(
        "create_object_record_bulk_delete_job", "bulk_delete_object_records"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_data_source(
        self,
        body: DataSourceCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateDataSourceAttributes
        | DataSourceCreateQueryAttributes
        | None = None,
        fields_data_source: Annotated[
            list[_DataSourceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostDataSourceResponse | _D | None:
        """Create Data Source.

        Create a new data source in an account

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/data-sources"
        params: dict[str, Any] = {}
        if fields_data_source is not None:
            params["fields[data-source]"] = ",".join(
                str(_x) for _x in fields_data_source
            )
        payload = _build_body(
            DataSourceCreateQuery,
            body,
            resource_type="data-source",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostDataSourceResponse | _D | None",
            _to_response(
                PostDataSourceResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_data_source,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/data-sources",
            summary="Create Data Source",
            description="Create a new data source in an account",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def create_data_source_record(
        self,
        body: DataSourceRecordCreateJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateDataSourceRecordAttributes
        | DataSourceRecordCreateJobCreateQueryAttributes
        | None = None,
        relationships: CreateDataSourceRecordRelationships | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create Data Source Record.

        Create a data source record import job to create a single record.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 75/s · Steady: 750/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/data-source-record-create-jobs"
        payload = _build_body(
            DataSourceRecordCreateJobCreateQuery,
            body,
            resource_type="data-source-record-create-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"data-source": ("data-source", "data-source", False)},
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_data_source_record,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/data-source-record-create-jobs",
            summary="Create Data Source Record",
            description="Create a data source record import job to create a single record.\n\nThe maximum allowed payload size per-record is 512KB.\n\nTo learn more, see our Custom Objects API overview.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 75/s", "Steady: 750/m"),
        ),
    )

    create_data_source_record_create_job = _deprecated_alias(
        "create_data_source_record_create_job", "create_data_source_record"
    )

    @requires_dict_responses_for_sparse_fields
    async def create_object_schema(
        self,
        body: SchemaCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateObjectSchemaAttributes
        | SchemaCreateQueryAttributes
        | None = None,
        relationships: CreateObjectSchemaRelationships | None = None,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSchemaResponse | _D | None:
        """Create Object Schema.

        Create an object schema.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/object-schemas"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        payload = _build_body(
            SchemaCreateQuery,
            body,
            resource_type="object-schema",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"object-type": ("object-type", "object-type", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostSchemaResponse | _D | None",
            _to_response(
                PostSchemaResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_object_schema,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-schemas",
            summary="Create Object Schema",
            description="Create an object schema.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def create_object_schema_relationship(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: SchemaRelationshipCreateQuery | dict[str, Any] | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create Object Schema Relationship.

        Create a relationship between object schemas.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/object-schemas"
        payload = _build_body(SchemaRelationshipCreateQuery, body, required=True)
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_object_schema_relationship,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-schemas/{id}/relationships/object-schemas",
            summary="Create Object Schema Relationship",
            description="Create a relationship between object schemas.\n\nNote that flow filtering and segmentation are currently not supported for object-to-object relationships.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    add_schemas_to_object_schema = _deprecated_alias(
        "add_schemas_to_object_schema", "create_object_schema_relationship"
    )
    create_object_schema_relationships_schemas = _deprecated_alias(
        "create_object_schema_relationships_schemas",
        "create_object_schema_relationship",
    )

    @requires_dict_responses_for_sparse_fields
    async def create_object_type(
        self,
        body: TypeCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateObjectTypeAttributes
        | TypeCreateQueryAttributes
        | None = None,
        fields_object_type: Annotated[
            list[_ObjectTypeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostTypeResponse | _D | None:
        """Create Object Type.

        Create an object type.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/object-types"
        params: dict[str, Any] = {}
        if fields_object_type is not None:
            params["fields[object-type]"] = ",".join(
                str(_x) for _x in fields_object_type
            )
        payload = _build_body(
            TypeCreateQuery,
            body,
            resource_type="object-type",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostTypeResponse | _D | None",
            _to_response(
                PostTypeResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        create_object_type,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-types",
            summary="Create Object Type",
            description="Create an object type.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def create_profile_schema_relationship(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: ProfileSchemaRelationshipCreateQuery | dict[str, Any] | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Create Profile Schema Relationship.

        Create a relationship between an object schema and a profile

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/profile-object-schemas"
        payload = _build_body(ProfileSchemaRelationshipCreateQuery, body, required=True)
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        create_profile_schema_relationship,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-schemas/{id}/relationships/profile-object-schemas",
            summary="Create Profile Schema Relationship",
            description="Create a relationship between an object schema and a profile",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    add_profile_object_schemas_to_object_schema = _deprecated_alias(
        "add_profile_object_schemas_to_object_schema",
        "create_profile_schema_relationship",
    )
    create_object_schema_relationships_profile_object_schemas = _deprecated_alias(
        "create_object_schema_relationships_profile_object_schemas",
        "create_profile_schema_relationship",
    )

    async def delete_data_source(
        self,
        id: Annotated[str, Field(description="The ID of the data source to delete")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Data Source.

        Delete a data source in an account.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/data-sources/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_data_source,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/data-sources/{id}",
            summary="Delete Data Source",
            description="Delete a data source in an account.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_object_schema_relationship(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: SchemaRelationshipDeleteQuery | dict[str, Any] | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Object Schema Relationship.

        Delete a relationship between object schemas

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/object-schemas"
        payload = _build_body(SchemaRelationshipDeleteQuery, body, required=True)
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        delete_object_schema_relationship,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-schemas/{id}/relationships/object-schemas",
            summary="Delete Object Schema Relationship",
            description="Delete a relationship between object schemas",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_object_schema_relationships_schemas = _deprecated_alias(
        "delete_object_schema_relationships_schemas",
        "delete_object_schema_relationship",
    )
    remove_schemas_from_object_schema = _deprecated_alias(
        "remove_schemas_from_object_schema", "delete_object_schema_relationship"
    )

    async def delete_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Object Type.

        Delete the object type with the given ID.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_object_type,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-types/{id}",
            summary="Delete Object Type",
            description="Delete the object type with the given ID.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_profile_schema_relationship(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: ProfileSchemaRelationshipDeleteQuery | dict[str, Any] | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Profile Schema Relationship.

        Delete a relationship between an object schema and a profile

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/profile-object-schemas"
        payload = _build_body(ProfileSchemaRelationshipDeleteQuery, body, required=True)
        await self._t.request("DELETE", path, json=payload, options=request_options)
        return None

    setattr(
        delete_profile_schema_relationship,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-schemas/{id}/relationships/profile-object-schemas",
            summary="Delete Profile Schema Relationship",
            description="Delete a relationship between an object schema and a profile",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    delete_object_schema_relationships_profile_object_schemas = _deprecated_alias(
        "delete_object_schema_relationships_profile_object_schemas",
        "delete_profile_schema_relationship",
    )
    remove_profile_object_schemas_from_object_schema = _deprecated_alias(
        "remove_profile_object_schemas_from_object_schema",
        "delete_profile_schema_relationship",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_current_schema_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaResponse | _D | None:
        """Get Current Schema for Object Type.

        Get current schema for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/current-schema"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSchemaResponse | _D | None",
            _to_response(
                GetSchemaResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_current_schema_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/current-schema",
            summary="Get Current Schema for Object Type",
            description="Get current schema for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_current_schema = _deprecated_alias(
        "get_object_type_current_schema", "get_current_schema_for_object_type"
    )

    async def get_current_schema_id_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTypeCurrentSchemaRelationshipResponse | _D | None:
        """Get Current Schema ID for Object Type.

        Get current schema for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/relationships/current-schema"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTypeCurrentSchemaRelationshipResponse | _D | None",
            _to_response(
                GetTypeCurrentSchemaRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_current_schema_id_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/current-schema",
            summary="Get Current Schema ID for Object Type",
            description="Get current schema for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_relationships_current_schema = _deprecated_alias(
        "get_object_type_relationships_current_schema",
        "get_current_schema_id_for_object_type",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_data_source(
        self,
        id: Annotated[str, Field(description="The ID of the data source")],
        *,
        fields_data_source: Annotated[
            list[_DataSourceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetDataSourceResponse | _D:
        """Get Data Source.

        Retrieve a data source in an account.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/data-sources/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_data_source is not None:
            params["fields[data-source]"] = ",".join(
                str(_x) for _x in fields_data_source
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetDataSourceResponse | _D",
            _to_response(
                GetDataSourceResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_data_source,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/data-sources/{id}",
            summary="Get Data Source",
            description="Retrieve a data source in an account.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_data_sources(
        self,
        *,
        fields_data_source: Annotated[
            list[_DataSourceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace`: `equals` (string)"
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
        request_options: RequestOptions | None = None,
    ) -> GetDataSourceResponseCollection | _D:
        """Get Data Sources.

        Get all data sources in an account.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/data-sources"
        params: dict[str, Any] = {}
        if fields_data_source is not None:
            params["fields[data-source]"] = ",".join(
                str(_x) for _x in fields_data_source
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
            "GetDataSourceResponseCollection | _D",
            _to_response(
                GetDataSourceResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_data_sources(
        self,
        *,
        fields_data_source: Annotated[
            list[_DataSourceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetDataSourceResponseCollection | _D]:
        """Iterate every page of `/api/data-sources`, calling `get_data_sources`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_data_sources(
                fields_data_source=fields_data_source,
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

    async def iter_data_sources_items(
        self,
        *,
        fields_data_source: Annotated[
            list[_DataSourceFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[DataSourceResponseResource | _D]:
        """Iterate every resource of `/api/data-sources`, across pages: the
        items of each page `iter_data_sources` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_data_sources`).
        """
        async for page in self.iter_data_sources(
            fields_data_source=fields_data_source,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_data_sources,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/data-sources",
            summary="Get Data Sources",
            description="Get all data sources in an account.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"namespace": {"operators": ["equals"]}},
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_draft_schema_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaResponse | _D | None:
        """Get Draft Schema for Object Type.

        Get draft schema for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/draft-schema"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSchemaResponse | _D | None",
            _to_response(
                GetSchemaResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_draft_schema_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/draft-schema",
            summary="Get Draft Schema for Object Type",
            description="Get draft schema for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_draft_schema = _deprecated_alias(
        "get_object_type_draft_schema", "get_draft_schema_for_object_type"
    )

    async def get_draft_schema_id_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTypeDraftSchemaRelationshipResponse | _D | None:
        """Get Draft Schema ID for Object Type.

        Get draft schema for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/relationships/draft-schema"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTypeDraftSchemaRelationshipResponse | _D | None",
            _to_response(
                GetTypeDraftSchemaRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_draft_schema_id_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/draft-schema",
            summary="Get Draft Schema ID for Object Type",
            description="Get draft schema for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_relationships_draft_schema = _deprecated_alias(
        "get_object_type_relationships_draft_schema",
        "get_draft_schema_id_for_object_type",
    )

    async def get_ingestion_log_ids_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `record_id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'error'`, `'warning'`, `'info'`) `event_type`: `any`, `equals` (allowed values: `'validation_error'`) `timestamp`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTypeIngestionLogsRelationshipsResponseCollection | _D:
        """Get Ingestion Log IDs for Object Type.

        Get the ingestion logs for a given object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = (
            f"/api/object-types/{_path_segment(id)}/relationships/object-ingestion-logs"
        )
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTypeIngestionLogsRelationshipsResponseCollection | _D",
            _to_response(
                GetTypeIngestionLogsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_ingestion_log_ids_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `record_id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'error'`, `'warning'`, `'info'`) `event_type`: `any`, `equals` (allowed values: `'validation_error'`) `timestamp`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTypeIngestionLogsRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/object-types/{id}/relationships/object-ingestion-logs`, calling `get_ingestion_log_ids_for_object_type`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_ingestion_log_ids_for_object_type(
                id=id,
                filter=filter,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_ingestion_log_ids_for_object_type_items(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `record_id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'error'`, `'warning'`, `'info'`) `event_type`: `any`, `equals` (allowed values: `'validation_error'`) `timestamp`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[IngestionLogResourceIdentifier | _D]:
        """Iterate every resource of `/api/object-types/{id}/relationships/object-ingestion-logs`, across pages: the
        items of each page `iter_ingestion_log_ids_for_object_type` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_ingestion_log_ids_for_object_type`).
        """
        async for page in self.iter_ingestion_log_ids_for_object_type(
            id=id, filter=filter, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_ingestion_log_ids_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/object-ingestion-logs",
            summary="Get Ingestion Log IDs for Object Type",
            description="Get the ingestion logs for a given object type.\n\nOnly ingestion failures are logged — the absence of a log entry for a record does not mean the record was ingested successfully.\n\nLogs are retained for 14 days; time filters outside that window return an empty page. Results are returned newest first with a fixed page size of 50.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
            filter_schema={
                "record_id": {"operators": ["equals"]},
                "status": {
                    "operators": ["any", "equals"],
                    "enum": ["error", "warning", "info"],
                },
                "event_type": {
                    "operators": ["any", "equals"],
                    "enum": ["validation_error"],
                },
                "timestamp": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
            },
        ),
    )

    get_object_type_relationships_ingestion_logs = _deprecated_alias(
        "get_object_type_relationships_ingestion_logs",
        "get_ingestion_log_ids_for_object_type",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_ingestion_logs_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_ingestion_log: Annotated[
            list[
                Literal["errors", "event_type", "id", "status", "summary", "timestamp"]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_type: Annotated[
            list[_ObjectTypeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `record_id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'error'`, `'warning'`, `'info'`) `event_type`: `any`, `equals` (allowed values: `'validation_error'`) `timestamp`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["object-record", "object-type"]] | None,
            Field(description="Include related object-record or object-type."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetIngestionLogResponseCollection | _D:
        """Get Ingestion Logs for Object Type.

        Get the ingestion logs for a given object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/object-ingestion-logs"
        params: dict[str, Any] = {}
        if fields_object_ingestion_log is not None:
            params["fields[object-ingestion-log]"] = ",".join(
                str(_x) for _x in fields_object_ingestion_log
            )
        if fields_object_record is not None:
            params["fields[object-record]"] = ",".join(
                str(_x) for _x in fields_object_record
            )
        if fields_object_type is not None:
            params["fields[object-type]"] = ",".join(
                str(_x) for _x in fields_object_type
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetIngestionLogResponseCollection | _D",
            _to_response(
                GetIngestionLogResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_ingestion_logs_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_ingestion_log: Annotated[
            list[
                Literal["errors", "event_type", "id", "status", "summary", "timestamp"]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_type: Annotated[
            list[_ObjectTypeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `record_id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'error'`, `'warning'`, `'info'`) `event_type`: `any`, `equals` (allowed values: `'validation_error'`) `timestamp`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["object-record", "object-type"]] | None,
            Field(description="Include related object-record or object-type."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetIngestionLogResponseCollection | _D]:
        """Iterate every page of `/api/object-types/{id}/object-ingestion-logs`, calling `get_ingestion_logs_for_object_type`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_ingestion_logs_for_object_type(
                id=id,
                fields_object_ingestion_log=fields_object_ingestion_log,
                fields_object_record=fields_object_record,
                fields_object_type=fields_object_type,
                filter=filter,
                include=include,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_ingestion_logs_for_object_type_items(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_ingestion_log: Annotated[
            list[
                Literal["errors", "event_type", "id", "status", "summary", "timestamp"]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_type: Annotated[
            list[_ObjectTypeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `record_id`: `equals` (string) `status`: `any`, `equals` (allowed values: `'error'`, `'warning'`, `'info'`) `event_type`: `any`, `equals` (allowed values: `'validation_error'`) `timestamp`: `greater-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["object-record", "object-type"]] | None,
            Field(description="Include related object-record or object-type."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[IngestionLogResponseResource | _D]:
        """Iterate every resource of `/api/object-types/{id}/object-ingestion-logs`, across pages: the
        items of each page `iter_ingestion_logs_for_object_type` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_ingestion_logs_for_object_type`).
        """
        async for page in self.iter_ingestion_logs_for_object_type(
            id=id,
            fields_object_ingestion_log=fields_object_ingestion_log,
            fields_object_record=fields_object_record,
            fields_object_type=fields_object_type,
            filter=filter,
            include=include,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_ingestion_logs_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/object-ingestion-logs",
            summary="Get Ingestion Logs for Object Type",
            description="Get the ingestion logs for a given object type.\n\nOnly ingestion failures are logged — the absence of a log entry for a record does not mean the record was ingested successfully.\n\nLogs are retained for 14 days; time filters outside that window return an empty page. Results are returned newest first with a fixed page size of 50.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
            filter_schema={
                "record_id": {"operators": ["equals"]},
                "status": {
                    "operators": ["any", "equals"],
                    "enum": ["error", "warning", "info"],
                },
                "event_type": {
                    "operators": ["any", "equals"],
                    "enum": ["validation_error"],
                },
                "timestamp": {
                    "operators": ["greater-or-equal", "less-than"],
                    "type": "datetime",
                },
            },
        ),
    )

    get_object_type_ingestion_logs = _deprecated_alias(
        "get_object_type_ingestion_logs", "get_ingestion_logs_for_object_type"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_record(
        self,
        id: Annotated[
            str,
            Field(
                description="The compound ID of the object record, formatted as object_type_id:::object_record_id"
            ),
        ],
        *,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetRecordResponse | _D:
        """Get Object Record.

        Get the object record with the given compound ID.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-records/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_record is not None:
            params["fields[object-record]"] = ",".join(
                str(_x) for _x in fields_object_record
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetRecordResponse | _D",
            _to_response(
                GetRecordResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_object_record,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-records/{id}",
            summary="Get Object Record",
            description="Get the object record with the given compound ID.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_schema(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        *,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile_object_schema: Annotated[
            list[Literal["id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_source_mapping: Annotated[
            list[_SourceMappingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["object-schemas", "profile-object-schemas", "source-mapping"]]
            | None,
            Field(
                description="Include related object-schemas, profile-object-schemas, or source-mapping."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaResponse | _D:
        """Get Object Schema.

        Get the object schema with the given ID.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        if fields_profile_object_schema is not None:
            params["fields[profile-object-schema]"] = ",".join(
                str(_x) for _x in fields_profile_object_schema
            )
        if fields_source_mapping is not None:
            params["fields[source-mapping]"] = ",".join(
                str(_x) for _x in fields_source_mapping
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSchemaResponse | _D",
            _to_response(
                GetSchemaResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_object_schema,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-schemas/{id}",
            summary="Get Object Schema",
            description="Get the object schema with the given ID.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def get_object_schema_relationships(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaSchemasRelationshipsResponseCollection | _D:
        """Get Object Schema Relationships.

        Get related object schemas for an object schema

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/object-schemas"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetSchemaSchemasRelationshipsResponseCollection | _D",
            _to_response(
                GetSchemaSchemasRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_schema_relationships,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-schemas/{id}/relationships/object-schemas",
            summary="Get Object Schema Relationships",
            description="Get related object schemas for an object schema",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_schema_relationships_schemas = _deprecated_alias(
        "get_object_schema_relationships_schemas", "get_object_schema_relationships"
    )
    get_schema_ids_for_object_schema = _deprecated_alias(
        "get_schema_ids_for_object_schema", "get_object_schema_relationships"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_type: Annotated[
            list[_ObjectTypeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_profile_object_type: Annotated[
            list[Literal["id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[
                Literal[
                    "current-schema",
                    "draft-schema",
                    "object-types",
                    "profile-object-types",
                    "schema-versions",
                ]
            ]
            | None,
            Field(
                description="Include related current-schema, draft-schema, object-types, profile-object-types, or schema-versions."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTypeResponse | _D:
        """Get Object Type.

        Get the object type with the given ID.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        if fields_object_type is not None:
            params["fields[object-type]"] = ",".join(
                str(_x) for _x in fields_object_type
            )
        if fields_profile_object_type is not None:
            params["fields[profile-object-type]"] = ",".join(
                str(_x) for _x in fields_profile_object_type
            )
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTypeResponse | _D",
            _to_response(
                GetTypeResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}",
            summary="Get Object Type",
            description="Get the object type with the given ID.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def get_object_type_relationships(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTypeTypesRelationshipsResponseCollection | _D:
        """Get Object Type Relationships.

        Get related object types for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/relationships/object-types"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTypeTypesRelationshipsResponseCollection | _D",
            _to_response(
                GetTypeTypesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_type_relationships,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/object-types",
            summary="Get Object Type Relationships",
            description="Get related object types for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_relationships_types = _deprecated_alias(
        "get_object_type_relationships_types", "get_object_type_relationships"
    )
    get_type_ids_for_object_type = _deprecated_alias(
        "get_type_ids_for_object_type", "get_object_type_relationships"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_types(
        self,
        *,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_object_type: Annotated[
            list[_ObjectTypeFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["current-schema", "draft-schema"]] | None,
            Field(description="Include related current-schema or draft-schema."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTypeResponseCollection | _D:
        """Get Object Types.

        Get all object types in an account.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/object-types"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        if fields_object_type is not None:
            params["fields[object-type]"] = ",".join(
                str(_x) for _x in fields_object_type
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTypeResponseCollection | _D",
            _to_response(
                GetTypeResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_types,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types",
            summary="Get Object Types",
            description="Get all object types in an account.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"namespace": {"operators": ["equals"]}},
        ),
    )

    async def get_profile_schema_relationships(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaProfileSchemasRelationshipsResponseCollection | _D:
        """Get Profile Schema Relationships.

        Get related profile object schemas for an object schema

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/profile-object-schemas"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetSchemaProfileSchemasRelationshipsResponseCollection | _D",
            _to_response(
                GetSchemaProfileSchemasRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_profile_schema_relationships,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-schemas/{id}/relationships/profile-object-schemas",
            summary="Get Profile Schema Relationships",
            description="Get related profile object schemas for an object schema",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_schema_relationships_profile_object_schemas = _deprecated_alias(
        "get_object_schema_relationships_profile_object_schemas",
        "get_profile_schema_relationships",
    )
    get_profile_object_schema_ids_for_object_schema = _deprecated_alias(
        "get_profile_object_schema_ids_for_object_schema",
        "get_profile_schema_relationships",
    )

    async def get_profile_type_relationships(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTypeProfileTypesRelationshipsResponseCollection | _D:
        """Get Profile Type Relationships.

        Get related profile object types for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = (
            f"/api/object-types/{_path_segment(id)}/relationships/profile-object-types"
        )
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTypeProfileTypesRelationshipsResponseCollection | _D",
            _to_response(
                GetTypeProfileTypesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_profile_type_relationships,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/profile-object-types",
            summary="Get Profile Type Relationships",
            description="Get related profile object types for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_relationships_profile_object_types = _deprecated_alias(
        "get_object_type_relationships_profile_object_types",
        "get_profile_type_relationships",
    )
    get_profile_object_type_ids_for_object_type = _deprecated_alias(
        "get_profile_object_type_ids_for_object_type", "get_profile_type_relationships"
    )

    async def get_record_ids_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTypeRecordsRelationshipsResponseCollection | _D:
        """Get Record IDs for Object Type.

        Get all object records for a given object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/relationships/object-records"
        params: dict[str, Any] = {}
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTypeRecordsRelationshipsResponseCollection | _D",
            _to_response(
                GetTypeRecordsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_record_ids_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTypeRecordsRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/object-types/{id}/relationships/object-records`, calling `get_record_ids_for_object_type`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_record_ids_for_object_type(
                id=id,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_record_ids_for_object_type_items(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResourceIdentifier | _D]:
        """Iterate every resource of `/api/object-types/{id}/relationships/object-records`, across pages: the
        items of each page `iter_record_ids_for_object_type` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_record_ids_for_object_type`).
        """
        async for page in self.iter_record_ids_for_object_type(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_record_ids_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/object-records",
            summary="Get Record IDs for Object Type",
            description="Get all object records for a given object type.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_relationships_records = _deprecated_alias(
        "get_object_type_relationships_records", "get_record_ids_for_object_type"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_records_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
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
        request_options: RequestOptions | None = None,
    ) -> GetRecordResponseCollection | _D:
        """Get Records for Object Type.

        Get all object records for a given object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/object-records"
        params: dict[str, Any] = {}
        if fields_object_record is not None:
            params["fields[object-record]"] = ",".join(
                str(_x) for _x in fields_object_record
            )
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetRecordResponseCollection | _D",
            _to_response(
                GetRecordResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_records_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetRecordResponseCollection | _D]:
        """Iterate every page of `/api/object-types/{id}/object-records`, calling `get_records_for_object_type`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_records_for_object_type(
                id=id,
                fields_object_record=fields_object_record,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_records_for_object_type_items(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_record: Annotated[
            list[_ObjectRecordFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResponseResource | _D]:
        """Iterate every resource of `/api/object-types/{id}/object-records`, across pages: the
        items of each page `iter_records_for_object_type` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_records_for_object_type`).
        """
        async for page in self.iter_records_for_object_type(
            id=id,
            fields_object_record=fields_object_record,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_records_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/object-records",
            summary="Get Records for Object Type",
            description="Get all object records for a given object type.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_records = _deprecated_alias(
        "get_object_type_records", "get_records_for_object_type"
    )

    async def get_schema_version_ids_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetTypeSchemaVersionsRelationshipsResponseCollection | _D | None:
        """Get Schema Version IDs for Object Type.

        Get all schema versions for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/relationships/schema-versions"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetTypeSchemaVersionsRelationshipsResponseCollection | _D | None",
            _to_response(
                GetTypeSchemaVersionsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_schema_version_ids_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/relationships/schema-versions",
            summary="Get Schema Version IDs for Object Type",
            description="Get all schema versions for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_relationships_schema_versions = _deprecated_alias(
        "get_object_type_relationships_schema_versions",
        "get_schema_version_ids_for_object_type",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_schema_versions_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaResponseCollection | _D:
        """Get Schema Versions for Object Type.

        Get all schema versions for an object type

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-types/{_path_segment(id)}/schema-versions"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSchemaResponseCollection | _D",
            _to_response(
                GetSchemaResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_schema_versions_for_object_type,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-types/{id}/schema-versions",
            summary="Get Schema Versions for Object Type",
            description="Get all schema versions for an object type",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_type_schema_versions = _deprecated_alias(
        "get_object_type_schema_versions", "get_schema_versions_for_object_type"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_source_mapping(
        self,
        id: Annotated[str, Field(description="The ID of the source mapping")],
        *,
        fields_source_mapping: Annotated[
            list[_SourceMappingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSourceMappingResponse | _D | None:
        """Get Source Mapping.

        Get the source mapping with the given ID.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/source-mappings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_source_mapping is not None:
            params["fields[source-mapping]"] = ",".join(
                str(_x) for _x in fields_source_mapping
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSourceMappingResponse | _D | None",
            _to_response(
                GetSourceMappingResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_source_mapping,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/source-mappings/{id}",
            summary="Get Source Mapping",
            description="Get the source mapping with the given ID.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_source_mapping_for_object_schema(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        *,
        fields_source_mapping: Annotated[
            list[_SourceMappingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSourceMappingResponse | _D | None:
        """Get Source Mapping for Object Schema.

        Get source mapping for an object schema

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/source-mapping"
        params: dict[str, Any] = {}
        if fields_source_mapping is not None:
            params["fields[source-mapping]"] = ",".join(
                str(_x) for _x in fields_source_mapping
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetSourceMappingResponse | _D | None",
            _to_response(
                GetSourceMappingResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_source_mapping_for_object_schema,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-schemas/{id}/source-mapping",
            summary="Get Source Mapping for Object Schema",
            description="Get source mapping for an object schema",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_schema_source_mapping = _deprecated_alias(
        "get_object_schema_source_mapping", "get_source_mapping_for_object_schema"
    )

    async def get_source_mapping_id_for_object_schema(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetSchemaSourceMappingRelationshipResponse | _D | None:
        """Get Source Mapping ID for Object Schema.

        Get source mapping for an object schema

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/source-mapping"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetSchemaSourceMappingRelationshipResponse | _D | None",
            _to_response(
                GetSchemaSourceMappingRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_source_mapping_id_for_object_schema,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-schemas/{id}/relationships/source-mapping",
            summary="Get Source Mapping ID for Object Schema",
            description="Get source mapping for an object schema",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_schema_relationships_source_mapping = _deprecated_alias(
        "get_object_schema_relationships_source_mapping",
        "get_source_mapping_id_for_object_schema",
    )

    @requires_dict_responses_for_sparse_fields
    async def update_object_schema(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: SchemaPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateObjectSchemaAttributes
        | SchemaPartialUpdateQueryAttributes
        | None = None,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchSchemaResponse | _D | None:
        """Update Object Schema.

        Update the object schema with the given ID.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/object-schemas/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_schema is not None:
            params["fields[object-schema]"] = ",".join(
                str(_x) for _x in fields_object_schema
            )
        payload = _build_body(
            SchemaPartialUpdateQuery,
            body,
            resource_type="object-schema",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchSchemaResponse | _D | None",
            _to_response(
                PatchSchemaResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_object_schema,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-schemas/{id}",
            summary="Update Object Schema",
            description="Update the object schema with the given ID.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def update_object_schema_relationship(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: SchemaRelationshipPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Object Schema Relationship.

        Update a relationship between object schemas

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/object-schemas"
        payload = _build_body(SchemaRelationshipPartialUpdateQuery, body, required=True)
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_object_schema_relationship,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-schemas/{id}/relationships/object-schemas",
            summary="Update Object Schema Relationship",
            description="Update a relationship between object schemas",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    update_object_schema_relationships_schemas = _deprecated_alias(
        "update_object_schema_relationships_schemas",
        "update_object_schema_relationship",
    )
    update_schemas_for_object_schema = _deprecated_alias(
        "update_schemas_for_object_schema", "update_object_schema_relationship"
    )

    async def update_profile_schema_relationship(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: ProfileSchemaRelationshipPartialUpdateQuery
        | dict[str, Any]
        | None = None,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Update Profile Schema Relationship.

        Update a relationship between an object schema and a profile

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-schemas/{_path_segment(id)}/relationships/profile-object-schemas"
        payload = _build_body(
            ProfileSchemaRelationshipPartialUpdateQuery, body, required=True
        )
        await self._t.request("PATCH", path, json=payload, options=request_options)
        return None

    setattr(
        update_profile_schema_relationship,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-schemas/{id}/relationships/profile-object-schemas",
            summary="Update Profile Schema Relationship",
            description="Update a relationship between an object schema and a profile",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    update_object_schema_relationships_profile_object_schemas = _deprecated_alias(
        "update_object_schema_relationships_profile_object_schemas",
        "update_profile_schema_relationship",
    )
    update_profile_object_schemas_for_object_schema = _deprecated_alias(
        "update_profile_object_schemas_for_object_schema",
        "update_profile_schema_relationship",
    )

    @requires_dict_responses_for_sparse_fields
    async def update_source_mapping(
        self,
        id: Annotated[str, Field(description="The ULID ID of the source mapping")],
        body: SourceMappingPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateSourceMappingAttributes
        | SourceMappingPartialUpdateQueryAttributes
        | None = None,
        fields_source_mapping: Annotated[
            list[_SourceMappingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchSourceMappingResponse | _D | None:
        """Update Source Mapping.

        Update the source mapping with the given ID.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/source-mappings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_source_mapping is not None:
            params["fields[source-mapping]"] = ",".join(
                str(_x) for _x in fields_source_mapping
            )
        payload = _build_body(
            SourceMappingPartialUpdateQuery,
            body,
            resource_type="source-mapping",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchSourceMappingResponse | _D | None",
            _to_response(
                PatchSourceMappingResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_source_mapping,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/source-mappings/{id}",
            summary="Update Source Mapping",
            description="Update the source mapping with the given ID.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
