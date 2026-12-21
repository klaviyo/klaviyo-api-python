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
    DataSourceResponseResource,
    FeedCreateRequestRequest,
    FeedCreateRequestRequestDataWrapper,
    FeedResponseData,
    FeedResponseDataListWrapper,
    FeedResponseDataWrapper,
    FeedUpdateRequestRequest,
    FeedUpdateRequestRequestDataWrapper,
    FilterCreateRequestRequest,
    FilterCreateRequestRequestDataWrapper,
    FilterResponseData,
    FilterResponseDataListWrapper,
    FilterResponseDataWrapper,
    FilterUpdateRequestRequest,
    FilterUpdateRequestRequestDataWrapper,
    GetDataSourceResponseCollection,
    GetRecordResponse,
    GetRecordResponseCollection,
    GetSchemaProfileSchemasRelationshipsResponseCollection,
    GetSchemaResponse,
    GetSchemaResponseCollection,
    GetSchemaResponseV2,
    GetSchemaSchemasRelationshipsResponseCollection,
    GetSchemaSourceMappingRelationshipResponse,
    GetSourceMappingResponse,
    GetTypeCurrentSchemaRelationshipResponse,
    GetTypeDraftSchemaRelationshipResponse,
    GetTypeProfileTypesRelationshipsResponseCollection,
    GetTypeRecordsRelationshipsResponseCollection,
    GetTypeResponseV2,
    GetTypeResponseV2Collection,
    GetTypeSchemaVersionsRelationshipsResponseCollection,
    GetTypeTypesRelationshipsResponseCollection,
    PatchSchemaResponseV2,
    PatchSourceMappingResponse,
    PostSchemaResponseV2,
    PostTypeResponseV2,
    ProfileRecordSetCreateRequestRequest,
    ProfileRecordSetCreateRequestRequestDataWrapper,
    ProfileRecordSetResponseData,
    ProfileRecordSetResponseDataListWrapper,
    ProfileRecordSetResponseDataWrapper,
    ProfileRecordSetUpdateRequestRequest,
    ProfileRecordSetUpdateRequestRequestDataWrapper,
    ProfileResponseIdOnlyData,
    ProfileResponseIdOnlyDataListWrapper,
    ProfileSchemaRelationshipCreateQuery,
    ProfileSchemaRelationshipDeleteQuery,
    ProfileSchemaRelationshipPartialUpdateQuery,
    RecordResourceIdentifier,
    RecordResponseData,
    RecordResponseDataListWrapper,
    RecordResponseIdOnlyData,
    RecordResponseIdOnlyDataListWrapper,
    RecordResponseResource,
    SchemaCreateQuery,
    SchemaCreateQueryAttributes,
    SchemaPartialUpdateQueryV2,
    SchemaPartialUpdateQueryV2ResourceAttributes,
    SchemaRelationshipCreateQuery,
    SchemaRelationshipDeleteQuery,
    SchemaRelationshipPartialUpdateQuery,
    ScoringAlgorithmCreateRequestRequest,
    ScoringAlgorithmCreateRequestRequestDataWrapper,
    ScoringAlgorithmResponseData,
    ScoringAlgorithmResponseDataListWrapper,
    ScoringAlgorithmResponseDataWrapper,
    ScoringAlgorithmUpdateRequestRequest,
    ScoringAlgorithmUpdateRequestRequestDataWrapper,
    SortCreateRequestRequest,
    SortCreateRequestRequestDataWrapper,
    SortResponseData,
    SortResponseDataListWrapper,
    SortResponseDataWrapper,
    SortUpdateRequestRequest,
    SortUpdateRequestRequestDataWrapper,
    SourceMappingPartialUpdateQuery,
    SourceMappingPartialUpdateQueryAttributes,
    TypeCreateQuery,
    TypeCreateQueryAttributes,
)

