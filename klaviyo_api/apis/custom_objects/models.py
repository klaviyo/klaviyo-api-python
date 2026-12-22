from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class APISchemaPropertyType(OpenStrEnum):
    """
    The type of the schema property
    """

    boolean = "boolean"
    float = "float"
    int = "int"
    list_str = "list_str"
    string = "string"
    timestamp = "timestamp"


class APISchemaProperty(KlaviyoModel):
    id: Annotated[
        int,
        Field(
            description="The ID of the schema property. Must be a postive integer.",
            examples=[1],
        ),
    ]
    name: Annotated[
        str,
        Field(description="The name of the schema property", examples=["service_plan"]),
    ]
    type: Annotated[
        APISchemaPropertyType,
        Field(
            description="The type of the schema property", title="APISchemaPropertyType"
        ),
    ]
    description: Annotated[
        str | None, Field(description="The description of the schema property")
    ] = ""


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


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class ConstantPropertyMapping(KlaviyoModel):
    id: Annotated[
        int, Field(description="Property ID. Must be a positive integer.", examples=[1])
    ]
    type: Annotated[
        Literal["constant"],
        Field(
            description="String literal for serialization",
            title="ConstantPropertyMappingType",
        ),
    ] = "constant"
    value: Annotated[
        int | float | str | bool,
        Field(
            description="Constant value assigned to every record", examples=["active"]
        ),
    ]


class CustomRelationshipSourceUpdateStrategy(OpenStrEnum):
    """
    Strategy for updating relationships with each new RawDataRecord ingestion
    """

    additive = "additive"
    replace_from_origin = "replace_from_origin"


class CustomRelationshipSource(KlaviyoModel):
    source_id: Annotated[
        str,
        Field(
            description="Data source ULID ID", examples=["01JXKX2HM7NV4QPTR5WE8BF6GY"]
        ),
    ]
    type: Annotated[
        Literal["custom-object"],
        Field(
            description="String literal for serialization",
            title="CustomRelationshipSourceType",
        ),
    ]
    id_path: Annotated[
        str,
        Field(
            description="JSONPath data selector to owning ID",
            examples=["$['object_record']['subscription_id']"],
        ),
    ]
    related_id_path: Annotated[
        str,
        Field(
            description="JSONPath data selector to related ID",
            examples=["$['object_record']['pet_id']"],
        ),
    ]
    update_strategy: Annotated[
        CustomRelationshipSourceUpdateStrategy | None,
        Field(
            description="Strategy for updating relationships with each new RawDataRecord ingestion",
            examples=["replace_from_origin"],
            title="CustomRelationshipSourceUpdateStrategy",
        ),
    ] = "replace_from_origin"


class DataSourceCreateQueryVisibility(StrEnum):
    """
    Visibility of data source.
    """

    private = "private"
    shared = "shared"


class DataSourceCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: Annotated[
        str,
        Field(
            description="The title of the data source. Must be between 1 and 255 characters and unique within the namespace."
        ),
    ]
    visibility: Annotated[
        DataSourceCreateQueryVisibility | None,
        Field(
            description="Visibility of data source.",
            examples=["private"],
            title="DataSourceCreateQueryVisibility",
        ),
    ] = "private"
    description: str | None = ""
    namespace: Annotated[
        str | None,
        Field(
            description="The namespace of the data source.", examples=["custom-objects"]
        ),
    ] = "custom-objects"


class DataSourceEnum(RootModel[Literal["data-source"]]):
    root: Annotated[Literal["data-source"], Field(title="DataSourceEnum")]


class DataSourceResourceIdentifier(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["data-source"], Field(title="DataSourceEnum")] = (
        "data-source"
    )
    id: str


class DataSourceRecordBulkCreateJobCreateQueryRelationshipsDataSource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        DataSourceResourceIdentifier, Field(title="DataSourceResourceIdentifier")
    ]


class DataSourceRecordBulkCreateJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data_source: Annotated[
        DataSourceRecordBulkCreateJobCreateQueryRelationshipsDataSource,
        Field(
            alias="data-source",
            title="DataSourceRecordBulkCreateJobCreateQueryRelationshipsDataSource",
        ),
    ]


class DataSourceRecordCreateJobCreateQueryRelationshipsDataSource(
    DataSourceRecordBulkCreateJobCreateQueryRelationshipsDataSource
):
    pass


class DataSourceRecordCreateJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data_source: Annotated[
        DataSourceRecordCreateJobCreateQueryRelationshipsDataSource,
        Field(
            alias="data-source",
            title="DataSourceRecordCreateJobCreateQueryRelationshipsDataSource",
        ),
    ]


class DataSourceRecordAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    record: Annotated[dict[str, Any], Field(title="DataSourceRecordRecord")]


class DataSourceRecordResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["data-source-record"], Field(title="DataSourceRecordEnum")
    ] = "data-source-record"
    attributes: Annotated[
        DataSourceRecordAttributes, Field(title="DataSourceRecordAttributes")
    ]


class DataSourceResponseVisibility(OpenStrEnum):
    """
    The status of the data source
    """

    private = "private"
    shared = "shared"


class DataSourceResponseAttributes(KlaviyoModel):
    title: Annotated[
        str,
        Field(description="The title of the data source", examples=["Pet Care CRM"]),
    ]
    visibility: Annotated[
        DataSourceResponseVisibility,
        Field(
            description="The status of the data source",
            title="DataSourceResponseVisibility",
        ),
    ]
    description: Annotated[
        str,
        Field(
            description="The description of the data source",
            examples=["Subscription records exported from the pet care CRM"],
        ),
    ]
    namespace: Annotated[
        str,
        Field(
            description="The namespace of the data source", examples=["custom-objects"]
        ),
    ]


class EmbeddedSchemaStatus(StrEnum):
    """
    The status of this object schema
    """

    active = "active"
    draft = "draft"


class IngestionLogErrorDetail(KlaviyoModel):
    code: Annotated[
        str,
        Field(
            description="The machine-readable validation error code.",
            examples=["string_type"],
        ),
    ]
    message: Annotated[
        str,
        Field(
            description="The human-readable validation error message.",
            examples=["Input should be a valid string"],
        ),
    ]
    property: Annotated[
        str,
        Field(
            description="The path of the record property that failed validation.",
            examples=["related_items"],
        ),
    ]
    invalid_value: Annotated[
        str | None,
        Field(
            description="The value that failed validation, JSON-encoded as a string.",
            examples=['["A1B2C3","D4E5F6"]'],
        ),
    ] = None


class IngestionLogResponseStatus(OpenStrEnum):
    """
    The severity of the log entry.
    """

    error = "error"
    info = "info"
    warning = "warning"


