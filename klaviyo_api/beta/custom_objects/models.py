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


class AlgorithmRankingSortOrder(OpenStrEnum):
    """
    Direction to sort the algorithm score.
    """

    ascending = "ascending"
    descending = "descending"


class AlgorithmRanking(KlaviyoModel):
    type: Annotated[
        Literal["algorithm"],
        Field(
            description="The kind of ranking stage. `algorithm` ranks by a scoring algorithm's score.",
            examples=["algorithm"],
            title="AlgorithmRankingType",
        ),
    ]
    algorithm_id: Annotated[
        str,
        Field(
            description="ID of the object-scoring-algorithm to rank by. Also surfaced in the object-scoring-algorithms relationship.",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    sort_order: Annotated[
        AlgorithmRankingSortOrder,
        Field(
            description="Direction to sort the algorithm score.",
            examples=["descending"],
            title="AlgorithmRankingSortOrder",
        ),
    ]


class AlgorithmRankingRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["algorithm"],
        Field(
            description="The kind of ranking stage. `algorithm` ranks by a scoring algorithm's score.",
            examples=["algorithm"],
            title="AlgorithmRankingRequestType",
        ),
    ]
    algorithm_id: Annotated[
        str,
        Field(
            description="ID of the object-scoring-algorithm to rank by. Also surfaced in the object-scoring-algorithms relationship.",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    sort_order: Annotated[
        AlgorithmRankingSortOrder,
        Field(
            description="Direction to sort the algorithm score.",
            examples=["descending"],
            title="AlgorithmRankingRequestSortOrder",
        ),
    ]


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


class CreatedAtRanking(KlaviyoModel):
    type: Annotated[
        Literal["created_at"],
        Field(
            description="The kind of ranking stage. `created_at` ranks by when a record was created.",
            examples=["created_at"],
            title="CreatedAtRankingType",
        ),
    ]


class CreatedAtRankingRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["created_at"],
        Field(
            description="The kind of ranking stage. `created_at` ranks by when a record was created.",
            examples=["created_at"],
            title="CreatedAtRankingRequestType",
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


class EventAggregateSourceOperator(OpenStrEnum):
    """
    How the result is compared with the threshold.
    """

    eq = "eq"
    gt = "gt"
    lt = "lt"
    gte = "gte"
    lte = "lte"
    ne = "ne"


class EventAggregateSourceAggregateFunction(OpenStrEnum):
    """
    How a profile's events for each record are combined into one number, which is then compared with the threshold. `count` is the number of events. `sum` is the total and `max` is the largest value of `aggregate_event_property`. `days_since_last` is the number of days since the most recent event.
    """

    count = "count"
    sum = "sum"
    max = "max"
    days_since_last = "days_since_last"


class EventAggregateSource(KlaviyoModel):
    type: Annotated[
        Literal["event_aggregate"],
        Field(
            description="The kind of source. `event_aggregate` builds the set from events.",
            examples=["event_aggregate"],
            title="EventAggregateSourceType",
        ),
    ]
    metric: Annotated[
        str, Field(description="The metric to aggregate.", examples=["WdViEw"])
    ]
    event_property_path: Annotated[
        str,
        Field(
            description="Path to the property in the event that holds the ID of the object record, such as `$extra.ProductID`.",
            examples=["$extra.ProductID"],
        ),
    ]
    operator: Annotated[
        EventAggregateSourceOperator | None,
        Field(
            description="How the result is compared with the threshold.",
            examples=["gte"],
            title="EventAggregateSourceOperator",
        ),
    ] = "gte"
    aggregate_function: Annotated[
        EventAggregateSourceAggregateFunction | None,
        Field(
            description="How a profile's events for each record are combined into one number, which is then compared with the threshold. `count` is the number of events. `sum` is the total and `max` is the largest value of `aggregate_event_property`. `days_since_last` is the number of days since the most recent event.",
            examples=["count"],
            title="EventAggregateSourceAggregateFunction",
        ),
    ] = "count"
    aggregate_event_property: Annotated[
        str | None,
        Field(
            description="The event property to total or take the largest value of. Required for `sum` and `max`."
        ),
    ] = None
    window_days: Annotated[
        int,
        Field(
            description="Lookback window in days, from 1 to 90. Required.",
            examples=[30],
        ),
    ]
    threshold_value: Annotated[
        float | None,
        Field(
            description="Constant comparison threshold. Mutually exclusive with threshold_property_id.",
            examples=[1],
        ),
    ] = None
    threshold_property_id: Annotated[
        int | None,
        Field(
            description="Object property as the threshold. Mutually exclusive with threshold_value."
        ),
    ] = None


class EventAggregateSourceRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["event_aggregate"],
        Field(
            description="The kind of source. `event_aggregate` builds the set from events.",
            examples=["event_aggregate"],
            title="EventAggregateSourceRequestType",
        ),
    ]
    metric: Annotated[
        str, Field(description="The metric to aggregate.", examples=["WdViEw"])
    ]
    event_property_path: Annotated[
        str,
        Field(
            description="Path to the property in the event that holds the ID of the object record, such as `$extra.ProductID`.",
            examples=["$extra.ProductID"],
        ),
    ]
    operator: Annotated[
        EventAggregateSourceOperator,
        Field(
            description="How the result is compared with the threshold.",
            examples=["gte"],
            title="EventAggregateSourceRequestOperator",
        ),
    ] = "gte"
    aggregate_function: Annotated[
        EventAggregateSourceAggregateFunction,
        Field(
            description="How a profile's events for each record are combined into one number, which is then compared with the threshold. `count` is the number of events. `sum` is the total and `max` is the largest value of `aggregate_event_property`. `days_since_last` is the number of days since the most recent event.",
            examples=["count"],
            title="EventAggregateSourceRequestAggregateFunction",
        ),
    ] = "count"
    aggregate_event_property: Annotated[
        str | None,
        Field(
            description="The event property to total or take the largest value of. Required for `sum` and `max`."
        ),
    ] = None
    window_days: Annotated[
        int,
        Field(
            description="Lookback window in days, from 1 to 90. Required.",
            examples=[30],
        ),
    ]
    threshold_value: Annotated[
        float | None,
        Field(
            description="Constant comparison threshold. Mutually exclusive with threshold_property_id.",
            examples=[1],
        ),
    ] = None
    threshold_property_id: Annotated[
        int | None,
        Field(
            description="Object property as the threshold. Mutually exclusive with threshold_value."
        ),
    ] = None


class FeedProfileRecordSetMode(OpenStrEnum):
    """
    Whether matching records are included or excluded from the feed.
    """

    include = "include"
    exclude = "exclude"


class FeedProfileRecordSet(KlaviyoModel):
    profile_record_set: Annotated[
        str,
        Field(
            description="The profile-record-set to attach.",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    mode: Annotated[
        FeedProfileRecordSetMode,
        Field(
            description="Whether matching records are included or excluded from the feed.",
            examples=["include"],
            title="FeedProfileRecordSetMode",
        ),
    ]


class FeedProfileRecordSetRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    profile_record_set: Annotated[
        str,
        Field(
            description="The profile-record-set to attach.",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    mode: Annotated[
        FeedProfileRecordSetMode,
        Field(
            description="Whether matching records are included or excluded from the feed.",
            examples=["include"],
            title="FeedProfileRecordSetRequestMode",
        ),
    ]


class FilterConditionGroupOperator(OpenStrEnum):
    """
    How conditions in this group combine.
    """

    and_ = "AND"
    or_ = "OR"


class InlineFilterRequestConditionGroupsOperator(OpenStrEnum):
    """
    How condition groups combine.
    """

    and_ = "AND"
    or_ = "OR"


class InlineScoringAlgorithmRequestAggregation(OpenStrEnum):
    """
    How events are turned into a score for each record. `count` adds 1 for each matching event. `sum` adds the `value` of each matching event.
    """

    count = "count"
    sum = "sum"


class MetricSource(KlaviyoModel):
    metric: Annotated[
        str, Field(description="The metric to aggregate.", examples=["WdViEw"])
    ]
    event_property_path: Annotated[
        str,
        Field(
            description="Path to the property in the event that holds the ID of the object record, such as `$extra.ProductID`.",
            examples=["$extra.ProductID"],
        ),
    ]


class MetricSourceRequest(MetricSource):
    pass


class FeedResponse(KlaviyoModel):
    name: Annotated[
        str,
        Field(
            description="Human-readable feed name.",
            examples=["Recently Viewed Skincare"],
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the feed was created.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="When the feed was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="Feed description.",
            examples=["Products this profile viewed recently"],
        ),
    ] = ""
    profile_record_sets: Annotated[
        list[FeedProfileRecordSet] | None,
        Field(
            description="Profile-record-sets attached to this feed, each with an include/exclude mode."
        ),
    ] = None


class FeedUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None,
        Field(description="New feed name.", examples=["Recently Viewed Skincare"]),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="New feed description.",
            examples=["Products this profile viewed recently"],
        ),
    ] = None
    profile_record_sets: Annotated[
        list[FeedProfileRecordSetRequest] | None,
        Field(
            description="Replaces the attached profile record sets. Each has a `mode` that includes or excludes the records it matches."
        ),
    ] = None


class FilterResourceName(RootModel[Literal["object-filter"]]):
    root: Annotated[Literal["object-filter"], Field(title="FilterResourceName")]


class Links(KlaviyoModel):
    self: str


class RecordResponse(KlaviyoModel):
    properties: Annotated[
        dict[str, Any],
        Field(
            description="The record's custom-object property values.",
            examples=[{"name": "Hydrating Serum", "price": 22}],
            title="RecordResponseProperties",
        ),
    ]
    created_at: Annotated[
        AwareDatetime | None,
        Field(
            description="When the record was created.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    updated_at: Annotated[
        AwareDatetime | None,
        Field(
            description="When the record was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class RecordResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["object-record"], Field(title="RecordResourceName")]
    id: Annotated[
        str,
        Field(
            description="Object record identifier.",
            examples=["01HZRECORD0000000000000001"],
        ),
    ]
    links: Links


class RecordResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[RecordResponseIdOnlyData]
    links: CollectionLinks | None = None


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


class SchemaConfigurationSub(KlaviyoModel):
    searchable_property_ids: Annotated[
        list[int],
        Field(
            description="Property IDs whose values are indexed for full-text search."
        ),
    ]
    primary_image_url_property_id: Annotated[
        int | None,
        Field(
            description="Property ID whose value is the primary image URL for a record."
        ),
    ] = None
    thumbnail_image_url_property_id: Annotated[
        int | None,
        Field(
            description="Property ID whose value is the thumbnail image URL for a record."
        ),
    ] = None
    record_explorer_display_property_ids: Annotated[
        list[int],
        Field(
            description="Ordered list of property IDs to display in the record explorer."
        ),
    ]
    title_property_id: Annotated[
        int, Field(description="The property ID to use as the Object Record title.")
    ]


class SchemaCreateQueryStatus(StrEnum):
    """
    The status to create this object schema in. Defaults to `draft`. Setting `active` activates the schema immediately; while activation is in progress, reads may report a `publishing` status.
    """

    active = "active"
    draft = "draft"


class SchemaEnum(RootModel[Literal["object-schema"]]):
    root: Annotated[Literal["object-schema"], Field(title="SchemaEnum")]


class SchemaPartialUpdateQueryV2ResourceStatus(StrEnum):
    """
    The status to move this object schema to. Only `active` and `draft` may be written; setting `active` activates the schema. While activation is in progress, reads may report a `publishing` status.
    """

    active = "active"
    draft = "draft"


class SchemaPartialUpdateQueryV2ResourceAttributes(KlaviyoModel):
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
        SchemaPartialUpdateQueryV2ResourceStatus | None,
        Field(
            description="The status to move this object schema to. Only `active` and `draft` may be written; setting `active` activates the schema. While activation is in progress, reads may report a `publishing` status.",
            title="SchemaPartialUpdateQueryV2ResourceStatus",
        ),
    ] = None
    required: Annotated[
        list[str] | None,
        Field(description="Properties that are required on the object schema"),
    ] = None
    configuration: Annotated[
        SchemaConfigurationSub | None,
        Field(
            description="Display and search configuration. Full-replace: all fields must be provided."
        ),
    ] = None


class SchemaPartialUpdateQueryV2Resource(KlaviyoModel):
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
        SchemaPartialUpdateQueryV2ResourceAttributes,
        Field(title="SchemaPartialUpdateQueryV2ResourceAttributes"),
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


class SchemaResponseV2ObjectAttributes(KlaviyoModel):
    title: Annotated[str, Field(description="The title for this object schema")]
    description: Annotated[
        str, Field(description="The description of this object schema")
    ]
    status: Annotated[
        SchemaResponseStatus,
        Field(
            description="The status of this object schema",
            title="SchemaResponseV2ObjectStatus",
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
            title="SchemaResponseV2ObjectVisibility",
        ),
    ]
    configuration: Annotated[
        SchemaConfigurationSub,
        Field(description="Display and search configuration for this object schema."),
    ]


class SortResourceName(RootModel[Literal["object-sort"]]):
    root: Annotated[Literal["object-sort"], Field(title="SortResourceName")]


class ScoringAlgorithmResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["object-scoring-algorithm"], Field(title="ScoringAlgorithmResourceName")
    ]
    id: str


class Source(KlaviyoModel):
    type: Annotated[
        Literal["object"],
        Field(
            description="The kind of source. `object` builds the set from a list property on an object that has a relationship to profiles.",
            examples=["object"],
            title="SourceType",
        ),
    ]
    object_type_relationship_id: Annotated[
        str,
        Field(
            description="Relationship to walk from the owning object type.",
            examples=["01HY42R3K8VN5M0PQ2T7XW9B1C"],
        ),
    ]
    list_property_id: Annotated[
        int, Field(description="Schema property id holding the list.", examples=[42])
    ]


class SourceRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["object"],
        Field(
            description="The kind of source. `object` builds the set from a list property on an object that has a relationship to profiles.",
            examples=["object"],
            title="SourceRequestType",
        ),
    ]
    object_type_relationship_id: Annotated[
        str,
        Field(
            description="Relationship to walk from the owning object type.",
            examples=["01HY42R3K8VN5M0PQ2T7XW9B1C"],
        ),
    ]
    list_property_id: Annotated[
        int, Field(description="Schema property id holding the list.", examples=[42])
    ]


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


class TypeResourceName(RootModel[Literal["object-type"]]):
    root: Annotated[Literal["object-type"], Field(title="TypeResourceName")]


class TypeResponseV2ObjectStatus(OpenStrEnum):
    """
    The status of the schema associated with this object type
    """

    active = "active"
    draft = "draft"
    publishing = "publishing"
    undefined = "undefined"


class TypeResponseV2ObjectAttributes(KlaviyoModel):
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
        TypeResponseV2ObjectStatus,
        Field(
            description="The status of the schema associated with this object type",
            title="TypeResponseV2ObjectStatus",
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
    search_indexed_property_ids: Annotated[
        list[int], Field(description="Property IDs currently indexed for search.")
    ]
    search_indexing_property_ids: Annotated[
        list[int],
        Field(description="Property IDs with a search index backfill in progress."),
    ]


class TypeResourceIdentifier11(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    id: str


class PatchSchemaResponseV2DataAttributes(KlaviyoModel):
    title: Annotated[str, Field(description="The title for this object schema")]
    description: Annotated[
        str, Field(description="The description of this object schema")
    ]
    status: Annotated[
        SchemaResponseStatus,
        Field(
            description="The status of this object schema",
            title="PatchSchemaResponseV2DataStatus",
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
            title="PatchSchemaResponseV2DataVisibility",
        ),
    ]
    configuration: Annotated[
        SchemaConfigurationSub,
        Field(description="Display and search configuration for this object schema."),
    ]


class PostSchemaResponseV2DataAttributes(KlaviyoModel):
    title: Annotated[str, Field(description="The title for this object schema")]
    description: Annotated[
        str, Field(description="The description of this object schema")
    ]
    status: Annotated[
        SchemaResponseStatus,
        Field(
            description="The status of this object schema",
            title="PostSchemaResponseV2DataStatus",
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
            title="PostSchemaResponseV2DataVisibility",
        ),
    ]
    configuration: Annotated[
        SchemaConfigurationSub,
        Field(description="Display and search configuration for this object schema."),
    ]


class PostTypeResponseV2DataAttributes(KlaviyoModel):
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
        TypeResponseV2ObjectStatus,
        Field(
            description="The status of the schema associated with this object type",
            title="PostTypeResponseV2DataStatus",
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
    search_indexed_property_ids: Annotated[
        list[int], Field(description="Property IDs currently indexed for search.")
    ]
    search_indexing_property_ids: Annotated[
        list[int],
        Field(description="Property IDs with a search index backfill in progress."),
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


class ProfileRecordSetCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    source: Annotated[
        EventAggregateSourceRequest | SourceRequest,
        Field(description="How matching records are determined."),
    ]
    name: Annotated[
        str, Field(description="Record set name.", examples=["Purchased recently"])
    ]
    description: Annotated[str, Field(description="Optional description.")] = ""


class TypeResourceIdentifier13(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeResourceName")] = (
        "object-type"
    )
    id: str


class ProfileRecordSetCreateRequestRequestRelationshipsType(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[TypeResourceIdentifier13, Field(title="TypeResourceIdentifier")]


class ProfileRecordSetCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        ProfileRecordSetCreateRequestRequestRelationshipsType,
        Field(
            alias="object-type",
            title="ProfileRecordSetCreateRequestRequestRelationshipsType",
        ),
    ]


class ProfileRecordSetResponse(KlaviyoModel):
    name: Annotated[
        str, Field(description="Record set name.", examples=["Purchased recently"])
    ]
    source: Annotated[
        EventAggregateSource
        | Source
        | Annotated[UnknownVariant, KnownKinds("type", "event_aggregate", "object")],
        Field(description="How matching records are determined."),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the record set was created.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="When the record set was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="Record set description.",
            examples=["Profiles who purchased this product recently"],
        ),
    ] = ""


class ProfileRecordSetUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str | None, Field(description="New record set name.")] = None
    description: Annotated[str | None, Field(description="New description.")] = None
    source: Annotated[
        EventAggregateSourceRequest | SourceRequest | None,
        Field(description="Full replacement for how matching records are determined."),
    ] = None


class ProfileRecordSetUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-record-set"], Field(title="ProfileRecordSetResourceName")
    ] = "profile-record-set"
    id: str | None = None
    attributes: ProfileRecordSetUpdateRequestRequest


class ProfileRecordSetUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileRecordSetUpdateRequestRequestData


class ProfileResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileResourceName")]
    id: str
    links: Links


class ProfileResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[ProfileResponseIdOnlyData]
    links: CollectionLinks | None = None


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


class PropertyFilter(KlaviyoModel):
    property: str
    value: str


class PropertyFilterCondition(KlaviyoModel):
    type: Annotated[
        Literal["property"],
        Field(
            description="The kind of condition. `property` filters on object property values.",
            examples=["property"],
            title="PropertyFilterConditionType",
        ),
    ]
    property_filters: Annotated[
        list[PropertyFilter],
        Field(
            description="Property predicates, AND-ed.",
            examples=[
                [
                    {
                        "property_type": "numeric",
                        "property_id": 7,
                        "operator": "lte",
                        "value": 20,
                    }
                ]
            ],
        ),
    ]
    object_type_relationship_ids: Annotated[
        list[str] | None,
        Field(
            description="Ordered relationship ids to traverse before applying the filters."
        ),
    ] = None


class PropertyFilterRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    property_type: Annotated[
        str,
        Field(
            description="Property value type. One of `numeric`, `string`, `boolean` or `existence`.",
            examples=["numeric"],
        ),
    ]
    property_id: Annotated[int, Field(description="Schema property id.", examples=[42])]
    operator: Annotated[
        str,
        Field(
            description="Comparison operator. The allowed values depend on `property_type`. `numeric`: `eq`, `gt`, `lt`, `gte`, `lte`, `ne`. `string`: `eq`, `gt`, `lt`, `gte`, `lte`, `ne`, `in`, `not_in`, `contains`, `does_not_contain`, `match`, `does_not_match`. `boolean`: `eq`, `ne`. `existence`: `exists`, `does_not_exist`.",
            examples=["lte"],
        ),
    ]
    value: Annotated[
        str | int | float | bool | None,
        Field(
            description='Comparison value. For `in` and `not_in`, a JSON array of strings written as a string, such as `"[\\"shoes\\", \\"hats\\"]"`. Not used for `existence` filters.'
        ),
    ] = None


class PropertyRankingSortOrder(OpenStrEnum):
    """
    Direction to sort the property value.
    """

    ascending = "ascending"
    descending = "descending"


class PropertyRanking(KlaviyoModel):
    type: Annotated[
        Literal["property"],
        Field(
            description="The kind of ranking stage. `property` ranks by an object property value.",
            examples=["property"],
            title="PropertyRankingType",
        ),
    ]
    property_id: Annotated[
        int, Field(description="Schema property id to rank by.", examples=[42])
    ]
    sort_order: Annotated[
        PropertyRankingSortOrder,
        Field(
            description="Direction to sort the property value.",
            examples=["ascending"],
            title="PropertyRankingSortOrder",
        ),
    ]


class PropertyRankingRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["property"],
        Field(
            description="The kind of ranking stage. `property` ranks by an object property value.",
            examples=["property"],
            title="PropertyRankingRequestType",
        ),
    ]
    property_id: Annotated[
        int, Field(description="Schema property id to rank by.", examples=[42])
    ]
    sort_order: Annotated[
        PropertyRankingSortOrder,
        Field(
            description="Direction to sort the property value.",
            examples=["ascending"],
            title="PropertyRankingRequestSortOrder",
        ),
    ]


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


class RandomRanking(KlaviyoModel):
    type: Annotated[
        Literal["random"],
        Field(
            description="The kind of ranking stage. `random` puts records in a random order.",
            examples=["random"],
            title="RandomRankingType",
        ),
    ]


class RandomRankingRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["random"],
        Field(
            description="The kind of ranking stage. `random` puts records in a random order.",
            examples=["random"],
            title="RandomRankingRequestType",
        ),
    ]


class RecipientParameter(KlaviyoModel):
    name: Annotated[str, Field(description="Parameter name.", examples=["locale"])]
    property_id: Annotated[
        int,
        Field(
            description="Object-side property id the parameter matches against.",
            examples=[7],
        ),
    ]
    operator: Annotated[
        Literal["equals"],
        Field(
            description="Match operator.",
            examples=["equals"],
            title="RecipientParameterOperator",
        ),
    ] = "equals"
    default_value: Annotated[
        str | int | float | bool | None,
        Field(
            description="Fallback when the parameter cannot be resolved for a recipient."
        ),
    ] = None


class RecipientParameterRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str, Field(description="Parameter name.", examples=["locale"])]
    property_id: Annotated[
        int,
        Field(
            description="Object-side property id the parameter matches against.",
            examples=[7],
        ),
    ]
    operator: Annotated[
        Literal["equals"],
        Field(
            description="Match operator.",
            examples=["equals"],
            title="RecipientParameterRequestOperator",
        ),
    ] = "equals"
    default_value: Annotated[
        str | int | float | bool | None,
        Field(
            description="Fallback when the parameter cannot be resolved for a recipient."
        ),
    ] = None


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


class UpdatedAtRanking(KlaviyoModel):
    type: Annotated[
        Literal["updated_at"],
        Field(
            description="The kind of ranking stage. `updated_at` ranks by when a record was last updated.",
            examples=["updated_at"],
            title="UpdatedAtRankingType",
        ),
    ]


class UpdatedAtRankingRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["updated_at"],
        Field(
            description="The kind of ranking stage. `updated_at` ranks by when a record was last updated.",
            examples=["updated_at"],
            title="UpdatedAtRankingRequestType",
        ),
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


class ExponentialDecayConfig(KlaviyoModel):
    type: Annotated[
        Literal["exponential"],
        Field(
            description="The kind of decay. `exponential` halves an event's weight every half-life.",
            examples=["exponential"],
            title="ExponentialDecayConfigType",
        ),
    ]
    lookback_window_days: Annotated[
        int, Field(description="Lookback window in days, from 1 to 90.", examples=[30])
    ]
    decay_half_life_days: Annotated[
        float,
        Field(description="Score halves every decay_half_life_days.", examples=[7]),
    ]


class ExponentialDecayConfigRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["exponential"],
        Field(
            description="The kind of decay. `exponential` halves an event's weight every half-life.",
            examples=["exponential"],
            title="ExponentialDecayConfigRequestType",
        ),
    ]
    lookback_window_days: Annotated[
        int, Field(description="Lookback window in days, from 1 to 90.", examples=[30])
    ]
    decay_half_life_days: Annotated[
        float,
        Field(description="Score halves every decay_half_life_days.", examples=[7]),
    ]


class FilterConditionGroup(KlaviyoModel):
    conditions: Annotated[
        list[PropertyFilterCondition],
        Field(
            description="Conditions in this group.",
            examples=[
                [
                    {
                        "type": "property",
                        "property_filters": [
                            {
                                "property_type": "numeric",
                                "property_id": 7,
                                "operator": "lte",
                                "value": 20,
                            }
                        ],
                    }
                ]
            ],
        ),
    ]
    operator: Annotated[
        FilterConditionGroupOperator | None,
        Field(
            description="How conditions in this group combine.",
            examples=["OR"],
            title="FilterConditionGroupOperator",
        ),
    ] = "OR"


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


class ProfileTypeResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile-object-type"], Field(title="ProfileTypeEnum")]
    id: str


class GetTypeProfileTypesRelationshipsResponseCollection(KlaviyoModel):
    data: list[ProfileTypeResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class RecordResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-record"], Field(title="RecordEnum")]
    id: str


class GetTypeRecordsRelationshipsResponseCollection(KlaviyoModel):
    data: list[RecordResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTypeSchemaVersionsRelationshipsResponseCollection(
    GetSchemaSchemasRelationshipsResponseCollection
):
    pass


class TypeResourceIdentifier(TypeResourceIdentifier11):
    pass


class GetTypeTypesRelationshipsResponseCollection(KlaviyoModel):
    data: list[TypeResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class InlineSortRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    lid: Annotated[
        str,
        Field(
            description="A name you choose for this sort, such as `sort-1`. It must be unique within the request. Set the `id` of the feed's `object-sort` relationship to this name. It is replaced by the real ID when the sort is created.",
            examples=["sort-1"],
        ),
    ]
    ranking_cascade: Annotated[
        list[
            AlgorithmRankingRequest
            | PropertyRankingRequest
            | RandomRankingRequest
            | UpdatedAtRankingRequest
            | CreatedAtRankingRequest
        ],
        Field(
            description="Ordered ranking stages. First is the primary sort; the rest are tiebreakers.",
            examples=[
                [
                    {
                        "type": "algorithm",
                        "algorithm_id": "algo-1",
                        "sort_order": "descending",
                    }
                ]
            ],
        ),
    ]
    name: Annotated[str, Field(description="Sort name.", examples=["Best Selling"])]
    description: Annotated[str, Field(description="Optional description.")] = ""


class InlineSortRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-sort"], Field(title="SortResourceName")] = (
        "object-sort"
    )
    attributes: InlineSortRequest


class LinearDecayConfig(KlaviyoModel):
    type: Annotated[
        Literal["linear"],
        Field(
            description="The kind of decay. `linear` lowers an event's weight steadily as it ages.",
            examples=["linear"],
            title="LinearDecayConfigType",
        ),
    ]
    lookback_window_days: Annotated[
        int, Field(description="Lookback window in days, from 1 to 90.", examples=[30])
    ]


class LinearDecayConfigRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["linear"],
        Field(
            description="The kind of decay. `linear` lowers an event's weight steadily as it ages.",
            examples=["linear"],
            title="LinearDecayConfigRequestType",
        ),
    ]
    lookback_window_days: Annotated[
        int, Field(description="Lookback window in days, from 1 to 90.", examples=[30])
    ]


class NoDecayConfig(KlaviyoModel):
    type: Annotated[
        Literal["no_decay"],
        Field(
            description="The kind of decay. `no_decay` weights every event in the window equally.",
            examples=["no_decay"],
            title="NoDecayConfigType",
        ),
    ]
    lookback_window_days: Annotated[
        int, Field(description="Lookback window in days, from 1 to 90.", examples=[30])
    ]


class NoDecayConfigRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["no_decay"],
        Field(
            description="The kind of decay. `no_decay` weights every event in the window equally.",
            examples=["no_decay"],
            title="NoDecayConfigRequestType",
        ),
    ]
    lookback_window_days: Annotated[
        int, Field(description="Lookback window in days, from 1 to 90.", examples=[30])
    ]


class FeedCreateRequestRequestSort(KlaviyoModel):
    """
    Creates a new object sort along with this feed. Give it a `lid`, then set the `id` of the feed's `object-sort` relationship to that `lid`. To use an existing sort instead, set that `id` to the sort's ID.
    """

    model_config = ConfigDict(extra="forbid")
    data: InlineSortRequestData


class TypeResourceIdentifier1(TypeResourceIdentifier13):
    pass


class FeedCreateRequestRequestRelationshipsType(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[TypeResourceIdentifier1, Field(title="TypeResourceIdentifier")]


class SortResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-sort"], Field(title="SortResourceName")] = (
        "object-sort"
    )
    id: str


class FeedCreateRequestRequestRelationshipsSort(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[SortResourceIdentifier, Field(title="SortResourceIdentifier")]


class FilterResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["object-filter"], Field(title="FilterResourceName")] = (
        "object-filter"
    )
    id: str


class FeedCreateRequestRequestRelationshipsFilter(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[FilterResourceIdentifier, Field(title="FilterResourceIdentifier")]


class FeedCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        FeedCreateRequestRequestRelationshipsType,
        Field(alias="object-type", title="FeedCreateRequestRequestRelationshipsType"),
    ]
    object_sort: Annotated[
        FeedCreateRequestRequestRelationshipsSort,
        Field(alias="object-sort", title="FeedCreateRequestRequestRelationshipsSort"),
    ]
    object_filter: Annotated[
        FeedCreateRequestRequestRelationshipsFilter | None,
        Field(
            alias="object-filter", title="FeedCreateRequestRequestRelationshipsFilter"
        ),
    ] = None


class FeedResponseRelationshipsSort(KlaviyoModel):
    data: Annotated[
        SortResourceIdentifier | None, Field(title="SortResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class FeedResponseRelationshipsType(KlaviyoModel):
    data: Annotated[
        TypeResourceIdentifier1 | None, Field(title="TypeResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class FeedResponseRelationshipsFilter(KlaviyoModel):
    data: Annotated[
        FilterResourceIdentifier | None, Field(title="FilterResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class FeedResponseRelationships(KlaviyoModel):
    object_sort: Annotated[
        FeedResponseRelationshipsSort,
        Field(alias="object-sort", title="FeedResponseRelationshipsSort"),
    ]
    object_type: Annotated[
        FeedResponseRelationshipsType | None,
        Field(alias="object-type", title="FeedResponseRelationshipsType"),
    ] = None
    object_filter: Annotated[
        FeedResponseRelationshipsFilter | None,
        Field(alias="object-filter", title="FeedResponseRelationshipsFilter"),
    ] = None


class FeedResponseData(KlaviyoModel):
    type: Annotated[Literal["object-feed"], Field(title="FeedResourceName")] = (
        "object-feed"
    )
    id: Annotated[
        str,
        Field(
            description="Feed identifier (ULID).",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    attributes: FeedResponse
    relationships: Annotated[
        FeedResponseRelationships, Field(title="FeedResponseRelationships")
    ]
    links: Links


class FeedResponseDataListWrapper(KlaviyoModel):
    data: list[FeedResponseData]
    links: CollectionLinks | None = None


class FeedResponseDataWrapper(KlaviyoModel):
    data: FeedResponseData
    links: Links | None = None


class FeedUpdateRequestRequestRelationshipsFilter(
    FeedCreateRequestRequestRelationshipsFilter
):
    pass


class FeedUpdateRequestRequestRelationshipsSort(
    FeedCreateRequestRequestRelationshipsSort
):
    pass


class FeedUpdateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_filter: Annotated[
        FeedUpdateRequestRequestRelationshipsFilter | None,
        Field(
            alias="object-filter", title="FeedUpdateRequestRequestRelationshipsFilter"
        ),
    ] = None
    object_sort: Annotated[
        FeedUpdateRequestRequestRelationshipsSort | None,
        Field(alias="object-sort", title="FeedUpdateRequestRequestRelationshipsSort"),
    ] = None


class FeedUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-feed"], Field(title="FeedResourceName")] = (
        "object-feed"
    )
    id: str | None = None
    attributes: FeedUpdateRequestRequest
    relationships: Annotated[
        FeedUpdateRequestRequestRelationships | None,
        Field(title="FeedUpdateRequestRequestRelationships"),
    ] = None


class FeedUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FeedUpdateRequestRequestData


class FilterCreateRequestRequestRelationshipsType(
    FeedCreateRequestRequestRelationshipsType
):
    pass


class FilterCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        FilterCreateRequestRequestRelationshipsType,
        Field(alias="object-type", title="FilterCreateRequestRequestRelationshipsType"),
    ]


class FilterResponse(KlaviyoModel):
    name: Annotated[str, Field(description="Filter name.", examples=["Cheap skincare"])]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the filter was created.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="When the filter was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    description: Annotated[str | None, Field(description="Filter description.")] = ""
    condition_groups: Annotated[
        list[FilterConditionGroup] | None,
        Field(description="Grouped filter conditions."),
    ] = None
    condition_groups_operator: Annotated[
        InlineFilterRequestConditionGroupsOperator | None,
        Field(
            description="How condition groups combine.",
            examples=["AND"],
            title="FilterResponseConditionGroupsOperator",
        ),
    ] = "AND"
    recipient_parameters: Annotated[
        list[RecipientParameter] | None, Field(description="Per-recipient parameters.")
    ] = None
    last_used: Annotated[
        AwareDatetime | None,
        Field(
            description="Last time this filter was used to execute a query.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class FilterResponseRelationshipsType(FeedResponseRelationshipsType):
    pass


class FilterResponseRelationships(KlaviyoModel):
    object_type: Annotated[
        FilterResponseRelationshipsType | None,
        Field(alias="object-type", title="FilterResponseRelationshipsType"),
    ] = None


class FilterResponseData(KlaviyoModel):
    type: Annotated[Literal["object-filter"], Field(title="FilterResourceName")] = (
        "object-filter"
    )
    id: Annotated[
        str,
        Field(
            description="Filter identifier (ULID).",
            examples=["01HY42R3K8VN5M0PQ2T7XW9B1C"],
        ),
    ]
    attributes: FilterResponse
    relationships: Annotated[
        FilterResponseRelationships | None, Field(title="FilterResponseRelationships")
    ] = None
    links: Links


class FilterResponseDataListWrapper(KlaviyoModel):
    data: list[FilterResponseData]
    links: CollectionLinks | None = None


class FilterResponseDataWrapper(KlaviyoModel):
    data: FilterResponseData
    links: Links | None = None


class RecordResponseRelationshipsType(FeedResponseRelationshipsType):
    pass


class RecordResponseRelationships(KlaviyoModel):
    object_type: Annotated[
        RecordResponseRelationshipsType | None,
        Field(alias="object-type", title="RecordResponseRelationshipsType"),
    ] = None


class RecordResponseData(KlaviyoModel):
    type: Annotated[Literal["object-record"], Field(title="RecordResourceName")] = (
        "object-record"
    )
    id: Annotated[
        str,
        Field(
            description="Object record identifier.",
            examples=["01HZRECORD0000000000000001"],
        ),
    ]
    attributes: RecordResponse
    relationships: Annotated[
        RecordResponseRelationships | None, Field(title="RecordResponseRelationships")
    ] = None
    links: Links


class RecordResponseDataListWrapper(KlaviyoModel):
    data: list[RecordResponseData]
    links: CollectionLinks | None = None


class TypeResourceIdentifier6(TypeResourceIdentifier11):
    pass


class SchemaCreateQueryRelationshipsType(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[TypeResourceIdentifier6, Field(title="TypeResourceIdentifier")]


class SchemaCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        SchemaCreateQueryRelationshipsType | None,
        Field(alias="object-type", title="SchemaCreateQueryRelationshipsType"),
    ] = None


class SchemaPartialUpdateQueryV2(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SchemaPartialUpdateQueryV2Resource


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


class SchemaResponseV2ObjectRelationshipsSourceMapping(
    SchemaResponseRelationshipsSourceMapping
):
    pass


class SchemaResponseV2ObjectRelationshipsSchemas(SchemaResponseRelationshipsSchemas):
    pass


class SchemaResponseV2ObjectRelationshipsProfileSchemas(
    SchemaResponseRelationshipsProfileSchemas
):
    pass


class SchemaResponseV2ObjectRelationships(KlaviyoModel):
    source_mapping: Annotated[
        SchemaResponseV2ObjectRelationshipsSourceMapping | None,
        Field(
            alias="source-mapping",
            title="SchemaResponseV2ObjectRelationshipsSourceMapping",
        ),
    ] = None
    object_schemas: Annotated[
        SchemaResponseV2ObjectRelationshipsSchemas | None,
        Field(
            alias="object-schemas", title="SchemaResponseV2ObjectRelationshipsSchemas"
        ),
    ] = None
    profile_object_schemas: Annotated[
        SchemaResponseV2ObjectRelationshipsProfileSchemas | None,
        Field(
            alias="profile-object-schemas",
            title="SchemaResponseV2ObjectRelationshipsProfileSchemas",
        ),
    ] = None


class SchemaResponseV2ObjectResource(KlaviyoModel):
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
        SchemaResponseV2ObjectAttributes,
        Field(title="SchemaResponseV2ObjectAttributes"),
    ]
    relationships: Annotated[
        SchemaResponseV2ObjectRelationships | None,
        Field(title="SchemaResponseV2ObjectRelationships"),
    ] = None
    links: Links


class ScoringAlgorithmCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    metric_sources: Annotated[
        list[MetricSourceRequest],
        Field(
            description="The event metric to score by. Only one metric source is supported.",
            examples=[
                [{"metric": "WdViEw", "event_property_path": "$extra.ProductID"}]
            ],
        ),
    ]
    aggregation: Annotated[
        InlineScoringAlgorithmRequestAggregation,
        Field(
            description="How events are turned into a score for each record. `count` adds 1 for each matching event. `sum` adds the `value` of each matching event.",
            examples=["count"],
            title="ScoringAlgorithmCreateRequestRequestAggregation",
        ),
    ]
    decay_config: Annotated[
        NoDecayConfigRequest | LinearDecayConfigRequest | ExponentialDecayConfigRequest,
        Field(
            description="Decay shape and lookback window.",
            examples=[
                {
                    "type": "exponential",
                    "lookback_window_days": 30,
                    "decay_half_life_days": 7,
                }
            ],
        ),
    ]
    name: Annotated[
        str, Field(description="Algorithm name.", examples=["Trending views"])
    ]
    description: Annotated[str, Field(description="Optional description.")] = ""


class TypeResourceIdentifier7(TypeResourceIdentifier13):
    pass


class ScoringAlgorithmCreateRequestRequestRelationshipsType(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[TypeResourceIdentifier7, Field(title="TypeResourceIdentifier")]


class ScoringAlgorithmCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        ScoringAlgorithmCreateRequestRequestRelationshipsType,
        Field(
            alias="object-type",
            title="ScoringAlgorithmCreateRequestRequestRelationshipsType",
        ),
    ]


class ScoringAlgorithmCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["object-scoring-algorithm"], Field(title="ScoringAlgorithmResourceName")
    ] = "object-scoring-algorithm"
    attributes: ScoringAlgorithmCreateRequestRequest
    relationships: Annotated[
        ScoringAlgorithmCreateRequestRequestRelationships,
        Field(title="ScoringAlgorithmCreateRequestRequestRelationships"),
    ]


class ScoringAlgorithmCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ScoringAlgorithmCreateRequestRequestData


class ScoringAlgorithmResponse(KlaviyoModel):
    name: Annotated[
        str, Field(description="Algorithm name.", examples=["Trending views"])
    ]
    metric_sources: Annotated[
        list[MetricSource],
        Field(
            description="The event metric used to score.",
            examples=[
                [{"metric": "WdViEw", "event_property_path": "$extra.ProductID"}]
            ],
        ),
    ]
    aggregation: Annotated[
        InlineScoringAlgorithmRequestAggregation,
        Field(
            description="How events are turned into a score for each record. `count` adds 1 for each matching event. `sum` adds the `value` of each matching event.",
            examples=["count"],
            title="ScoringAlgorithmResponseAggregation",
        ),
    ]
    decay_config: Annotated[
        NoDecayConfig
        | LinearDecayConfig
        | ExponentialDecayConfig
        | Annotated[
            UnknownVariant, KnownKinds("type", "exponential", "linear", "no_decay")
        ],
        Field(
            description="Decay configuration.",
            examples=[
                {
                    "type": "exponential",
                    "lookback_window_days": 30,
                    "decay_half_life_days": 7,
                }
            ],
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the algorithm was created.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="When the algorithm was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    description: Annotated[str | None, Field(description="Algorithm description.")] = ""


class ScoringAlgorithmResponseRelationshipsType(KlaviyoModel):
    data: Annotated[
        TypeResourceIdentifier7 | None, Field(title="TypeResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class ScoringAlgorithmResponseRelationships(KlaviyoModel):
    object_type: Annotated[
        ScoringAlgorithmResponseRelationshipsType | None,
        Field(alias="object-type", title="ScoringAlgorithmResponseRelationshipsType"),
    ] = None


class ScoringAlgorithmResponseData(KlaviyoModel):
    type: Annotated[
        Literal["object-scoring-algorithm"], Field(title="ScoringAlgorithmResourceName")
    ] = "object-scoring-algorithm"
    id: Annotated[
        str,
        Field(
            description="Algorithm identifier (ULID).",
            examples=["01HY42RB9C4XKD2M6NZ8QVT3PF"],
        ),
    ]
    attributes: ScoringAlgorithmResponse
    relationships: Annotated[
        ScoringAlgorithmResponseRelationships | None,
        Field(title="ScoringAlgorithmResponseRelationships"),
    ] = None
    links: Links


class ScoringAlgorithmResponseDataListWrapper(KlaviyoModel):
    data: list[ScoringAlgorithmResponseData]
    links: CollectionLinks | None = None


class ScoringAlgorithmResponseDataWrapper(KlaviyoModel):
    data: ScoringAlgorithmResponseData
    links: Links | None = None


class ScoringAlgorithmUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str | None, Field(description="New algorithm name.")] = None
    description: Annotated[str | None, Field(description="New description.")] = None
    metric_sources: Annotated[
        list[MetricSourceRequest] | None,
        Field(
            description="Replaces the metric source. Only one metric source is supported."
        ),
    ] = None
    aggregation: Annotated[
        InlineScoringAlgorithmRequestAggregation | None,
        Field(
            description="How events are turned into a score for each record. `count` adds 1 for each matching event. `sum` adds the `value` of each matching event.",
            title="ScoringAlgorithmUpdateRequestRequestAggregation",
        ),
    ] = None
    decay_config: Annotated[
        NoDecayConfigRequest
        | LinearDecayConfigRequest
        | ExponentialDecayConfigRequest
        | None,
        Field(description="Decay configuration."),
    ] = None


class ScoringAlgorithmUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["object-scoring-algorithm"], Field(title="ScoringAlgorithmResourceName")
    ] = "object-scoring-algorithm"
    id: str | None = None
    attributes: ScoringAlgorithmUpdateRequestRequest


class ScoringAlgorithmUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ScoringAlgorithmUpdateRequestRequestData


class SortCreateRequestRequestRelationshipsType(
    ScoringAlgorithmCreateRequestRequestRelationshipsType
):
    pass


class SortCreateRequestRequestRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    object_type: Annotated[
        SortCreateRequestRequestRelationshipsType,
        Field(alias="object-type", title="SortCreateRequestRequestRelationshipsType"),
    ]


class SortResponse(KlaviyoModel):
    name: Annotated[
        str, Field(description="Human-readable sort name.", examples=["Best Selling"])
    ]
    ranking_cascade: Annotated[
        list[
            AlgorithmRanking
            | PropertyRanking
            | RandomRanking
            | UpdatedAtRanking
            | CreatedAtRanking
            | Annotated[
                UnknownVariant,
                KnownKinds(
                    "type",
                    "algorithm",
                    "created_at",
                    "property",
                    "random",
                    "updated_at",
                ),
            ]
        ],
        Field(
            description="Ordered ranking stages.",
            examples=[
                [
                    {
                        "type": "algorithm",
                        "algorithm_id": "01HY42RB9C4XKD2M6NZ8QVT3PF",
                        "sort_order": "descending",
                    }
                ]
            ],
        ),
    ]
    created_at: Annotated[
        AwareDatetime,
        Field(
            description="When the sort was created.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated_at: Annotated[
        AwareDatetime,
        Field(
            description="When the sort was last updated.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    description: Annotated[str | None, Field(description="Sort description.")] = ""


class SortResponseRelationshipsType(ScoringAlgorithmResponseRelationshipsType):
    pass


class SortResponseRelationshipsScoringAlgorithms(KlaviyoModel):
    data: list[ScoringAlgorithmResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SortResponseRelationships(KlaviyoModel):
    object_type: Annotated[
        SortResponseRelationshipsType | None,
        Field(alias="object-type", title="SortResponseRelationshipsType"),
    ] = None
    object_scoring_algorithms: Annotated[
        SortResponseRelationshipsScoringAlgorithms | None,
        Field(
            alias="object-scoring-algorithms",
            title="SortResponseRelationshipsScoringAlgorithms",
        ),
    ] = None


class SortResponseData(KlaviyoModel):
    type: Annotated[Literal["object-sort"], Field(title="SortResourceName")] = (
        "object-sort"
    )
    id: Annotated[
        str,
        Field(
            description="Sort identifier (ULID).",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    attributes: SortResponse
    relationships: Annotated[
        SortResponseRelationships | None, Field(title="SortResponseRelationships")
    ] = None
    links: Links


class SortResponseDataListWrapper(KlaviyoModel):
    data: list[SortResponseData]
    links: CollectionLinks | None = None


class SortResponseDataWrapper(KlaviyoModel):
    data: SortResponseData
    links: Links | None = None


class SortUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str | None, Field(description="New sort name.", examples=["Recently Updated"])
    ] = None
    description: Annotated[str | None, Field(description="New sort description.")] = (
        None
    )
    ranking_cascade: Annotated[
        list[
            AlgorithmRankingRequest
            | PropertyRankingRequest
            | RandomRankingRequest
            | UpdatedAtRankingRequest
            | CreatedAtRankingRequest
        ]
        | None,
        Field(
            description="Full replacement for the ordered ranking stages.",
            examples=[[{"type": "updated_at"}]],
        ),
    ] = None


class SortUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-sort"], Field(title="SortResourceName")] = (
        "object-sort"
    )
    id: str | None = None
    attributes: SortUpdateRequestRequest


class SortUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SortUpdateRequestRequestData


class TypeResponseV2ObjectRelationshipsCurrentSchema(KlaviyoModel):
    data: Annotated[
        SchemaResponseResource | SchemaResourceIdentifier | None,
        Field(title="SchemaResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TypeResponseV2ObjectRelationshipsDraftSchema(
    TypeResponseV2ObjectRelationshipsCurrentSchema
):
    pass


class TypeResponseV2ObjectRelationshipsSchemaVersions(
    SchemaResponseRelationshipsSchemas
):
    pass


class TypeResponseV2ObjectRelationshipsTypes(KlaviyoModel):
    data: list[TypeRelationshipResponseResource | TypeResourceIdentifier11] | None = (
        None
    )
    links: RelationshipLinks | None = None


class TypeResponseV2ObjectRelationshipsProfileTypes(KlaviyoModel):
    data: (
        list[ProfileTypeRelationshipResponseResource | ProfileTypeResourceIdentifier]
        | None
    ) = None
    links: RelationshipLinks | None = None


class TypeResponseV2ObjectRelationships(KlaviyoModel):
    current_schema: Annotated[
        TypeResponseV2ObjectRelationshipsCurrentSchema | None,
        Field(
            alias="current-schema",
            title="TypeResponseV2ObjectRelationshipsCurrentSchema",
        ),
    ] = None
    draft_schema: Annotated[
        TypeResponseV2ObjectRelationshipsDraftSchema | None,
        Field(
            alias="draft-schema", title="TypeResponseV2ObjectRelationshipsDraftSchema"
        ),
    ] = None
    schema_versions: Annotated[
        TypeResponseV2ObjectRelationshipsSchemaVersions | None,
        Field(
            alias="schema-versions",
            title="TypeResponseV2ObjectRelationshipsSchemaVersions",
        ),
    ] = None
    object_types: Annotated[
        TypeResponseV2ObjectRelationshipsTypes | None,
        Field(alias="object-types", title="TypeResponseV2ObjectRelationshipsTypes"),
    ] = None
    profile_object_types: Annotated[
        TypeResponseV2ObjectRelationshipsProfileTypes | None,
        Field(
            alias="profile-object-types",
            title="TypeResponseV2ObjectRelationshipsProfileTypes",
        ),
    ] = None


class TypeResponseV2ObjectResource(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object type",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD"],
        ),
    ]
    attributes: Annotated[
        TypeResponseV2ObjectAttributes, Field(title="TypeResponseV2ObjectAttributes")
    ]
    relationships: Annotated[
        TypeResponseV2ObjectRelationships | None,
        Field(title="TypeResponseV2ObjectRelationships"),
    ] = None
    links: Links


class PatchSchemaResponseV2DataRelationshipsSourceMapping(
    SchemaResponseRelationshipsSourceMapping
):
    pass


class PatchSchemaResponseV2DataRelationshipsSchemas(SchemaResponseRelationshipsSchemas):
    pass


class PatchSchemaResponseV2DataRelationshipsProfileSchemas(
    SchemaResponseRelationshipsProfileSchemas
):
    pass


class PatchSchemaResponseV2DataRelationships(KlaviyoModel):
    source_mapping: Annotated[
        PatchSchemaResponseV2DataRelationshipsSourceMapping | None,
        Field(
            alias="source-mapping",
            title="PatchSchemaResponseV2DataRelationshipsSourceMapping",
        ),
    ] = None
    object_schemas: Annotated[
        PatchSchemaResponseV2DataRelationshipsSchemas | None,
        Field(
            alias="object-schemas",
            title="PatchSchemaResponseV2DataRelationshipsSchemas",
        ),
    ] = None
    profile_object_schemas: Annotated[
        PatchSchemaResponseV2DataRelationshipsProfileSchemas | None,
        Field(
            alias="profile-object-schemas",
            title="PatchSchemaResponseV2DataRelationshipsProfileSchemas",
        ),
    ] = None


class PatchSchemaResponseV2Data(KlaviyoModel):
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
        PatchSchemaResponseV2DataAttributes,
        Field(title="PatchSchemaResponseV2DataAttributes"),
    ]
    relationships: Annotated[
        PatchSchemaResponseV2DataRelationships | None,
        Field(title="PatchSchemaResponseV2DataRelationships"),
    ] = None
    links: Links


class PatchSchemaResponseV2(KlaviyoModel):
    data: Annotated[PatchSchemaResponseV2Data, Field(title="PatchSchemaResponseV2Data")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostSchemaResponseV2DataRelationshipsSourceMapping(
    SchemaResponseRelationshipsSourceMapping
):
    pass


class PostSchemaResponseV2DataRelationshipsSchemas(SchemaResponseRelationshipsSchemas):
    pass


class PostSchemaResponseV2DataRelationshipsProfileSchemas(
    SchemaResponseRelationshipsProfileSchemas
):
    pass


class PostSchemaResponseV2DataRelationships(KlaviyoModel):
    source_mapping: Annotated[
        PostSchemaResponseV2DataRelationshipsSourceMapping | None,
        Field(
            alias="source-mapping",
            title="PostSchemaResponseV2DataRelationshipsSourceMapping",
        ),
    ] = None
    object_schemas: Annotated[
        PostSchemaResponseV2DataRelationshipsSchemas | None,
        Field(
            alias="object-schemas", title="PostSchemaResponseV2DataRelationshipsSchemas"
        ),
    ] = None
    profile_object_schemas: Annotated[
        PostSchemaResponseV2DataRelationshipsProfileSchemas | None,
        Field(
            alias="profile-object-schemas",
            title="PostSchemaResponseV2DataRelationshipsProfileSchemas",
        ),
    ] = None


class PostSchemaResponseV2Data(KlaviyoModel):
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
        PostSchemaResponseV2DataAttributes,
        Field(title="PostSchemaResponseV2DataAttributes"),
    ]
    relationships: Annotated[
        PostSchemaResponseV2DataRelationships | None,
        Field(title="PostSchemaResponseV2DataRelationships"),
    ] = None
    links: Links


class PostSchemaResponseV2(KlaviyoModel):
    data: Annotated[PostSchemaResponseV2Data, Field(title="PostSchemaResponseV2Data")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTypeResponseV2DataRelationshipsCurrentSchema(
    TypeResponseV2ObjectRelationshipsCurrentSchema
):
    pass


class PostTypeResponseV2DataRelationshipsDraftSchema(
    TypeResponseV2ObjectRelationshipsCurrentSchema
):
    pass


class PostTypeResponseV2DataRelationshipsSchemaVersions(
    SchemaResponseRelationshipsSchemas
):
    pass


class PostTypeResponseV2DataRelationshipsTypes(TypeResponseV2ObjectRelationshipsTypes):
    pass


class PostTypeResponseV2DataRelationshipsProfileTypes(
    TypeResponseV2ObjectRelationshipsProfileTypes
):
    pass


class PostTypeResponseV2DataRelationships(KlaviyoModel):
    current_schema: Annotated[
        PostTypeResponseV2DataRelationshipsCurrentSchema | None,
        Field(
            alias="current-schema",
            title="PostTypeResponseV2DataRelationshipsCurrentSchema",
        ),
    ] = None
    draft_schema: Annotated[
        PostTypeResponseV2DataRelationshipsDraftSchema | None,
        Field(
            alias="draft-schema", title="PostTypeResponseV2DataRelationshipsDraftSchema"
        ),
    ] = None
    schema_versions: Annotated[
        PostTypeResponseV2DataRelationshipsSchemaVersions | None,
        Field(
            alias="schema-versions",
            title="PostTypeResponseV2DataRelationshipsSchemaVersions",
        ),
    ] = None
    object_types: Annotated[
        PostTypeResponseV2DataRelationshipsTypes | None,
        Field(alias="object-types", title="PostTypeResponseV2DataRelationshipsTypes"),
    ] = None
    profile_object_types: Annotated[
        PostTypeResponseV2DataRelationshipsProfileTypes | None,
        Field(
            alias="profile-object-types",
            title="PostTypeResponseV2DataRelationshipsProfileTypes",
        ),
    ] = None


class PostTypeResponseV2Data(KlaviyoModel):
    type: Annotated[Literal["object-type"], Field(title="TypeEnum")] = "object-type"
    id: Annotated[
        str,
        Field(
            description="The ULID ID of the object type",
            examples=["01JXKYCN9A5M3QPVR8T2WE4BLD"],
        ),
    ]
    attributes: Annotated[
        PostTypeResponseV2DataAttributes,
        Field(title="PostTypeResponseV2DataAttributes"),
    ]
    relationships: Annotated[
        PostTypeResponseV2DataRelationships | None,
        Field(title="PostTypeResponseV2DataRelationships"),
    ] = None
    links: Links


class PostTypeResponseV2(KlaviyoModel):
    data: Annotated[PostTypeResponseV2Data, Field(title="PostTypeResponseV2Data")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class ProfileRecordSetCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["profile-record-set"], Field(title="ProfileRecordSetResourceName")
    ] = "profile-record-set"
    attributes: ProfileRecordSetCreateRequestRequest
    relationships: Annotated[
        ProfileRecordSetCreateRequestRequestRelationships,
        Field(title="ProfileRecordSetCreateRequestRequestRelationships"),
    ]


class ProfileRecordSetCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ProfileRecordSetCreateRequestRequestData


class ProfileRecordSetResponseRelationshipsType(KlaviyoModel):
    data: Annotated[
        TypeResourceIdentifier13 | None, Field(title="TypeResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class ProfileRecordSetResponseRelationships(KlaviyoModel):
    object_type: Annotated[
        ProfileRecordSetResponseRelationshipsType | None,
        Field(alias="object-type", title="ProfileRecordSetResponseRelationshipsType"),
    ] = None


class ProfileRecordSetResponseData(KlaviyoModel):
    type: Annotated[
        Literal["profile-record-set"], Field(title="ProfileRecordSetResourceName")
    ] = "profile-record-set"
    id: Annotated[
        str,
        Field(
            description="Record set identifier (ULID).",
            examples=["01HY42QVZMDP0ZP8HYSXS5P240"],
        ),
    ]
    attributes: ProfileRecordSetResponse
    relationships: Annotated[
        ProfileRecordSetResponseRelationships | None,
        Field(title="ProfileRecordSetResponseRelationships"),
    ] = None
    links: Links


class ProfileRecordSetResponseDataListWrapper(KlaviyoModel):
    data: list[ProfileRecordSetResponseData]
    links: CollectionLinks | None = None


class ProfileRecordSetResponseDataWrapper(KlaviyoModel):
    data: ProfileRecordSetResponseData
    links: Links | None = None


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


class PropertyFilterConditionRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["property"],
        Field(
            description="The kind of condition. `property` filters on object property values.",
            examples=["property"],
            title="PropertyFilterConditionRequestType",
        ),
    ]
    property_filters: Annotated[
        list[PropertyFilterRequest],
        Field(
            description="Property predicates, AND-ed.",
            examples=[
                [
                    {
                        "property_type": "numeric",
                        "property_id": 7,
                        "operator": "lte",
                        "value": 20,
                    }
                ]
            ],
        ),
    ]
    object_type_relationship_ids: Annotated[
        list[str] | None,
        Field(
            description="Ordered relationship ids to traverse before applying the filters."
        ),
    ] = None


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


class FilterConditionGroupRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    conditions: Annotated[
        list[PropertyFilterConditionRequest],
        Field(
            description="Conditions in this group.",
            examples=[
                [
                    {
                        "type": "property",
                        "property_filters": [
                            {
                                "property_type": "numeric",
                                "property_id": 7,
                                "operator": "lte",
                                "value": 20,
                            }
                        ],
                    }
                ]
            ],
        ),
    ]
    operator: Annotated[
        FilterConditionGroupOperator,
        Field(
            description="How conditions in this group combine.",
            examples=["OR"],
            title="FilterConditionGroupRequestOperator",
        ),
    ] = "OR"


class GetSchemaResponse(KlaviyoModel):
    data: Annotated[SchemaResponseResource, Field(title="GetSchemaResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetSchemaResponseCollection(KlaviyoModel):
    data: list[SchemaResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetSchemaResponseV2(KlaviyoModel):
    data: SchemaResponseV2ObjectResource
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


class GetTypeResponseV2Collection(KlaviyoModel):
    data: list[TypeResponseV2ObjectResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[SchemaResponseV2ObjectResource] | None = None


class GetTypeResponseV2(KlaviyoModel):
    data: TypeResponseV2ObjectResource
    included: (
        list[
            Annotated[
                TypeRelationshipResponseResource
                | SchemaResponseV2ObjectResource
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


class InlineFilterRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    lid: Annotated[
        str,
        Field(
            description="A name you choose for this filter, such as `filter-1`. It must be unique within the request. Set the `id` of the feed's `object-filter` relationship to this name. It is replaced by the real ID when the filter is created.",
            examples=["filter-1"],
        ),
    ]
    name: Annotated[str, Field(description="Filter name.", examples=["Cheap skincare"])]
    description: Annotated[str, Field(description="Optional description.")] = ""
    condition_groups: Annotated[
        list[FilterConditionGroupRequest] | None,
        Field(description="Grouped filter conditions."),
    ] = None
    condition_groups_operator: Annotated[
        InlineFilterRequestConditionGroupsOperator,
        Field(
            description="How condition groups combine.",
            examples=["AND"],
            title="InlineFilterRequestConditionGroupsOperator",
        ),
    ] = "AND"
    recipient_parameters: Annotated[
        list[RecipientParameterRequest] | None,
        Field(description="Per-recipient parameters (capped at 1)."),
    ] = None


class InlineFilterRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-filter"], Field(title="FilterResourceName")] = (
        "object-filter"
    )
    attributes: InlineFilterRequest


class InlineScoringAlgorithmRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    lid: Annotated[
        str,
        Field(
            description="A name you choose for this algorithm, such as `algo-1`. It must be unique within the request. Use it as the `algorithm_id` of a stage in the inline sort's `ranking_cascade`. It is replaced by the real ID when the algorithm is created.",
            examples=["algo-1"],
        ),
    ]
    metric_sources: Annotated[
        list[MetricSourceRequest],
        Field(
            description="The event metric to score by. Only one metric source is supported.",
            examples=[
                [{"metric": "WdViEw", "event_property_path": "$extra.ProductID"}]
            ],
        ),
    ]
    aggregation: Annotated[
        InlineScoringAlgorithmRequestAggregation,
        Field(
            description="How events are turned into a score for each record. `count` adds 1 for each matching event. `sum` adds the `value` of each matching event.",
            examples=["count"],
            title="InlineScoringAlgorithmRequestAggregation",
        ),
    ]
    decay_config: Annotated[
        NoDecayConfigRequest | LinearDecayConfigRequest | ExponentialDecayConfigRequest,
        Field(
            description="Decay shape and lookback window.",
            examples=[
                {
                    "type": "exponential",
                    "lookback_window_days": 30,
                    "decay_half_life_days": 7,
                }
            ],
        ),
    ]
    name: Annotated[
        str, Field(description="Algorithm name.", examples=["Trending views"])
    ]
    description: Annotated[str, Field(description="Optional description.")] = ""


class InlineScoringAlgorithmRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["object-scoring-algorithm"], Field(title="ScoringAlgorithmResourceName")
    ] = "object-scoring-algorithm"
    attributes: InlineScoringAlgorithmRequest


class FeedCreateRequestRequestFilter(KlaviyoModel):
    """
    Creates a new object filter along with this feed. Give it a `lid`, then set the `id` of the feed's `object-filter` relationship to that `lid`.
    """

    model_config = ConfigDict(extra="forbid")
    data: InlineFilterRequestData


class FeedCreateRequestRequestScoringAlgorithms(KlaviyoModel):
    """
    Creates new object scoring algorithms along with this feed. Give each a `lid`, then use that `lid` as the `algorithm_id` of a stage in the new sort's `ranking_cascade`.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[InlineScoringAlgorithmRequestData]


class FeedCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str,
        Field(
            description="Human-readable feed name.",
            examples=["Recently Viewed Skincare"],
        ),
    ]
    description: Annotated[
        str,
        Field(
            description="Optional feed description.",
            examples=["Products this profile viewed recently"],
        ),
    ] = ""
    profile_record_sets: Annotated[
        list[FeedProfileRecordSetRequest] | None,
        Field(
            description="Profile record sets attached to this feed. Each has a `mode` that includes or excludes the records it matches."
        ),
    ] = None
    object_filter: Annotated[
        FeedCreateRequestRequestFilter | None,
        Field(
            alias="object-filter",
            description="Creates a new object filter along with this feed. Give it a `lid`, then set the `id` of the feed's `object-filter` relationship to that `lid`.",
            title="FeedCreateRequestRequestFilter",
        ),
    ] = None
    object_scoring_algorithms: Annotated[
        FeedCreateRequestRequestScoringAlgorithms | None,
        Field(
            alias="object-scoring-algorithms",
            description="Creates new object scoring algorithms along with this feed. Give each a `lid`, then use that `lid` as the `algorithm_id` of a stage in the new sort's `ranking_cascade`.",
            title="FeedCreateRequestRequestScoringAlgorithms",
        ),
    ] = None
    object_sort: Annotated[
        FeedCreateRequestRequestSort | None,
        Field(
            alias="object-sort",
            description="Creates a new object sort along with this feed. Give it a `lid`, then set the `id` of the feed's `object-sort` relationship to that `lid`. To use an existing sort instead, set that `id` to the sort's ID.",
            title="FeedCreateRequestRequestSort",
        ),
    ] = None


class FeedCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-feed"], Field(title="FeedResourceName")] = (
        "object-feed"
    )
    attributes: FeedCreateRequestRequest
    relationships: Annotated[
        FeedCreateRequestRequestRelationships,
        Field(title="FeedCreateRequestRequestRelationships"),
    ]


class FeedCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FeedCreateRequestRequestData


class FilterCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str, Field(description="Filter name.", examples=["Cheap skincare"])]
    description: Annotated[str, Field(description="Optional description.")] = ""
    condition_groups: Annotated[
        list[FilterConditionGroupRequest] | None,
        Field(
            description="Grouped filter conditions. With none, all records are eligible."
        ),
    ] = None
    condition_groups_operator: Annotated[
        InlineFilterRequestConditionGroupsOperator,
        Field(
            description="How condition groups combine.",
            examples=["AND"],
            title="FilterCreateRequestRequestConditionGroupsOperator",
        ),
    ] = "AND"
    recipient_parameters: Annotated[
        list[RecipientParameterRequest] | None,
        Field(description="Per-recipient parameters (capped at 1)."),
    ] = None


class FilterCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-filter"], Field(title="FilterResourceName")] = (
        "object-filter"
    )
    attributes: FilterCreateRequestRequest
    relationships: Annotated[
        FilterCreateRequestRequestRelationships,
        Field(title="FilterCreateRequestRequestRelationships"),
    ]


class FilterCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FilterCreateRequestRequestData


class FilterUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str | None, Field(description="New filter name.")] = None
    description: Annotated[str | None, Field(description="New description.")] = None
    condition_groups: Annotated[
        list[FilterConditionGroupRequest] | None,
        Field(description="Full replacement for the grouped conditions."),
    ] = None
    condition_groups_operator: Annotated[
        InlineFilterRequestConditionGroupsOperator | None,
        Field(
            description="How condition groups combine.",
            title="FilterUpdateRequestRequestConditionGroupsOperator",
        ),
    ] = None
    recipient_parameters: Annotated[
        list[RecipientParameterRequest] | None,
        Field(description="Per-recipient parameters (capped at 1)."),
    ] = None


class FilterUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-filter"], Field(title="FilterResourceName")] = (
        "object-filter"
    )
    id: str | None = None
    attributes: FilterUpdateRequestRequest


class FilterUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: FilterUpdateRequestRequestData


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


class SortCreateRequestRequestScoringAlgorithms(KlaviyoModel):
    """
    Creates new object scoring algorithms along with this sort. Give each a `lid`, then use that `lid` as the `algorithm_id` of a stage in the `ranking_cascade`.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[InlineScoringAlgorithmRequestData]


class SortCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str, Field(description="Human-readable sort name.", examples=["Best Selling"])
    ]
    ranking_cascade: Annotated[
        list[
            AlgorithmRankingRequest
            | PropertyRankingRequest
            | RandomRankingRequest
            | UpdatedAtRankingRequest
            | CreatedAtRankingRequest
        ],
        Field(
            description="Ordered ranking stages. First is the primary sort; the rest are tiebreakers.",
            examples=[
                [
                    {
                        "type": "algorithm",
                        "algorithm_id": "01HY42RB9C4XKD2M6NZ8QVT3PF",
                        "sort_order": "descending",
                    },
                    {"type": "updated_at"},
                ]
            ],
        ),
    ]
    description: Annotated[str, Field(description="Optional sort description.")] = ""
    object_scoring_algorithms: Annotated[
        SortCreateRequestRequestScoringAlgorithms | None,
        Field(
            alias="object-scoring-algorithms",
            description="Creates new object scoring algorithms along with this sort. Give each a `lid`, then use that `lid` as the `algorithm_id` of a stage in the `ranking_cascade`.",
            title="SortCreateRequestRequestScoringAlgorithms",
        ),
    ] = None


class SortCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["object-sort"], Field(title="SortResourceName")] = (
        "object-sort"
    )
    attributes: SortCreateRequestRequest
    relationships: Annotated[
        SortCreateRequestRequestRelationships,
        Field(title="SortCreateRequestRequestRelationships"),
    ]


class SortCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: SortCreateRequestRequestData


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