from .params import (
    CreateObjectFeedAttributes,
    CreateObjectFeedRelationships,
    CreateObjectFilterAttributes,
    CreateObjectFilterRelationships,
    CreateObjectSchemaAttributes,
    CreateObjectSchemaRelationships,
    CreateObjectScoringAlgorithmAttributes,
    CreateObjectScoringAlgorithmRelationships,
    CreateObjectSortAttributes,
    CreateObjectSortRelationships,
    CreateObjectTypeAttributes,
    CreateProfileRecordSetAttributes,
    CreateProfileRecordSetRelationships,
    UpdateObjectFeedAttributes,
    UpdateObjectFeedRelationships,
    UpdateObjectFilterAttributes,
    UpdateObjectSchemaAttributes,
    UpdateObjectScoringAlgorithmAttributes,
    UpdateObjectSortAttributes,
    UpdateProfileRecordSetAttributes,
    UpdateSourceMappingAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ObjectFeedFields = Literal[
    "created_at", "description", "id", "name", "profile_record_sets", "updated_at"
]
_ObjectFilterFields = Literal[
    "condition_groups",
    "condition_groups_operator",
    "created_at",
    "description",
    "id",
    "last_used",
    "name",
    "recipient_parameters",
    "updated_at",
]
_ObjectRecordFields = Literal["id", "record_properties"]
_ObjectSchemaFields = Literal[
    "configuration",
    "configuration.primary_image_url_property_id",
    "configuration.record_explorer_display_property_ids",
    "configuration.searchable_property_ids",
    "configuration.thumbnail_image_url_property_id",
    "configuration.title_property_id",
    "description",
    "id",
    "properties",
    "published_at",
    "required",
    "status",
    "title",
    "visibility",
]
_ObjectScoringAlgorithmFields = Literal[
    "aggregation",
    "created_at",
    "decay_config",
    "decay_config.decay_half_life_days",
    "decay_config.lookback_window_days",
    "decay_config.type",
    "description",
    "id",
    "metric_sources",
    "name",
    "updated_at",
]
_ObjectSortFields = Literal[
    "created_at", "description", "id", "name", "ranking_cascade", "updated_at"
]
_ObjectTypeFields = Literal[
    "created_at",
    "description",
    "id",
    "namespace",
    "search_indexed_property_ids",
    "search_indexing_property_ids",
    "status",
    "title",
    "updated_at",
]
_ProfileRecordSetFields = Literal[
    "created_at",
    "description",
    "id",
    "name",
    "source",
    "source.aggregate_event_property",
    "source.aggregate_function",
    "source.event_property_path",
    "source.list_property_id",
    "source.metric",
    "source.object_type_relationship_id",
    "source.operator",
    "source.threshold_property_id",
    "source.threshold_value",
    "source.type",
    "source.window_days",
    "updated_at",
]
_SourceMappingFields = Literal["id", "property_mappings", "relationship_mappings"]

_BETA_REVISION = "2026-10-15.pre"


class AsyncCustomObjects(Generic[_D]):
    """Klaviyo CustomObjects endpoints (BETA). Accessed as `client.beta.CustomObjects` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_object_feed(
        self,
        body: FeedCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateObjectFeedAttributes | FeedCreateRequestRequest | None = None,
        relationships: CreateObjectFeedRelationships | None = None,
        fields_object_feed: Annotated[
            list[_ObjectFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> FeedResponseDataWrapper | _D | None:
        """Create Object Feed.

        Create an object feed.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/object-feeds"
        params: dict[str, Any] = {}
        if fields_object_feed is not None:
            params["fields[object-feed]"] = ",".join(
                str(_x) for _x in fields_object_feed
            )
        payload = _build_body(
            FeedCreateRequestRequestDataWrapper,
            body,
            resource_type="object-feed",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "object-type": ("object-type", "object-type", False),
                "object-sort": ("object-sort", "object-sort", False),
                "object-filter": ("object-filter", "object-filter", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FeedResponseDataWrapper | _D | None",
            _to_response(
                FeedResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_object_feed,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-feeds",
            summary="Create Object Feed",
            description="Create an object feed.\n\nA feed selects records with an object filter and orders them with an object sort. You can define the filter, scoring algorithms and sort inline in the request. Give each inline definition a `lid` so the feed and sort can reference it.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_object_filter(
        self,
        body: FilterCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateObjectFilterAttributes
        | FilterCreateRequestRequest
        | None = None,
        relationships: CreateObjectFilterRelationships | None = None,
        fields_object_filter: Annotated[
            list[_ObjectFilterFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> FilterResponseDataWrapper | _D | None:
        """Create Object Filter.

        Create an object filter.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/object-filters"
        params: dict[str, Any] = {}
        if fields_object_filter is not None:
            params["fields[object-filter]"] = ",".join(
                str(_x) for _x in fields_object_filter
            )
        payload = _build_body(
            FilterCreateRequestRequestDataWrapper,
            body,
            resource_type="object-filter",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"object-type": ("object-type", "object-type", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FilterResponseDataWrapper | _D | None",
            _to_response(
                FilterResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_object_filter,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-filters",
            summary="Create Object Filter",
            description="Create an object filter.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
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
    ) -> PostSchemaResponseV2 | _D | None:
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
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "PostSchemaResponseV2 | _D | None",
            _to_response(
                PostSchemaResponseV2, raw, return_dict=self._return_dict, nullable=True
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
        await self._t.request(
            "POST", path, json=payload, revision=_BETA_REVISION, options=request_options
        )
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
    async def create_object_scoring_algorithm(
        self,
        body: ScoringAlgorithmCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateObjectScoringAlgorithmAttributes
        | ScoringAlgorithmCreateRequestRequest
        | None = None,
        relationships: CreateObjectScoringAlgorithmRelationships | None = None,
        fields_object_scoring_algorithm: Annotated[
            list[_ObjectScoringAlgorithmFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ScoringAlgorithmResponseDataWrapper | _D | None:
        """Create Object Scoring Algorithm.

        Create an object scoring algorithm.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/object-scoring-algorithms"
        params: dict[str, Any] = {}
        if fields_object_scoring_algorithm is not None:
            params["fields[object-scoring-algorithm]"] = ",".join(
                str(_x) for _x in fields_object_scoring_algorithm
            )
        payload = _build_body(
            ScoringAlgorithmCreateRequestRequestDataWrapper,
            body,
            resource_type="object-scoring-algorithm",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"object-type": ("object-type", "object-type", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ScoringAlgorithmResponseDataWrapper | _D | None",
            _to_response(
                ScoringAlgorithmResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_object_scoring_algorithm,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-scoring-algorithms",
            summary="Create Object Scoring Algorithm",
            description="Create an object scoring algorithm.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_object_sort(
        self,
        body: SortCreateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: CreateObjectSortAttributes | SortCreateRequestRequest | None = None,
        relationships: CreateObjectSortRelationships | None = None,
        fields_object_sort: Annotated[
            list[_ObjectSortFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SortResponseDataWrapper | _D | None:
        """Create Object Sort.

        Create an object sort.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/object-sorts"
        params: dict[str, Any] = {}
        if fields_object_sort is not None:
            params["fields[object-sort]"] = ",".join(
                str(_x) for _x in fields_object_sort
            )
        payload = _build_body(
            SortCreateRequestRequestDataWrapper,
            body,
            resource_type="object-sort",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"object-type": ("object-type", "object-type", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "SortResponseDataWrapper | _D | None",
            _to_response(
                SortResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_object_sort,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/object-sorts",
            summary="Create Object Sort",
            description="Create an object sort.\n\nA sort orders a feed's records using a ranking cascade of scoring algorithms. You can define scoring algorithms inline in the request. Give each one a `lid` so the cascade can reference it.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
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
    ) -> PostTypeResponseV2 | _D | None:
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
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "PostTypeResponseV2 | _D | None",
            _to_response(
                PostTypeResponseV2, raw, return_dict=self._return_dict, nullable=True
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

    @requires_dict_responses_for_sparse_fields
    async def create_profile_record_set(
        self,
        body: ProfileRecordSetCreateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: CreateProfileRecordSetAttributes
        | ProfileRecordSetCreateRequestRequest
        | None = None,
        relationships: CreateProfileRecordSetRelationships | None = None,
        fields_profile_record_set: Annotated[
            list[_ProfileRecordSetFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ProfileRecordSetResponseDataWrapper | _D | None:
        """Create Profile Record Set.

        Create a profile record set.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/profile-record-sets"
        params: dict[str, Any] = {}
        if fields_profile_record_set is not None:
            params["fields[profile-record-set]"] = ",".join(
                str(_x) for _x in fields_profile_record_set
            )
        payload = _build_body(
            ProfileRecordSetCreateRequestRequestDataWrapper,
            body,
            resource_type="profile-record-set",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={"object-type": ("object-type", "object-type", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ProfileRecordSetResponseDataWrapper | _D | None",
            _to_response(
                ProfileRecordSetResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_profile_record_set,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/profile-record-sets",
            summary="Create Profile Record Set",
            description="Create a profile record set.",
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
        await self._t.request(
            "POST", path, json=payload, revision=_BETA_REVISION, options=request_options
        )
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

    async def delete_object_feed(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Object Feed.

        Delete an object feed.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-feeds/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_object_feed,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-feeds/{id}",
            summary="Delete Object Feed",
            description="Delete an object feed.\n\nThe filters and scoring algorithms the feed references are not deleted.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_object_filter(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Object Filter.

        Delete an object filter.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-filters/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_object_filter,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-filters/{id}",
            summary="Delete Object Filter",
            description="Delete an object filter.\n\nA filter that a feed still references cannot be deleted. The request returns a 409 conflict.",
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
        await self._t.request(
            "DELETE",
            path,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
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

    async def delete_object_scoring_algorithm(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Object Scoring Algorithm.

        Delete an object scoring algorithm.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-scoring-algorithms/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_object_scoring_algorithm,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-scoring-algorithms/{id}",
            summary="Delete Object Scoring Algorithm",
            description="Delete an object scoring algorithm.\n\nFeeds that reference the algorithm are not deleted.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_object_sort(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Object Sort.

        Delete an object sort.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-sorts/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_object_sort,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/object-sorts/{id}",
            summary="Delete Object Sort",
            description="Delete an object sort.\n\nA sort that a feed still references cannot be deleted. The request returns a 409 conflict.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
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
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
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

    async def delete_profile_record_set(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Profile Record Set.

        Delete a profile record set.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profile-record-sets/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_profile_record_set,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/profile-record-sets/{id}",
            summary="Delete Profile Record Set",
            description="Delete a profile record set.\n\nA record set that a feed still references cannot be deleted. The request returns a 409 conflict.",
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
        await self._t.request(
            "DELETE",
            path,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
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
            list[
                Literal[
                    "description",
                    "id",
                    "properties",
                    "published_at",
                    "required",
                    "status",
                    "title",
                    "visibility",
                ]
            ]
            | None,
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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
    async def get_data_sources(
        self,
        *,
        fields_data_source: Annotated[
            list[Literal["description", "id", "namespace", "title", "visibility"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace_filter`: `equals` (string)"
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
            list[Literal["description", "id", "namespace", "title", "visibility"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace_filter`: `equals` (string)"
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
            list[Literal["description", "id", "namespace", "title", "visibility"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `namespace_filter`: `equals` (string)"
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
            filter_schema={"namespace_filter": {"operators": ["equals"]}},
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_draft_schema_for_object_type(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object type.")],
        *,
        fields_object_schema: Annotated[
            list[
                Literal[
                    "description",
                    "id",
                    "properties",
                    "published_at",
                    "required",
                    "status",
                    "title",
                    "visibility",
                ]
            ]
            | None,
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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

    @requires_dict_responses_for_sparse_fields
    async def get_object_feed(
        self,
        id: str,
        *,
        fields_object_feed: Annotated[
            list[_ObjectFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> FeedResponseDataWrapper | _D:
        """Get Object Feed.

        Retrieve a single object feed.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-feeds/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_feed is not None:
            params["fields[object-feed]"] = ",".join(
                str(_x) for _x in fields_object_feed
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FeedResponseDataWrapper | _D",
            _to_response(
                FeedResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_feed,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-feeds/{id}",
            summary="Get Object Feed",
            description="Retrieve a single object feed.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_feeds(
        self,
        *,
        fields_object_feed: Annotated[
            list[_ObjectFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> FeedResponseDataListWrapper | _D:
        """Get Object Feeds.

        List the object feeds for an object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/object-feeds"
        params: dict[str, Any] = {}
        if fields_object_feed is not None:
            params["fields[object-feed]"] = ",".join(
                str(_x) for _x in fields_object_feed
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FeedResponseDataListWrapper | _D",
            _to_response(
                FeedResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_object_feeds(
        self,
        *,
        fields_object_feed: Annotated[
            list[_ObjectFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FeedResponseDataListWrapper | _D]:
        """Iterate every page of `/api/object-feeds`, calling `get_object_feeds`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_object_feeds(
                fields_object_feed=fields_object_feed,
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

    async def iter_object_feeds_items(
        self,
        *,
        fields_object_feed: Annotated[
            list[_ObjectFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FeedResponseData | _D]:
        """Iterate every resource of `/api/object-feeds`, across pages: the
        items of each page `iter_object_feeds` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_object_feeds`).
        """
        async for page in self.iter_object_feeds(
            fields_object_feed=fields_object_feed,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_object_feeds,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-feeds",
            summary="Get Object Feeds",
            description="List the object feeds for an object type.\n\nA `filter` on `object_type_id` is required.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"object_type_id": {"operators": ["equals"]}},
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_filter(
        self,
        id: str,
        *,
        fields_object_filter: Annotated[
            list[_ObjectFilterFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> FilterResponseDataWrapper | _D:
        """Get Object Filter.

        Retrieve a single object filter.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-filters/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_filter is not None:
            params["fields[object-filter]"] = ",".join(
                str(_x) for _x in fields_object_filter
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FilterResponseDataWrapper | _D",
            _to_response(
                FilterResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_filter,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-filters/{id}",
            summary="Get Object Filter",
            description="Retrieve a single object filter.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_filters(
        self,
        *,
        fields_object_filter: Annotated[
            list[_ObjectFilterFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> FilterResponseDataListWrapper | _D:
        """Get Object Filters.

        List the object filters for an object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/object-filters"
        params: dict[str, Any] = {}
        if fields_object_filter is not None:
            params["fields[object-filter]"] = ",".join(
                str(_x) for _x in fields_object_filter
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FilterResponseDataListWrapper | _D",
            _to_response(
                FilterResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_object_filters(
        self,
        *,
        fields_object_filter: Annotated[
            list[_ObjectFilterFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FilterResponseDataListWrapper | _D]:
        """Iterate every page of `/api/object-filters`, calling `get_object_filters`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_object_filters(
                fields_object_filter=fields_object_filter,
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

    async def iter_object_filters_items(
        self,
        *,
        fields_object_filter: Annotated[
            list[_ObjectFilterFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FilterResponseData | _D]:
        """Iterate every resource of `/api/object-filters`, across pages: the
        items of each page `iter_object_filters` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_object_filters`).
        """
        async for page in self.iter_object_filters(
            fields_object_filter=fields_object_filter,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_object_filters,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-filters",
            summary="Get Object Filters",
            description="List the object filters for an object type.\n\nA `filter` on `object_type_id` is required.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"object_type_id": {"operators": ["equals"]}},
        ),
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
    ) -> GetSchemaResponseV2 | _D:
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetSchemaResponseV2 | _D",
            _to_response(
                GetSchemaResponseV2, raw, return_dict=self._return_dict, nullable=False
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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
    async def get_object_scoring_algorithm(
        self,
        id: str,
        *,
        fields_object_scoring_algorithm: Annotated[
            list[_ObjectScoringAlgorithmFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ScoringAlgorithmResponseDataWrapper | _D:
        """Get Object Scoring Algorithm.

        Retrieve a single object scoring algorithm.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-scoring-algorithms/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_scoring_algorithm is not None:
            params["fields[object-scoring-algorithm]"] = ",".join(
                str(_x) for _x in fields_object_scoring_algorithm
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ScoringAlgorithmResponseDataWrapper | _D",
            _to_response(
                ScoringAlgorithmResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_scoring_algorithm,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-scoring-algorithms/{id}",
            summary="Get Object Scoring Algorithm",
            description="Retrieve a single object scoring algorithm.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_scoring_algorithms(
        self,
        *,
        fields_object_scoring_algorithm: Annotated[
            list[_ObjectScoringAlgorithmFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> ScoringAlgorithmResponseDataListWrapper | _D:
        """Get Object Scoring Algorithms.

        List the object scoring algorithms for an object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/object-scoring-algorithms"
        params: dict[str, Any] = {}
        if fields_object_scoring_algorithm is not None:
            params["fields[object-scoring-algorithm]"] = ",".join(
                str(_x) for _x in fields_object_scoring_algorithm
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ScoringAlgorithmResponseDataListWrapper | _D",
            _to_response(
                ScoringAlgorithmResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_object_scoring_algorithms(
        self,
        *,
        fields_object_scoring_algorithm: Annotated[
            list[_ObjectScoringAlgorithmFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ScoringAlgorithmResponseDataListWrapper | _D]:
        """Iterate every page of `/api/object-scoring-algorithms`, calling `get_object_scoring_algorithms`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_object_scoring_algorithms(
                fields_object_scoring_algorithm=fields_object_scoring_algorithm,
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

    async def iter_object_scoring_algorithms_items(
        self,
        *,
        fields_object_scoring_algorithm: Annotated[
            list[_ObjectScoringAlgorithmFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ScoringAlgorithmResponseData | _D]:
        """Iterate every resource of `/api/object-scoring-algorithms`, across pages: the
        items of each page `iter_object_scoring_algorithms` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_object_scoring_algorithms`).
        """
        async for page in self.iter_object_scoring_algorithms(
            fields_object_scoring_algorithm=fields_object_scoring_algorithm,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_object_scoring_algorithms,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-scoring-algorithms",
            summary="Get Object Scoring Algorithms",
            description="List the object scoring algorithms for an object type.\n\nA `filter` on `object_type_id` is required.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"object_type_id": {"operators": ["equals"]}},
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_sort(
        self,
        id: str,
        *,
        fields_object_sort: Annotated[
            list[_ObjectSortFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SortResponseDataWrapper | _D:
        """Get Object Sort.

        Retrieve a single object sort.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-sorts/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_sort is not None:
            params["fields[object-sort]"] = ",".join(
                str(_x) for _x in fields_object_sort
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "SortResponseDataWrapper | _D",
            _to_response(
                SortResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_object_sort,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-sorts/{id}",
            summary="Get Object Sort",
            description="Retrieve a single object sort.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_object_sorts(
        self,
        *,
        fields_object_sort: Annotated[
            list[_ObjectSortFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> SortResponseDataListWrapper | _D:
        """Get Object Sorts.

        List the object sorts for an object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/object-sorts"
        params: dict[str, Any] = {}
        if fields_object_sort is not None:
            params["fields[object-sort]"] = ",".join(
                str(_x) for _x in fields_object_sort
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "SortResponseDataListWrapper | _D",
            _to_response(
                SortResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_object_sorts(
        self,
        *,
        fields_object_sort: Annotated[
            list[_ObjectSortFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SortResponseDataListWrapper | _D]:
        """Iterate every page of `/api/object-sorts`, calling `get_object_sorts`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_object_sorts(
                fields_object_sort=fields_object_sort,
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

    async def iter_object_sorts_items(
        self,
        *,
        fields_object_sort: Annotated[
            list[_ObjectSortFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SortResponseData | _D]:
        """Iterate every resource of `/api/object-sorts`, across pages: the
        items of each page `iter_object_sorts` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_object_sorts`).
        """
        async for page in self.iter_object_sorts(
            fields_object_sort=fields_object_sort,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_object_sorts,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-sorts",
            summary="Get Object Sorts",
            description="List the object sorts for an object type.\n\nA `filter` on `object_type_id` is required.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"object_type_id": {"operators": ["equals"]}},
        ),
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
    ) -> GetTypeResponseV2 | _D:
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetTypeResponseV2 | _D",
            _to_response(
                GetTypeResponseV2, raw, return_dict=self._return_dict, nullable=False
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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
                description="Allowed field(s)/operator(s): `namespace_filter`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["current-schema", "draft-schema"]] | None,
            Field(description="Include related current-schema or draft-schema."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTypeResponseV2Collection | _D:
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetTypeResponseV2Collection | _D",
            _to_response(
                GetTypeResponseV2Collection,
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
            filter_schema={"namespace_filter": {"operators": ["equals"]}},
        ),
    )

    async def get_profile_ids_for_object_record(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_relationship_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 1000.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ProfileResponseIdOnlyDataListWrapper | _D:
        """Get Profile IDs for Object Record.

        Get the IDs of profiles related to an object record.

        Scopes: `custom-objects:read`, `profiles:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-records/{_path_segment(id)}/relationships/profiles"
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ProfileResponseIdOnlyDataListWrapper | _D",
            _to_response(
                ProfileResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profile_ids_for_object_record(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_relationship_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 1000.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/object-records/{id}/relationships/profiles`, calling `get_profile_ids_for_object_record`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profile_ids_for_object_record(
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

    async def iter_profile_ids_for_object_record_items(
        self,
        id: str,
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_relationship_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 100. Min: 1. Max: 1000.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/object-records/{id}/relationships/profiles`, across pages: the
        items of each page `iter_profile_ids_for_object_record` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profile_ids_for_object_record`).
        """
        async for page in self.iter_profile_ids_for_object_record(
            id=id, filter=filter, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profile_ids_for_object_record,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-records/{id}/relationships/profiles",
            summary="Get Profile IDs for Object Record",
            description="Get the IDs of profiles related to an object record.\n\nA filter on `object_type_relationship_id` is required when the record's object type has more than one profile relationship.",
            scopes=("custom-objects:read", "profiles:read"),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"object_type_relationship_id": {"operators": ["equals"]}},
        ),
    )

    get_object_record_relationships_profiles = _deprecated_alias(
        "get_object_record_relationships_profiles", "get_profile_ids_for_object_record"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profile_record_set(
        self,
        id: str,
        *,
        fields_profile_record_set: Annotated[
            list[_ProfileRecordSetFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ProfileRecordSetResponseDataWrapper | _D:
        """Get Profile Record Set.

        Retrieve a single profile record set.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/profile-record-sets/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_profile_record_set is not None:
            params["fields[profile-record-set]"] = ",".join(
                str(_x) for _x in fields_profile_record_set
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ProfileRecordSetResponseDataWrapper | _D",
            _to_response(
                ProfileRecordSetResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_profile_record_set,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-record-sets/{id}",
            summary="Get Profile Record Set",
            description="Retrieve a single profile record set.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_profile_record_sets(
        self,
        *,
        fields_profile_record_set: Annotated[
            list[_ProfileRecordSetFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> ProfileRecordSetResponseDataListWrapper | _D:
        """Get Profile Record Sets.

        List the profile record sets for an object type.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/profile-record-sets"
        params: dict[str, Any] = {}
        if fields_profile_record_set is not None:
            params["fields[profile-record-set]"] = ",".join(
                str(_x) for _x in fields_profile_record_set
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ProfileRecordSetResponseDataListWrapper | _D",
            _to_response(
                ProfileRecordSetResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_profile_record_sets(
        self,
        *,
        fields_profile_record_set: Annotated[
            list[_ProfileRecordSetFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileRecordSetResponseDataListWrapper | _D]:
        """Iterate every page of `/api/profile-record-sets`, calling `get_profile_record_sets`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_profile_record_sets(
                fields_profile_record_set=fields_profile_record_set,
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

    async def iter_profile_record_sets_items(
        self,
        *,
        fields_profile_record_set: Annotated[
            list[_ProfileRecordSetFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `object_type_id`: `equals` (string)"
            ),
        ] = None,
        page_size: Annotated[int | None, Field(description="Page size")] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ProfileRecordSetResponseData | _D]:
        """Iterate every resource of `/api/profile-record-sets`, across pages: the
        items of each page `iter_profile_record_sets` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_profile_record_sets`).
        """
        async for page in self.iter_profile_record_sets(
            fields_profile_record_set=fields_profile_record_set,
            filter=filter,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_profile_record_sets,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/profile-record-sets",
            summary="Get Profile Record Sets",
            description="List the profile record sets for an object type.\n\nA `filter` on `object_type_id` is required.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={"object_type_id": {"operators": ["equals"]}},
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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

    async def get_record_ids_for_object_feed(
        self,
        id: str,
        *,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> RecordResponseIdOnlyDataListWrapper | _D:
        """Get Record IDs for Object Feed.

        List the records that currently qualify for a feed, based on the feed's filter.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-feeds/{_path_segment(id)}/relationships/object-records"
        params: dict[str, Any] = {}
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "RecordResponseIdOnlyDataListWrapper | _D",
            _to_response(
                RecordResponseIdOnlyDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_record_ids_for_object_feed(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResponseIdOnlyDataListWrapper | _D]:
        """Iterate every page of `/api/object-feeds/{id}/relationships/object-records`, calling `get_record_ids_for_object_feed`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_record_ids_for_object_feed(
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

    async def iter_record_ids_for_object_feed_items(
        self,
        id: str,
        *,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResponseIdOnlyData | _D]:
        """Iterate every resource of `/api/object-feeds/{id}/relationships/object-records`, across pages: the
        items of each page `iter_record_ids_for_object_feed` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_record_ids_for_object_feed`).
        """
        async for page in self.iter_record_ids_for_object_feed(
            id=id, page_size=page_size, request_options=request_options
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_record_ids_for_object_feed,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-feeds/{id}/relationships/object-records",
            summary="Get Record IDs for Object Feed",
            description="List the records that currently qualify for a feed, based on the feed's filter.\n\nOn the `/relationships/object-records` URL, only each record's type and ID are returned.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_feed_relationships_records = _deprecated_alias(
        "get_object_feed_relationships_records", "get_record_ids_for_object_feed"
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
        search: Annotated[
            str | None,
            Field(
                description="Search query to filter object records by indexed properties."
            ),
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
        if search is not None:
            params["search"] = search
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
        search: Annotated[
            str | None,
            Field(
                description="Search query to filter object records by indexed properties."
            ),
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
                search=search,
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
        search: Annotated[
            str | None,
            Field(
                description="Search query to filter object records by indexed properties."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResourceIdentifier | _D]:
        """Iterate every resource of `/api/object-types/{id}/relationships/object-records`, across pages: the
        items of each page `iter_record_ids_for_object_type` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_record_ids_for_object_type`).
        """
        async for page in self.iter_record_ids_for_object_type(
            id=id, page_size=page_size, search=search, request_options=request_options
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
    async def get_records_for_object_feed(
        self,
        id: str,
        *,
        fields_object_record: Annotated[
            list[Literal["created_at", "id", "properties", "updated_at"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> RecordResponseDataListWrapper | _D:
        """Get Records for Object Feed.

        List the records that currently qualify for a feed, based on the feed's filter.

        Scopes: `custom-objects:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/object-feeds/{_path_segment(id)}/object-records"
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "RecordResponseDataListWrapper | _D",
            _to_response(
                RecordResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_records_for_object_feed(
        self,
        id: str,
        *,
        fields_object_record: Annotated[
            list[Literal["created_at", "id", "properties", "updated_at"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResponseDataListWrapper | _D]:
        """Iterate every page of `/api/object-feeds/{id}/object-records`, calling `get_records_for_object_feed`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_records_for_object_feed(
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

    async def iter_records_for_object_feed_items(
        self,
        id: str,
        *,
        fields_object_record: Annotated[
            list[Literal["created_at", "id", "properties", "updated_at"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 50. Min: 1. Max: 100.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[RecordResponseData | _D]:
        """Iterate every resource of `/api/object-feeds/{id}/object-records`, across pages: the
        items of each page `iter_records_for_object_feed` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_records_for_object_feed`).
        """
        async for page in self.iter_records_for_object_feed(
            id=id,
            fields_object_record=fields_object_record,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_records_for_object_feed,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/object-feeds/{id}/object-records",
            summary="Get Records for Object Feed",
            description="List the records that currently qualify for a feed, based on the feed's filter.\n\nOn the `/relationships/object-records` URL, only each record's type and ID are returned.",
            scopes=("custom-objects:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_object_feed_records = _deprecated_alias(
        "get_object_feed_records", "get_records_for_object_feed"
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
        search: Annotated[
            str | None,
            Field(
                description="Search query to filter object records by indexed properties."
            ),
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
        if search is not None:
            params["search"] = search
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
        search: Annotated[
            str | None,
            Field(
                description="Search query to filter object records by indexed properties."
            ),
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
                search=search,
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
        search: Annotated[
            str | None,
            Field(
                description="Search query to filter object records by indexed properties."
            ),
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
            search=search,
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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
            list[
                Literal[
                    "description",
                    "id",
                    "properties",
                    "published_at",
                    "required",
                    "status",
                    "title",
                    "visibility",
                ]
            ]
            | None,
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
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
        raw = await self._t.request(
            "GET", path, revision=_BETA_REVISION, options=request_options
        )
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
    async def update_object_feed(
        self,
        id: str,
        body: FeedUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateObjectFeedAttributes | FeedUpdateRequestRequest | None = None,
        relationships: UpdateObjectFeedRelationships | None = None,
        fields_object_feed: Annotated[
            list[_ObjectFeedFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> FeedResponseDataWrapper | _D | None:
        """Update Object Feed.

        Update an object feed.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        `data.id` comes from the `id` argument.
        """
        path = f"/api/object-feeds/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_feed is not None:
            params["fields[object-feed]"] = ",".join(
                str(_x) for _x in fields_object_feed
            )
        payload = _build_body(
            FeedUpdateRequestRequestDataWrapper,
            body,
            resource_type="object-feed",
            path_id=id,
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "object-filter": ("object-filter", "object-filter", False),
                "object-sort": ("object-sort", "object-sort", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FeedResponseDataWrapper | _D | None",
            _to_response(
                FeedResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_object_feed,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-feeds/{id}",
            summary="Update Object Feed",
            description="Update an object feed.\n\nA feed always has a sort, so `object_sort` cannot be set to null or an empty string; the request is rejected. A feed can have no filter.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_object_filter(
        self,
        id: str,
        body: FilterUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateObjectFilterAttributes
        | FilterUpdateRequestRequest
        | None = None,
        fields_object_filter: Annotated[
            list[_ObjectFilterFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> FilterResponseDataWrapper | _D | None:
        """Update Object Filter.

        Update an object filter.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/object-filters/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_filter is not None:
            params["fields[object-filter]"] = ",".join(
                str(_x) for _x in fields_object_filter
            )
        payload = _build_body(
            FilterUpdateRequestRequestDataWrapper,
            body,
            resource_type="object-filter",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "FilterResponseDataWrapper | _D | None",
            _to_response(
                FilterResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_object_filter,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-filters/{id}",
            summary="Update Object Filter",
            description="Update an object filter.\n\nThe request is rejected if the stored filter contains conditions this API revision cannot represent, because the update would overwrite them.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_object_schema(
        self,
        id: Annotated[str, Field(description="The ULID ID of the object schema.")],
        body: SchemaPartialUpdateQueryV2 | dict[str, Any] | None = None,
        *,
        attributes: UpdateObjectSchemaAttributes
        | SchemaPartialUpdateQueryV2ResourceAttributes
        | None = None,
        fields_object_schema: Annotated[
            list[_ObjectSchemaFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchSchemaResponseV2 | _D | None:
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
            SchemaPartialUpdateQueryV2,
            body,
            resource_type="object-schema",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "PatchSchemaResponseV2 | _D | None",
            _to_response(
                PatchSchemaResponseV2, raw, return_dict=self._return_dict, nullable=True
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
        await self._t.request(
            "PATCH",
            path,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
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

    @requires_dict_responses_for_sparse_fields
    async def update_object_scoring_algorithm(
        self,
        id: str,
        body: ScoringAlgorithmUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateObjectScoringAlgorithmAttributes
        | ScoringAlgorithmUpdateRequestRequest
        | None = None,
        fields_object_scoring_algorithm: Annotated[
            list[_ObjectScoringAlgorithmFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ScoringAlgorithmResponseDataWrapper | _D | None:
        """Update Object Scoring Algorithm.

        Update an object scoring algorithm.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/object-scoring-algorithms/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_scoring_algorithm is not None:
            params["fields[object-scoring-algorithm]"] = ",".join(
                str(_x) for _x in fields_object_scoring_algorithm
            )
        payload = _build_body(
            ScoringAlgorithmUpdateRequestRequestDataWrapper,
            body,
            resource_type="object-scoring-algorithm",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ScoringAlgorithmResponseDataWrapper | _D | None",
            _to_response(
                ScoringAlgorithmResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_object_scoring_algorithm,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-scoring-algorithms/{id}",
            summary="Update Object Scoring Algorithm",
            description="Update an object scoring algorithm.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_object_sort(
        self,
        id: str,
        body: SortUpdateRequestRequestDataWrapper | dict[str, Any] | None = None,
        *,
        attributes: UpdateObjectSortAttributes | SortUpdateRequestRequest | None = None,
        fields_object_sort: Annotated[
            list[_ObjectSortFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> SortResponseDataWrapper | _D | None:
        """Update Object Sort.

        Update an object sort.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/object-sorts/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_object_sort is not None:
            params["fields[object-sort]"] = ",".join(
                str(_x) for _x in fields_object_sort
            )
        payload = _build_body(
            SortUpdateRequestRequestDataWrapper,
            body,
            resource_type="object-sort",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "SortResponseDataWrapper | _D | None",
            _to_response(
                SortResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_object_sort,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/object-sorts/{id}",
            summary="Update Object Sort",
            description="Update an object sort.\n\nWhen `ranking_cascade` is provided, it fully replaces the existing cascade.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_profile_record_set(
        self,
        id: str,
        body: ProfileRecordSetUpdateRequestRequestDataWrapper
        | dict[str, Any]
        | None = None,
        *,
        attributes: UpdateProfileRecordSetAttributes
        | ProfileRecordSetUpdateRequestRequest
        | None = None,
        fields_profile_record_set: Annotated[
            list[_ProfileRecordSetFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ProfileRecordSetResponseDataWrapper | _D | None:
        """Update Profile Record Set.

        Update a profile record set.

        Scopes: `custom-objects:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/profile-record-sets/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_profile_record_set is not None:
            params["fields[profile-record-set]"] = ",".join(
                str(_x) for _x in fields_profile_record_set
            )
        payload = _build_body(
            ProfileRecordSetUpdateRequestRequestDataWrapper,
            body,
            resource_type="profile-record-set",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ProfileRecordSetResponseDataWrapper | _D | None",
            _to_response(
                ProfileRecordSetResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_profile_record_set,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/profile-record-sets/{id}",
            summary="Update Profile Record Set",
            description="Update a profile record set.",
            scopes=("custom-objects:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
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
        await self._t.request(
            "PATCH",
            path,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
        )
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
            "PATCH",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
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