class IngestionLogResponseAttributes(KlaviyoModel):
    status: Annotated[
        IngestionLogResponseStatus,
        Field(
            description="The severity of the log entry.",
            examples=["error"],
            title="IngestionLogResponseStatus",
        ),
    ]
    event_type: Annotated[
        Literal["validation_error"],
        Field(
            description="The type of ingestion event that produced this log entry.",
            examples=["validation_error"],
            title="IngestionLogResponseEventType",
        ),
    ]
    timestamp: Annotated[
        AwareDatetime,
        Field(
            description="The date and time when the event occurred.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    summary: Annotated[
        str,
        Field(
            description="A short human-readable summary of the event.",
            examples=["1 validation error for A3LD92"],
        ),
    ]
    errors: Annotated[
        list[IngestionLogErrorDetail],
        Field(
            description="The validation errors for this event. Empty when no structured error detail is available; see `summary` in that case."
        ),
    ]


class Links(KlaviyoModel):
    self: str


class RecordEnum(RootModel[Literal["object-record"]]):
    root: Annotated[Literal["object-record"], Field(title="RecordEnum")]


class RecordResponseAttributes(KlaviyoModel):
    record_properties: Annotated[
        dict[str, Any],
        Field(
            description="The properties of this object record as defined by the object schema",
            title="RecordResponseRecordProperties",
        ),
    ]


class RecordResponseResource(KlaviyoModel):
    type: Annotated[Literal["object-record"], Field(title="RecordEnum")] = (
        "object-record"
    )
    id: Annotated[
        str,
        Field(
            description="The compound ID of the object record, formatted as object_type_id:::object_record_id",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD:::sub-001"],
        ),
    ]
    attributes: Annotated[
        RecordResponseAttributes, Field(title="RecordResponseAttributes")
    ]
    links: Links


class SchemaCreateQueryStatus(StrEnum):
    """
    The status to create this object schema in. Defaults to `draft`. Setting `active` activates the schema immediately; while activation is in progress, reads may report a `publishing` status.
    """

    active = "active"
    draft = "draft"


class SchemaEnum(RootModel[Literal["object-schema"]]):
    root: Annotated[Literal["object-schema"], Field(title="SchemaEnum")]


class SchemaPartialUpdateQueryStatus(StrEnum):
    """
    The status to move this object schema to. Only `active` and `draft` may be written; setting `active` activates the schema. While activation is in progress, reads may report a `publishing` status.
    """

    active = "active"
    draft = "draft"


class SchemaPartialUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: Annotated[
        str | None, Field(description="The title for this object schema")
    ] = None
    properties: Annotated[
        list[APISchemaProperty] | None,
        Field(description="Properties of the object schema"),
    ] = None
    description: Annotated[
        str | None, Field(description="The description of this object schema")
    ] = None
    status: Annotated[
        SchemaPartialUpdateQueryStatus | None,
        Field(
            description="The status to move this object schema to. Only `active` and `draft` may be written; setting `active` activates the schema. While activation is in progress, reads may report a `publishing` status.",
            title="SchemaPartialUpdateQueryStatus",
        ),
    ] = None
    required: Annotated[
        list[str] | None,
        Field(description="Properties that are required on the object schema"),
    ] = None


class SchemaPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str | None,
        Field(
            description="The ULID ID of the object schema.",
            examples=["01K61DKJ7EKJ0ES9VE456XF5JG"],
        ),
    ] = None
    attributes: Annotated[
        SchemaPartialUpdateQueryAttributes,
        Field(title="SchemaPartialUpdateQueryAttributes"),
    ]


class SchemaRelationshipCreateMeta(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(description="The name of the relationship", examples=["subscription"]),
    ]
    description: Annotated[
        str | None,
        Field(
            description="The description of the relationship",
            examples=["The subscription this pet is enrolled in"],
        ),
    ] = ""


class SchemaRelationshipCreateQueryItem(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the related object schema.",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]
    meta: SchemaRelationshipCreateMeta | None = None


class SchemaRelationshipCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[SchemaRelationshipCreateQueryItem]


class SchemaRelationshipDeleteMeta(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    relationship_id: Annotated[
        str,
        Field(
            description="The ULID ID of the relationship.",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]


class SchemaRelationshipDeleteQueryItem(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the related object schema.",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]
    meta: SchemaRelationshipDeleteMeta | None = None


class SchemaRelationshipDeleteQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[SchemaRelationshipDeleteQueryItem]


class SchemaRelationshipMeta(KlaviyoModel):
    relationship_id: Annotated[
        str,
        Field(
            description="The ULID ID of the relationship.",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]
    name: Annotated[
        str,
        Field(description="The name of the relationship", examples=["subscription"]),
    ]
    description: Annotated[
        str | None,
        Field(
            description="The description of the relationship",
            examples=["The subscription this pet is enrolled in"],
        ),
    ] = None


class SchemaRelationshipResponseResource(KlaviyoModel):
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")]
    id: Annotated[
        str,
        Field(
            description="A compound ID uniquely identifying this relationship, in the format '{related_schema_id}:::{relationship_name}'.",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD:::subscription"],
        ),
    ]
    links: Links
    meta: SchemaRelationshipMeta | None = None


class SchemaRelationshipUpdateMeta(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    relationship_id: Annotated[
        str,
        Field(
            description="The ULID ID of the relationship.",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]
    name: Annotated[
        str | None,
        Field(description="The name of the relationship", examples=["subscription"]),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="The description of the relationship",
            examples=["The subscription this pet is enrolled in"],
        ),
    ] = None


class SchemaResponseStatus(OpenStrEnum):
    """
    The status of this object schema
    """

    active = "active"
    draft = "draft"
    publishing = "publishing"
    undefined = "undefined"


class SchemaResponseVisibility(OpenStrEnum):
    """
    The visibility of this object schema
    """

    private = "private"
    shared = "shared"


class SchemaResponseAttributes(KlaviyoModel):
    title: Annotated[str, Field(description="The title for this object schema")]
    description: Annotated[
        str, Field(description="The description of this object schema")
    ]
    status: Annotated[
        SchemaResponseStatus,
        Field(
            description="The status of this object schema", title="SchemaResponseStatus"
        ),
    ]
    properties: Annotated[
        list[APISchemaProperty], Field(description="Properties of the object schema")
    ]
    required: Annotated[
        list[str],
        Field(description="Properties that are required on the object schema"),
    ]
    published_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this object schema was activated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    visibility: Annotated[
        SchemaResponseVisibility,
        Field(
            description="The visibility of this object schema",
            title="SchemaResponseVisibility",
        ),
    ]


class SchemaResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")]
    id: str


class TypeCreateQueryVisibility(StrEnum):
    """
    The visibility of this object type
    """

    private = "private"
    shared = "shared"


class TypeEnum(RootModel[Literal["object-type"]]):
    root: Annotated[Literal["object-type"], Field(title="TypeEnum")]


class TypeRelationshipMeta(KlaviyoModel):
    relationship_id: Annotated[
        str,
        Field(
            description="The ULID ID of the relationship",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]
    name: Annotated[
        str,
        Field(description="The name of the relationship", examples=["subscription"]),
    ]
    description: Annotated[
        str | None,
        Field(
            description="The description of the relationship",
            examples=["The subscription this pet is enrolled in"],
        ),
    ] = None


class TypeRelationshipResponseResource(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")]
    id: Annotated[
        str,
        Field(
            description="A compound ID uniquely identifying this relationship, in the format '{related_object_type_id}:::{relationship_name}'.",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD:::subscription"],
        ),
    ]
    links: Links
    meta: TypeRelationshipMeta | None = None


class TypeResponseStatus(OpenStrEnum):
    """
    The status of the schema associated with this object type
    """

    active = "active"
    draft = "draft"
    publishing = "publishing"
    undefined = "undefined"


class TypeResponseAttributes(KlaviyoModel):
    title: Annotated[
        str,
        Field(
            description="The title for this object type",
            examples=["Pet Care Subscription"],
        ),
    ]
    description: Annotated[
        str, Field(description="The description of this object type")
    ]
    status: Annotated[
        TypeResponseStatus,
        Field(
            description="The status of the schema associated with this object type",
            title="TypeResponseStatus",
        ),
    ]
    namespace: Annotated[
        str,
        Field(
            description="The namespace of this object type. Either `custom-objects` or `applications/<application_id>`, where `<application_id>` is the ULID of the OAuth application that owns the object type."
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time when this object type was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time when this object type was last updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]


class TypeResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    id: str


class PatchSchemaResponseAttributes(KlaviyoModel):
    title: Annotated[str, Field(description="The title for this object schema")]
    description: Annotated[
        str, Field(description="The description of this object schema")
    ]
    status: Annotated[
        SchemaResponseStatus,
        Field(
            description="The status of this object schema",
            title="PatchSchemaResponseStatus",
        ),
    ]
    properties: Annotated[
        list[APISchemaProperty], Field(description="Properties of the object schema")
    ]
    required: Annotated[
        list[str],
        Field(description="Properties that are required on the object schema"),
    ]
    published_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this object schema was activated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    visibility: Annotated[
        SchemaResponseVisibility,
        Field(
            description="The visibility of this object schema",
            title="PatchSchemaResponseVisibility",
        ),
    ]


class PostDataSourceResponseAttributes(KlaviyoModel):
    title: Annotated[
        str,
        Field(description="The title of the data source", examples=["Pet Care CRM"]),
    ]
    visibility: Annotated[
        DataSourceResponseVisibility,
        Field(
            description="The status of the data source",
            title="PostDataSourceResponseVisibility",
        ),
    ]
    description: Annotated[
        str,
        Field(
            description="The description of the data source",
            examples=["Subscription records exported from the pet care CRM"],
        ),
    ]
    namespace: Annotated[
        str,
        Field(
            description="The namespace of the data source", examples=["custom-objects"]
        ),
    ]


class PostDataSourceResponseData(KlaviyoModel):
    type: Annotated[Literal["data-source"], Field(title="DataSourceEnum")] = (
        "data-source"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the data source",
            examples=["01KH1D6P9Y8TJ7Q6MHXWZMPDN3"],
        ),
    ]
    attributes: Annotated[
        PostDataSourceResponseAttributes,
        Field(title="PostDataSourceResponseAttributes"),
    ]
    links: Links


class PostSchemaResponseAttributes(KlaviyoModel):
    title: Annotated[str, Field(description="The title for this object schema")]
    description: Annotated[
        str, Field(description="The description of this object schema")
    ]
    status: Annotated[
        SchemaResponseStatus,
        Field(
            description="The status of this object schema",
            title="PostSchemaResponseStatus",
        ),
    ]
    properties: Annotated[
        list[APISchemaProperty], Field(description="Properties of the object schema")
    ]
    required: Annotated[
        list[str],
        Field(description="Properties that are required on the object schema"),
    ]
    published_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this object schema was activated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    visibility: Annotated[
        SchemaResponseVisibility,
        Field(
            description="The visibility of this object schema",
            title="PostSchemaResponseVisibility",
        ),
    ]


class PostTypeResponseAttributes(KlaviyoModel):
    title: Annotated[
        str,
        Field(
            description="The title for this object type",
            examples=["Pet Care Subscription"],
        ),
    ]
    description: Annotated[
        str, Field(description="The description of this object type")
    ]
    status: Annotated[
        TypeResponseStatus,
        Field(
            description="The status of the schema associated with this object type",
            title="PostTypeResponseStatus",
        ),
    ]
    namespace: Annotated[
        str,
        Field(
            description="The namespace of this object type. Either `custom-objects` or `applications/<application_id>`, where `<application_id>` is the ULID of the OAuth application that owns the object type."
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time when this object type was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="The date and time when this object type was last updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]


class ProfileSchemaEnum(RootModel[Literal["profile-object-schema"]]):
    root: Annotated[Literal["profile-object-schema"], Field(title="ProfileSchemaEnum")]


class ProfileSchemaRelationshipCreateQueryItem(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-object-schema"], Field(title="ProfileSchemaEnum")
    ] = "profile-object-schema"
    id: Annotated[
        str,
        Field(
            description='The ID of the profile schema. The profile schema does not exist as a persisted resource, so this value is always "profile".',
            examples=["profile"],
        ),
    ]
    meta: SchemaRelationshipCreateMeta | None = None


class ProfileSchemaRelationshipCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[ProfileSchemaRelationshipCreateQueryItem]


class ProfileSchemaRelationshipDeleteQueryItem(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-object-schema"], Field(title="ProfileSchemaEnum")
    ] = "profile-object-schema"
    id: Annotated[
        str,
        Field(
            description='The ID of the profile schema. The profile schema does not exist as a persisted resource, so this value is always "profile".',
            examples=["profile"],
        ),
    ]
    meta: SchemaRelationshipDeleteMeta | None = None


class ProfileSchemaRelationshipDeleteQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[ProfileSchemaRelationshipDeleteQueryItem]


class ProfileSchemaRelationshipPartialUpdateQueryData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-object-schema"], Field(title="ProfileSchemaEnum")
    ] = "profile-object-schema"
    id: Annotated[
        str,
        Field(
            description='The ID of the profile schema. The profile schema does not exist as a persisted resource, so this value is always "profile".',
            examples=["profile"],
        ),
    ]
    meta: SchemaRelationshipUpdateMeta | None = None


class ProfileSchemaRelationshipPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        ProfileSchemaRelationshipPartialUpdateQueryData,
        Field(title="ProfileSchemaRelationshipPartialUpdateQueryData"),
    ]


class ProfileSchemaRelationshipResponseResource(KlaviyoModel):
    type: Annotated[Literal["profile-object-schema"], Field(title="ProfileSchemaEnum")]
    id: Annotated[str, Field(description="The ID of the related profile schema.")]
    links: Links
    meta: SchemaRelationshipMeta | None = None


class ProfileTypeEnum(RootModel[Literal["profile-object-type"]]):
    root: Annotated[Literal["profile-object-type"], Field(title="ProfileTypeEnum")]


class ProfileTypeRelationshipResponseResource(KlaviyoModel):
    type: Annotated[Literal["profile-object-type"], Field(title="ProfileTypeEnum")]
    id: Annotated[
        str,
        Field(
            description="A compound ID uniquely identifying this relationship, in the format 'profile:::{relationship_name}'.",
            examples=["profile:::booked_by"],
        ),
    ]
    links: Links
    meta: TypeRelationshipMeta | None = None


class PropertySource(KlaviyoModel):
    source_id: Annotated[
        str,
        Field(
            description="Data source ULID ID", examples=["01JXKX2HM7NV4QPTR5WE8BF6GY"]
        ),
    ]
    id_path: Annotated[
        str,
        Field(
            description="JSONPath ID selector",
            examples=["$['object_record']['subscription_id']"],
        ),
    ]
    data_path: Annotated[
        str,
        Field(
            description="JSONPath data selector",
            examples=["$['object_record']['service_plan']"],
        ),
    ]


class RelatedIdPathIdentifierType(OpenStrEnum):
    """
    Profile identifier type
    """

    anonymous = "anonymous"
    email = "email"
    external_id = "external-id"
    klaviyo_id = "klaviyo-id"
    phone = "phone"


class RelatedIdPath(KlaviyoModel):
    identifier_type: Annotated[
        RelatedIdPathIdentifierType,
        Field(
            description="Profile identifier type", title="RelatedIdPathIdentifierType"
        ),
    ]
    path: Annotated[
        str,
        Field(
            description="JSONPath data selector to related ID",
            examples=["$['relationships']['owners'][*]['email']"],
        ),
    ]


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class SimplePropertyMapping(KlaviyoModel):
    id: Annotated[int, Field(description="Property ID", examples=[1])]
    type: Annotated[
        Literal["simple"],
        Field(
            description="String literal for serialization",
            title="SimplePropertyMappingType",
        ),
    ] = "simple"
    source: Annotated[
        PropertySource,
        Field(
            description="Data source mapping",
            examples=[
                {
                    "source_id": "01JXKX2HM7NV4QPTR5WE8BF6GY",
                    "id_path": "$['object_record']['subscription_id']",
                    "data_path": "$['object_record']['service_plan']",
                }
            ],
        ),
    ]


class PropertyMappings(RootModel[ConstantPropertyMapping | SimplePropertyMapping]):
    root: Annotated[
        ConstantPropertyMapping | SimplePropertyMapping, Field(discriminator="type")
    ]


class SourceMappingEnum(RootModel[Literal["source-mapping"]]):
    root: Annotated[Literal["source-mapping"], Field(title="SourceMappingEnum")]


class DataSourceCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["data-source"], Field(title="DataSourceEnum")] = (
        "data-source"
    )
    attributes: Annotated[
        DataSourceCreateQueryAttributes, Field(title="DataSourceCreateQueryAttributes")
    ]


class DataSourceRecordBulkCreateJobCreateQueryDataSourceRecords(KlaviyoModel):
    """
    The records to ingest.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[DataSourceRecordResource]


class DataSourceRecordBulkCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data_source_records: Annotated[
        DataSourceRecordBulkCreateJobCreateQueryDataSourceRecords,
        Field(
            alias="data-source-records",
            description="The records to ingest.",
            examples=[
                {
                    "data": [
                        {
                            "type": "data-source-record",
                            "attributes": {
                                "record": {
                                    "object_record": {
                                        "subscription_id": "sub-001",
                                        "service_plan": "Monthly Grooming",
                                        "visits_per_month": 2,
                                        "monthly_rate": 79.99,
                                        "is_active": True,
                                        "next_appointment": "2026-08-15T10:00:00Z",
                                        "pet_id": "pet-001",
                                    },
                                    "relationships": {
                                        "owners": [
                                            {
                                                "id": "sub-001",
                                                "email": "alex@example.com",
                                                "phone": "+15550001000",
                                            },
                                            {
                                                "id": "sub-001",
                                                "email": "jordan@example.com",
                                                "phone": "+15550001001",
                                            },
                                        ]
                                    },
                                }
                            },
                        }
                    ]
                }
            ],
            title="DataSourceRecordBulkCreateJobCreateQueryDataSourceRecords",
        ),
    ]


class DataSourceRecordBulkCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["data-source-record-bulk-create-job"],
        Field(title="DataSourceRecordBulkCreateJobEnum"),
    ] = "data-source-record-bulk-create-job"
    attributes: Annotated[
        DataSourceRecordBulkCreateJobCreateQueryAttributes,
        Field(title="DataSourceRecordBulkCreateJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        DataSourceRecordBulkCreateJobCreateQueryRelationships,
        Field(title="DataSourceRecordBulkCreateJobCreateQueryRelationships"),
    ]


class DataSourceRecordCreateJobCreateQueryDataSourceRecord(KlaviyoModel):
    """
    The records to ingest.
    """

    model_config = ConfigDict(extra="forbid")
    data: DataSourceRecordResource


class DataSourceRecordCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data_source_record: Annotated[
        DataSourceRecordCreateJobCreateQueryDataSourceRecord,
        Field(
            alias="data-source-record",
            description="The records to ingest.",
            examples=[
                {
                    "data": {
                        "type": "data-source-record",
                        "attributes": {
                            "record": {
                                "object_record": {
                                    "subscription_id": "sub-001",
                                    "service_plan": "Monthly Grooming",
                                    "visits_per_month": 2,
                                    "monthly_rate": 79.99,
                                    "is_active": True,
                                    "next_appointment": "2026-08-15T10:00:00Z",
                                    "pet_id": "pet-001",
                                },
                                "relationships": {
                                    "owners": [
                                        {
                                            "id": "sub-001",
                                            "email": "alex@example.com",
                                            "phone": "+15550001000",
                                        },
                                        {
                                            "id": "sub-001",
                                            "email": "jordan@example.com",
                                            "phone": "+15550001001",
                                        },
                                    ]
                                },
                            }
                        },
                    }
                }
            ],
            title="DataSourceRecordCreateJobCreateQueryDataSourceRecord",
        ),
    ]


class DataSourceRecordCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["data-source-record-create-job"],
        Field(title="DataSourceRecordCreateJobEnum"),
    ] = "data-source-record-create-job"
    attributes: Annotated[
        DataSourceRecordCreateJobCreateQueryAttributes,
        Field(title="DataSourceRecordCreateJobCreateQueryAttributes"),
    ]
    relationships: Annotated[
        DataSourceRecordCreateJobCreateQueryRelationships,
        Field(title="DataSourceRecordCreateJobCreateQueryRelationships"),
    ]


class DataSourceResponseResource(KlaviyoModel):
    type: Annotated[Literal["data-source"], Field(title="DataSourceEnum")] = (
        "data-source"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the data source",
            examples=["01KH1D6P9Y8TJ7Q6MHXWZMPDN3"],
        ),
    ]
    attributes: Annotated[
        DataSourceResponseAttributes, Field(title="DataSourceResponseAttributes")
    ]
    links: Links


class GetDataSourceResponse(KlaviyoModel):
    data: DataSourceResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetDataSourceResponseCollection(KlaviyoModel):
    data: list[DataSourceResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetRecordResponse(KlaviyoModel):
    data: RecordResponseResource
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetRecordResponseCollection(KlaviyoModel):
    data: list[RecordResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class ProfileSchemaResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile-object-schema"], Field(title="ProfileSchemaEnum")]
    id: str


class GetSchemaProfileSchemasRelationshipsResponseCollection(KlaviyoModel):
    data: list[ProfileSchemaResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetSchemaSchemasRelationshipsResponseCollection(KlaviyoModel):
    data: list[SchemaResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class SourceMappingResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["source-mapping"], Field(title="SourceMappingEnum")]
    id: str


class GetSchemaSourceMappingRelationshipResponse(KlaviyoModel):
    data: Annotated[
        SourceMappingResourceIdentifier, Field(title="SourceMappingResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTypeCurrentSchemaRelationshipResponse(KlaviyoModel):
    data: Annotated[SchemaResourceIdentifier, Field(title="SchemaResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTypeDraftSchemaRelationshipResponse(GetTypeCurrentSchemaRelationshipResponse):
    pass


class IngestionLogResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-ingestion-log"], Field(title="IngestionLogEnum")]
    id: str


class GetTypeIngestionLogsRelationshipsResponseCollection(KlaviyoModel):
    data: list[IngestionLogResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class ProfileTypeResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile-object-type"], Field(title="ProfileTypeEnum")]
    id: str


class GetTypeProfileTypesRelationshipsResponseCollection(KlaviyoModel):
    data: list[ProfileTypeResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class RecordResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-record"], Field(title="RecordEnum")] = (
        "object-record"
    )
    id: str


class GetTypeRecordsRelationshipsResponseCollection(KlaviyoModel):
    data: list[RecordResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTypeSchemaVersionsRelationshipsResponseCollection(
    GetSchemaSchemasRelationshipsResponseCollection
):
    pass


class GetTypeTypesRelationshipsResponseCollection(KlaviyoModel):
    data: list[TypeResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class IngestionLogResponseRelationshipsType(KlaviyoModel):
    data: Annotated[
        TypeResponseResource | TypeResourceIdentifier | None,
        Field(title="TypeResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class IngestionLogResponseRelationshipsRecord(KlaviyoModel):
    data: Annotated[
        RecordResponseResource | RecordResourceIdentifier | None,
        Field(title="RecordResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class IngestionLogResponseRelationships(KlaviyoModel):
    object_type: Annotated[
        IngestionLogResponseRelationshipsType | None,
        Field(alias="object-type", title="IngestionLogResponseRelationshipsType"),
    ] = None
    object_record: Annotated[
        IngestionLogResponseRelationshipsRecord | None,
        Field(alias="object-record", title="IngestionLogResponseRelationshipsRecord"),
    ] = None


class IngestionLogResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["object-ingestion-log"], Field(title="IngestionLogEnum")
    ] = "object-ingestion-log"
    id: Annotated[
        str,
        Field(
            description="The unique ID of the ingestion log entry.",
            examples=["5f0e7b1a-4a4e-4d0a-b8a1-2f47f1e59c2d"],
        ),
    ]
    attributes: Annotated[
        IngestionLogResponseAttributes, Field(title="IngestionLogResponseAttributes")
    ]
    relationships: Annotated[
        IngestionLogResponseRelationships | None,
        Field(title="IngestionLogResponseRelationships"),
    ] = None
    links: Links


class RecordDeleteJobCreateQueryRelationshipsRecords(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[RecordResourceIdentifier]


class RecordDeleteJobCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_records: Annotated[
        RecordDeleteJobCreateQueryRelationshipsRecords,
        Field(
            alias="object-records",
            title="RecordDeleteJobCreateQueryRelationshipsRecords",
        ),
    ]


class RecordDeleteJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["object-record-bulk-delete-job"], Field(title="RecordBulkDeleteJobEnum")
    ]
    relationships: Annotated[
        RecordDeleteJobCreateQueryRelationships,
        Field(title="RecordDeleteJobCreateQueryRelationships"),
    ]


class SchemaCreateQueryRelationshipsType(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[TypeResourceIdentifier, Field(title="TypeResourceIdentifier")]


class SchemaCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        SchemaCreateQueryRelationshipsType | None,
        Field(alias="object-type", title="SchemaCreateQueryRelationshipsType"),
    ] = None


class SchemaPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SchemaPartialUpdateQueryResource


class SchemaRelationshipPartialUpdateQueryData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the related object schema.",
            examples=["01K5YKKQKM819VVGCPZZKGE6D4"],
        ),
    ]
    meta: SchemaRelationshipUpdateMeta | None = None


class SchemaRelationshipPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        SchemaRelationshipPartialUpdateQueryData,
        Field(title="SchemaRelationshipPartialUpdateQueryData"),
    ]


class SchemaResponseRelationshipsSourceMapping(KlaviyoModel):
    data: Annotated[
        SourceMappingResponseResource | SourceMappingResourceIdentifier | None,
        Field(title="SourceMappingResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class SchemaResponseRelationshipsSchemas(KlaviyoModel):
    data: list[SchemaResponseResource | SchemaResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SchemaResponseRelationshipsProfileSchemas(KlaviyoModel):
    data: (
        list[
            ProfileSchemaRelationshipResponseResource | ProfileSchemaResourceIdentifier
        ]
        | None
    ) = None
    links: RelationshipLinks | None = None


class SchemaResponseRelationships(KlaviyoModel):
    source_mapping: Annotated[
        SchemaResponseRelationshipsSourceMapping | None,
        Field(alias="source-mapping", title="SchemaResponseRelationshipsSourceMapping"),
    ] = None
    object_schemas: Annotated[
        SchemaResponseRelationshipsSchemas | None,
        Field(alias="object-schemas", title="SchemaResponseRelationshipsSchemas"),
    ] = None
    profile_object_schemas: Annotated[
        SchemaResponseRelationshipsProfileSchemas | None,
        Field(
            alias="profile-object-schemas",
            title="SchemaResponseRelationshipsProfileSchemas",
        ),
    ] = None


class SchemaResponseResource(KlaviyoModel):
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object schema",
            examples=["01K61DKJ7EKJ0ES9VE456XF5JG"],
        ),
    ]
    attributes: Annotated[
        SchemaResponseAttributes, Field(title="SchemaResponseAttributes")
    ]
    relationships: Annotated[
        SchemaResponseRelationships | None, Field(title="SchemaResponseRelationships")
    ] = None
    links: Links


class TypeResponseRelationshipsCurrentSchema(KlaviyoModel):
    data: Annotated[
        SchemaResponseResource | SchemaResourceIdentifier | None,
        Field(title="SchemaResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TypeResponseRelationshipsDraftSchema(TypeResponseRelationshipsCurrentSchema):
    pass


class TypeResponseRelationshipsSchemaVersions(SchemaResponseRelationshipsSchemas):
    pass


class TypeResponseRelationshipsTypes(KlaviyoModel):
    data: list[TypeResponseResource | TypeResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TypeResponseRelationshipsProfileTypes(KlaviyoModel):
    data: (
        list[ProfileTypeRelationshipResponseResource | ProfileTypeResourceIdentifier]
        | None
    ) = None
    links: RelationshipLinks | None = None


class TypeResponseRelationships(KlaviyoModel):
    current_schema: Annotated[
        TypeResponseRelationshipsCurrentSchema | None,
        Field(alias="current-schema", title="TypeResponseRelationshipsCurrentSchema"),
    ] = None
    draft_schema: Annotated[
        TypeResponseRelationshipsDraftSchema | None,
        Field(alias="draft-schema", title="TypeResponseRelationshipsDraftSchema"),
    ] = None
    schema_versions: Annotated[
        TypeResponseRelationshipsSchemaVersions | None,
        Field(alias="schema-versions", title="TypeResponseRelationshipsSchemaVersions"),
    ] = None
    object_types: Annotated[
        TypeResponseRelationshipsTypes | None,
        Field(alias="object-types", title="TypeResponseRelationshipsTypes"),
    ] = None
    profile_object_types: Annotated[
        TypeResponseRelationshipsProfileTypes | None,
        Field(
            alias="profile-object-types", title="TypeResponseRelationshipsProfileTypes"
        ),
    ] = None


class TypeResponseResource(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object type",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD"],
        ),
    ]
    attributes: Annotated[TypeResponseAttributes, Field(title="TypeResponseAttributes")]
    relationships: Annotated[
        TypeResponseRelationships | None, Field(title="TypeResponseRelationships")
    ] = None
    links: Links


class PatchSchemaResponseRelationshipsSourceMapping(
    SchemaResponseRelationshipsSourceMapping
):
    pass


class PatchSchemaResponseRelationshipsSchemas(SchemaResponseRelationshipsSchemas):
    pass


class PatchSchemaResponseRelationshipsProfileSchemas(
    SchemaResponseRelationshipsProfileSchemas
):
    pass


class PatchSchemaResponseRelationships(KlaviyoModel):
    source_mapping: Annotated[
        PatchSchemaResponseRelationshipsSourceMapping | None,
        Field(
            alias="source-mapping",
            title="PatchSchemaResponseRelationshipsSourceMapping",
        ),
    ] = None
    object_schemas: Annotated[
        PatchSchemaResponseRelationshipsSchemas | None,
        Field(alias="object-schemas", title="PatchSchemaResponseRelationshipsSchemas"),
    ] = None
    profile_object_schemas: Annotated[
        PatchSchemaResponseRelationshipsProfileSchemas | None,
        Field(
            alias="profile-object-schemas",
            title="PatchSchemaResponseRelationshipsProfileSchemas",
        ),
    ] = None


class PatchSchemaResponseData(KlaviyoModel):
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object schema",
            examples=["01K61DKJ7EKJ0ES9VE456XF5JG"],
        ),
    ]
    attributes: Annotated[
        PatchSchemaResponseAttributes, Field(title="PatchSchemaResponseAttributes")
    ]
    relationships: Annotated[
        PatchSchemaResponseRelationships | None,
        Field(title="PatchSchemaResponseRelationships"),
    ] = None
    links: Links


class PatchSchemaResponse(KlaviyoModel):
    data: Annotated[PatchSchemaResponseData, Field(title="PatchSchemaResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostDataSourceResponse(KlaviyoModel):
    data: Annotated[
        PostDataSourceResponseData, Field(title="PostDataSourceResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostSchemaResponseRelationshipsSourceMapping(
    SchemaResponseRelationshipsSourceMapping
):
    pass


class PostSchemaResponseRelationshipsSchemas(SchemaResponseRelationshipsSchemas):
    pass


class PostSchemaResponseRelationshipsProfileSchemas(
    SchemaResponseRelationshipsProfileSchemas
):
    pass


class PostSchemaResponseRelationships(KlaviyoModel):
    source_mapping: Annotated[
        PostSchemaResponseRelationshipsSourceMapping | None,
        Field(
            alias="source-mapping", title="PostSchemaResponseRelationshipsSourceMapping"
        ),
    ] = None
    object_schemas: Annotated[
        PostSchemaResponseRelationshipsSchemas | None,
        Field(alias="object-schemas", title="PostSchemaResponseRelationshipsSchemas"),
    ] = None
    profile_object_schemas: Annotated[
        PostSchemaResponseRelationshipsProfileSchemas | None,
        Field(
            alias="profile-object-schemas",
            title="PostSchemaResponseRelationshipsProfileSchemas",
        ),
    ] = None


class PostSchemaResponseData(KlaviyoModel):
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object schema",
            examples=["01K61DKJ7EKJ0ES9VE456XF5JG"],
        ),
    ]
    attributes: Annotated[
        PostSchemaResponseAttributes, Field(title="PostSchemaResponseAttributes")
    ]
    relationships: Annotated[
        PostSchemaResponseRelationships | None,
        Field(title="PostSchemaResponseRelationships"),
    ] = None
    links: Links


class PostSchemaResponse(KlaviyoModel):
    data: Annotated[PostSchemaResponseData, Field(title="PostSchemaResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTypeResponseRelationshipsCurrentSchema(
    TypeResponseRelationshipsCurrentSchema
):
    pass


class PostTypeResponseRelationshipsDraftSchema(TypeResponseRelationshipsCurrentSchema):
    pass


class PostTypeResponseRelationshipsSchemaVersions(SchemaResponseRelationshipsSchemas):
    pass


class PostTypeResponseRelationshipsTypes(TypeResponseRelationshipsTypes):
    pass


class PostTypeResponseRelationshipsProfileTypes(TypeResponseRelationshipsProfileTypes):
    pass


class PostTypeResponseRelationships(KlaviyoModel):
    current_schema: Annotated[
        PostTypeResponseRelationshipsCurrentSchema | None,
        Field(
            alias="current-schema", title="PostTypeResponseRelationshipsCurrentSchema"
        ),
    ] = None
    draft_schema: Annotated[
        PostTypeResponseRelationshipsDraftSchema | None,
        Field(alias="draft-schema", title="PostTypeResponseRelationshipsDraftSchema"),
    ] = None
    schema_versions: Annotated[
        PostTypeResponseRelationshipsSchemaVersions | None,
        Field(
            alias="schema-versions", title="PostTypeResponseRelationshipsSchemaVersions"
        ),
    ] = None
    object_types: Annotated[
        PostTypeResponseRelationshipsTypes | None,
        Field(alias="object-types", title="PostTypeResponseRelationshipsTypes"),
    ] = None
    profile_object_types: Annotated[
        PostTypeResponseRelationshipsProfileTypes | None,
        Field(
            alias="profile-object-types",
            title="PostTypeResponseRelationshipsProfileTypes",
        ),
    ] = None


class PostTypeResponseData(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object type",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD"],
        ),
    ]
    attributes: Annotated[
        PostTypeResponseAttributes, Field(title="PostTypeResponseAttributes")
    ]
    relationships: Annotated[
        PostTypeResponseRelationships | None,
        Field(title="PostTypeResponseRelationships"),
    ] = None
    links: Links


class PostTypeResponse(KlaviyoModel):
    data: Annotated[PostTypeResponseData, Field(title="PostTypeResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class ProfileRelationshipSource(KlaviyoModel):
    source_id: Annotated[
        str,
        Field(
            description="Data source ULID ID", examples=["01JXKX2HM7NV4QPTR5WE8BF6GY"]
        ),
    ]
    type: Annotated[
        Literal["profile"],
        Field(
            description="String literal for serialization",
            title="ProfileRelationshipSourceType",
        ),
    ]
    id_path: Annotated[
        str,
        Field(
            description="JSONPath data selector to owning ID",
            examples=["$['relationships']['owners'][*]['id']"],
        ),
    ]
    related_id_paths: Annotated[
        list[RelatedIdPath],
        Field(
            description="List of profile identifier mappings to JSONPath data selectors",
            examples=[
                [
                    {
                        "identifier_type": "email",
                        "path": "$['relationships']['owners'][*]['email']",
                    },
                    {
                        "identifier_type": "phone",
                        "path": "$['relationships']['owners'][*]['phone']",
                    },
                ]
            ],
        ),
    ]
    update_strategy: Annotated[
        CustomRelationshipSourceUpdateStrategy | None,
        Field(
            description="Strategy for updating relationships with each new RawDataRecord ingestion",
            examples=["replace_from_origin"],
            title="ProfileRelationshipSourceUpdateStrategy",
        ),
    ] = "replace_from_origin"


class SimpleRelationshipMapping(KlaviyoModel):
    relationship_id: Annotated[
        str,
        Field(
            description="Object schema relationship ULID ID",
            examples=["01K97SE7GH4TE57FVNQY310QAK"],
        ),
    ]
    type: Annotated[
        Literal["simple"],
        Field(
            description="String literal for serialization",
            examples=["simple"],
            title="SimpleRelationshipMappingType",
        ),
    ]
    source: Annotated[
        Annotated[
            CustomRelationshipSource | ProfileRelationshipSource,
            Field(discriminator="type"),
        ]
        | Annotated[UnknownVariant, KnownKinds("type", "custom-object", "profile")],
        Field(description="Data source mapping"),
    ]


class SourceMappingCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    property_mappings: Annotated[
        list[
            Annotated[
                ConstantPropertyMapping | SimplePropertyMapping,
                Field(discriminator="type"),
            ]
        ]
        | None,
        Field(description="A mapping of source property IDs to source mappings"),
    ] = None
    relationship_mappings: Annotated[
        list[SimpleRelationshipMapping] | None,
        Field(description="A mapping of source relationship IDs to source mappings"),
    ] = None


class SourceMappingCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["source-mapping"], Field(title="SourceMappingEnum")] = (
        "source-mapping"
    )
    attributes: Annotated[
        SourceMappingCreateQueryAttributes,
        Field(title="SourceMappingCreateQueryAttributes"),
    ]


class SourceMappingPartialUpdateQueryAttributes(SourceMappingCreateQueryAttributes):
    pass


class SourceMappingPartialUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["source-mapping"], Field(title="SourceMappingEnum")] = (
        "source-mapping"
    )
    id: Annotated[
        str | None,
        Field(
            description="The ULID ID of the source mapping",
            examples=["01K5HQC66PGHV35SYJC5ZV3DZA"],
        ),
    ] = None
    attributes: Annotated[
        SourceMappingPartialUpdateQueryAttributes,
        Field(title="SourceMappingPartialUpdateQueryAttributes"),
    ]


class SourceMappingResponseAttributes(KlaviyoModel):
    property_mappings: Annotated[
        list[
            Annotated[
                ConstantPropertyMapping | SimplePropertyMapping,
                Field(discriminator="type"),
            ]
            | Annotated[UnknownVariant, KnownKinds("type", "constant", "simple")]
        ],
        Field(description="A mapping of source property IDs to source mappings"),
    ]
    relationship_mappings: Annotated[
        list[SimpleRelationshipMapping],
        Field(description="A mapping of source relationship IDs to source mappings"),
    ]


class SourceMappingResponseResource(KlaviyoModel):
    type: Annotated[Literal["source-mapping"], Field(title="SourceMappingEnum")] = (
        "source-mapping"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the source mapping",
            examples=["01K5HQC66PGHV35SYJC5ZV3DZA"],
        ),
    ]
    attributes: Annotated[
        SourceMappingResponseAttributes, Field(title="SourceMappingResponseAttributes")
    ]
    links: Links


class DataSourceCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: DataSourceCreateQueryResource


class DataSourceRecordBulkCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: DataSourceRecordBulkCreateJobCreateQueryResource


class DataSourceRecordCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: DataSourceRecordCreateJobCreateQueryResource


class EmbeddedSchemaSourceMapping(KlaviyoModel):
    """
    The source mapping to create with this object schema
    """

    model_config = ConfigDict(extra="forbid")
    data: SourceMappingCreateQueryResource


class EmbeddedSchemaAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    properties: Annotated[
        list[APISchemaProperty] | None,
        Field(description="Properties of the object schema"),
    ] = None
    status: Annotated[
        EmbeddedSchemaStatus | None,
        Field(
            description="The status of this object schema",
            examples=["draft"],
            title="EmbeddedSchemaStatus",
        ),
    ] = "draft"
    required: Annotated[
        list[str] | None,
        Field(description="Properties that are required on the object schema"),
    ] = None
    source_mapping: Annotated[
        EmbeddedSchemaSourceMapping | None,
        Field(
            alias="source-mapping",
            description="The source mapping to create with this object schema",
            title="EmbeddedSchemaSourceMapping",
        ),
    ] = None


class EmbeddedSchemaResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    attributes: Annotated[
        EmbeddedSchemaAttributes, Field(title="EmbeddedSchemaAttributes")
    ]


class GetIngestionLogResponseCollection(KlaviyoModel):
    data: list[IngestionLogResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: (
        list[
            Annotated[
                TypeResponseResource | RecordResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant, KnownKinds("type", "object-record", "object-type")
            ]
        ]
        | None
    ) = None


class GetSchemaResponseCollection(KlaviyoModel):
    data: list[SchemaResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetSchemaResponse(KlaviyoModel):
    data: SchemaResponseResource
    included: (
        list[
            Annotated[
                SchemaRelationshipResponseResource
                | SourceMappingResponseResource
                | ProfileSchemaRelationshipResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type", "object-schema", "profile-object-schema", "source-mapping"
                ),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTypeResponseCollection(KlaviyoModel):
    data: list[TypeResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[SchemaResponseResource] | None = None


class GetTypeResponse(KlaviyoModel):
    data: TypeResponseResource
    included: (
        list[
            Annotated[
                TypeRelationshipResponseResource
                | SchemaResponseResource
                | ProfileTypeRelationshipResponseResource,
                Field(discriminator="type"),
            ]
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type", "object-schema", "object-type", "profile-object-type"
                ),
            ]
        ]
        | None
    ) = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetSourceMappingResponse(KlaviyoModel):
    data: Annotated[
        SourceMappingResponseResource, Field(title="GetSourceMappingResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class RecordDeleteJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: RecordDeleteJobCreateQueryResource


class SchemaCreateQuerySourceMapping(EmbeddedSchemaSourceMapping):
    """
    The source mapping to create with this object schema
    """


class SchemaCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: Annotated[
        str,
        Field(
            description="The title for this object schema",
            examples=["Pet Care Subscription"],
        ),
    ]
    properties: Annotated[
        list[APISchemaProperty], Field(description="Properties of the object schema")
    ]
    description: Annotated[
        str | None, Field(description="The description of this object schema")
    ] = None
    status: Annotated[
        SchemaCreateQueryStatus | None,
        Field(
            description="The status to create this object schema in. Defaults to `draft`. Setting `active` activates the schema immediately; while activation is in progress, reads may report a `publishing` status.",
            examples=["draft"],
            title="SchemaCreateQueryStatus",
        ),
    ] = "draft"
    required: Annotated[
        list[str] | None,
        Field(description="Properties that are required on the object schema"),
    ] = None
    source_mapping: Annotated[
        SchemaCreateQuerySourceMapping | None,
        Field(
            alias="source-mapping",
            description="The source mapping to create with this object schema",
            title="SchemaCreateQuerySourceMapping",
        ),
    ] = None


class SchemaCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-schema"], Field(title="SchemaEnum")] = (
        "object-schema"
    )
    attributes: Annotated[
        SchemaCreateQueryAttributes, Field(title="SchemaCreateQueryAttributes")
    ]
    relationships: Annotated[
        SchemaCreateQueryRelationships | None,
        Field(title="SchemaCreateQueryRelationships"),
    ] = None


class TypeCreateQuerySchema(KlaviyoModel):
    """
    The object schema to create with this object type
    """

    model_config = ConfigDict(extra="forbid")
    data: EmbeddedSchemaResource


class TypeCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: Annotated[
        str,
        Field(
            description="The title for this object type. Note that this title moves in lockstep with the associated object-schema title.",
            examples=["Pet Care Subscription"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="The description of this object type. Note that this description moves in lockstep with the associated object-schema description."
        ),
    ] = ""
    visibility: Annotated[
        TypeCreateQueryVisibility | None,
        Field(
            description="The visibility of this object type",
            examples=["private"],
            title="TypeCreateQueryVisibility",
        ),
    ] = "private"
    namespace: Annotated[
        str | None,
        Field(
            description="The namespace of this object type. Either `custom-objects` or `applications/<application_id>`, where `<application_id>` is the ULID of the OAuth application that owns the object type. Defaults to `custom-objects`.",
            examples=["custom-objects"],
        ),
    ] = "custom-objects"
    object_schema: Annotated[
        TypeCreateQuerySchema | None,
        Field(
            alias="object-schema",
            description="The object schema to create with this object type",
            title="TypeCreateQuerySchema",
        ),
    ] = None


class TypeCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    attributes: Annotated[
        TypeCreateQueryAttributes, Field(title="TypeCreateQueryAttributes")
    ]


class PatchSourceMappingResponseAttributes(SourceMappingResponseAttributes):
    pass


class PatchSourceMappingResponseData(KlaviyoModel):
    type: Annotated[Literal["source-mapping"], Field(title="SourceMappingEnum")] = (
        "source-mapping"
    )
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the source mapping",
            examples=["01K5HQC66PGHV35SYJC5ZV3DZA"],
        ),
    ]
    attributes: Annotated[
        PatchSourceMappingResponseAttributes,
        Field(title="PatchSourceMappingResponseAttributes"),
    ]
    links: Links


class PatchSourceMappingResponse(KlaviyoModel):
    data: Annotated[
        PatchSourceMappingResponseData, Field(title="PatchSourceMappingResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class SourceMappingPartialUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SourceMappingPartialUpdateQueryResource


class SchemaCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SchemaCreateQueryResource


class TypeCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TypeCreateQueryResource
