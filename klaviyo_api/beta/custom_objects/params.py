# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class FeedProfileRecordSetRequestParam(TypedDict, total=False):
    profile_record_set: Required[str]
    mode: Required[Literal["include", "exclude"]]


class PropertyFilterRequestParam(TypedDict, total=False):
    property_type: Required[str]
    property_id: Required[int]
    operator: Required[str]
    value: str | int | float | bool | None


class PropertyFilterConditionRequestParam(TypedDict, total=False):
    type: Literal["property"]
    property_filters: Required[Sequence[PropertyFilterRequestParam]]
    object_type_relationship_ids: list[str] | tuple[str, ...] | None


class FilterConditionGroupRequestParam(TypedDict, total=False):
    conditions: Required[Sequence[PropertyFilterConditionRequestParam]]
    operator: Literal["AND", "OR"]


class RecipientParameterRequestParam(TypedDict, total=False):
    name: Required[str]
    property_id: Required[int]
    operator: Literal["equals"]
    default_value: str | int | float | bool | None


class InlineObjectFilterRequestParam(TypedDict, total=False):
    lid: Required[str]
    name: Required[str]
    description: str
    condition_groups: Sequence[FilterConditionGroupRequestParam] | None
    condition_groups_operator: Literal["AND", "OR"]
    recipient_parameters: Sequence[RecipientParameterRequestParam] | None


class InlineObjectFilterRequestDataParam(TypedDict, total=False):
    type: Literal["object-filter"]
    attributes: Required[InlineObjectFilterRequestParam]


class FeedCreateRequestRequestFilterParam(TypedDict, total=False):
    """Creates a new object filter along with this feed. Give it a `lid`, then set the `id` of the feed's `object-filter` relationship to that `lid`."""

    data: Required[InlineObjectFilterRequestDataParam]


class MetricSourceRequestParam(TypedDict, total=False):
    metric: Required[str]
    event_property_path: Required[str]


class NoDecayConfigRequestParam(TypedDict, total=False):
    type: Required[Literal["no_decay"]]
    lookback_window_days: Required[int]


class LinearDecayConfigRequestParam(TypedDict, total=False):
    type: Required[Literal["linear"]]
    lookback_window_days: Required[int]


class ExponentialDecayConfigRequestParam(TypedDict, total=False):
    type: Required[Literal["exponential"]]
    lookback_window_days: Required[int]
    decay_half_life_days: Required[float]


class InlineObjectScoringAlgorithmRequestParam(TypedDict, total=False):
    lid: Required[str]
    metric_sources: Required[Sequence[MetricSourceRequestParam]]
    aggregation: Required[Literal["count", "sum"]]
    decay_config: Required[
        NoDecayConfigRequestParam
        | LinearDecayConfigRequestParam
        | ExponentialDecayConfigRequestParam
    ]
    name: Required[str]
    description: str


class InlineObjectScoringAlgorithmRequestDataParam(TypedDict, total=False):
    type: Literal["object-scoring-algorithm"]
    attributes: Required[InlineObjectScoringAlgorithmRequestParam]


class FeedCreateRequestRequestScoringAlgorithmsParam(TypedDict, total=False):
    """Creates new object scoring algorithms along with this feed. Give each a `lid`, then use that `lid` as the `algorithm_id` of a stage in the new sort's `ranking_cascade`."""

    data: Required[Sequence[InlineObjectScoringAlgorithmRequestDataParam]]


class AlgorithmRankingRequestParam(TypedDict, total=False):
    type: Required[Literal["algorithm"]]
    algorithm_id: Required[str]
    sort_order: Required[Literal["ascending", "descending"]]


class PropertyRankingRequestParam(TypedDict, total=False):
    type: Required[Literal["property"]]
    property_id: Required[int]
    sort_order: Required[Literal["ascending", "descending"]]


class RandomRankingRequestParam(TypedDict, total=False):
    type: Required[Literal["random"]]


class UpdatedAtRankingRequestParam(TypedDict, total=False):
    type: Required[Literal["updated_at"]]


class CreatedAtRankingRequestParam(TypedDict, total=False):
    type: Required[Literal["created_at"]]


class InlineObjectSortRequestParam(TypedDict, total=False):
    lid: Required[str]
    ranking_cascade: Required[
        Sequence[
            AlgorithmRankingRequestParam
            | PropertyRankingRequestParam
            | RandomRankingRequestParam
            | UpdatedAtRankingRequestParam
            | CreatedAtRankingRequestParam
        ]
    ]
    name: Required[str]
    description: str


class InlineObjectSortRequestDataParam(TypedDict, total=False):
    type: Literal["object-sort"]
    attributes: Required[InlineObjectSortRequestParam]


class FeedCreateRequestRequestSortParam(TypedDict, total=False):
    """Creates a new object sort along with this feed. Give it a `lid`, then set the `id` of the feed's `object-sort` relationship to that `lid`. To use an existing sort instead, set that `id` to the sort's ID."""

    data: Required[InlineObjectSortRequestDataParam]


CreateObjectFeedAttributes = TypedDict(
    "CreateObjectFeedAttributes",
    {
        "name": "Required[str]",
        "description": "str",
        "profile_record_sets": "Sequence[FeedProfileRecordSetRequestParam] | None",
        "object-filter": "FeedCreateRequestRequestFilterParam | None",
        "object-scoring-algorithms": "FeedCreateRequestRequestScoringAlgorithmsParam | None",
        "object-sort": "FeedCreateRequestRequestSortParam | None",
    },
    total=False,
)


CreateObjectFeedRelationships = TypedDict(
    "CreateObjectFeedRelationships",
    {
        "object-type": "Required[str]",
        "object-sort": "Required[str]",
        "object-filter": "str",
    },
    total=False,
)


class CreateObjectFilterAttributes(TypedDict, total=False):
    name: Required[str]
    description: str
    condition_groups: Sequence[FilterConditionGroupRequestParam] | None
    condition_groups_operator: Literal["AND", "OR"]
    recipient_parameters: Sequence[RecipientParameterRequestParam] | None


CreateObjectFilterRelationships = TypedDict(
    "CreateObjectFilterRelationships", {"object-type": "Required[str]"}, total=False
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


class CreateObjectScoringAlgorithmAttributes(TypedDict, total=False):
    metric_sources: Required[Sequence[MetricSourceRequestParam]]
    aggregation: Required[Literal["count", "sum"]]
    decay_config: Required[
        NoDecayConfigRequestParam
        | LinearDecayConfigRequestParam
        | ExponentialDecayConfigRequestParam
    ]
    name: Required[str]
    description: str


CreateObjectScoringAlgorithmRelationships = TypedDict(
    "CreateObjectScoringAlgorithmRelationships",
    {"object-type": "Required[str]"},
    total=False,
)


class SortCreateRequestRequestScoringAlgorithmsParam(TypedDict, total=False):
    """Creates new object scoring algorithms along with this sort. Give each a `lid`, then use that `lid` as the `algorithm_id` of a stage in the `ranking_cascade`."""

    data: Required[Sequence[InlineObjectScoringAlgorithmRequestDataParam]]


CreateObjectSortAttributes = TypedDict(
    "CreateObjectSortAttributes",
    {
        "name": "Required[str]",
        "ranking_cascade": "Required[Sequence[AlgorithmRankingRequestParam | PropertyRankingRequestParam | RandomRankingRequestParam | UpdatedAtRankingRequestParam | CreatedAtRankingRequestParam]]",
        "description": "str",
        "object-scoring-algorithms": "SortCreateRequestRequestScoringAlgorithmsParam | None",
    },
    total=False,
)


CreateObjectSortRelationships = TypedDict(
    "CreateObjectSortRelationships", {"object-type": "Required[str]"}, total=False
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


class EventAggregateSourceRequestParam(TypedDict, total=False):
    type: Required[Literal["event_aggregate"]]
    metric: Required[str]
    event_property_path: Required[str]
    operator: Literal["eq", "gt", "lt", "gte", "lte", "ne"]
    aggregate_function: Literal["count", "sum", "max", "days_since_last"]
    aggregate_event_property: str | None
    window_days: Required[int]
    threshold_value: float | None
    threshold_property_id: int | None


class ObjectSourceRequestParam(TypedDict, total=False):
    type: Required[Literal["object"]]
    object_type_relationship_id: Required[str]
    list_property_id: Required[int]


class CreateProfileRecordSetAttributes(TypedDict, total=False):
    source: Required[EventAggregateSourceRequestParam | ObjectSourceRequestParam]
    name: Required[str]
    description: str


CreateProfileRecordSetRelationships = TypedDict(
    "CreateProfileRecordSetRelationships", {"object-type": "Required[str]"}, total=False
)


class UpdateObjectFeedAttributes(TypedDict, total=False):
    name: str | None
    description: str | None
    profile_record_sets: Sequence[FeedProfileRecordSetRequestParam] | None


UpdateObjectFeedRelationships = TypedDict(
    "UpdateObjectFeedRelationships",
    {"object-filter": "str", "object-sort": "str"},
    total=False,
)


class UpdateObjectFilterAttributes(TypedDict, total=False):
    name: str | None
    description: str | None
    condition_groups: Sequence[FilterConditionGroupRequestParam] | None
    condition_groups_operator: Literal["AND", "OR"] | None
    recipient_parameters: Sequence[RecipientParameterRequestParam] | None


class ObjectSchemaConfigurationSubObjectParam(TypedDict, total=False):
    searchable_property_ids: Required[Sequence[int]]
    primary_image_url_property_id: int | None
    thumbnail_image_url_property_id: int | None
    record_explorer_display_property_ids: Required[Sequence[int]]
    title_property_id: Required[int]


class UpdateObjectSchemaAttributes(TypedDict, total=False):
    title: str | None
    properties: Sequence[APISchemaPropertyParam] | None
    description: str | None
    status: Literal["active", "draft"] | None
    required: list[str] | tuple[str, ...] | None
    configuration: ObjectSchemaConfigurationSubObjectParam | None


class UpdateObjectScoringAlgorithmAttributes(TypedDict, total=False):
    name: str | None
    description: str | None
    metric_sources: Sequence[MetricSourceRequestParam] | None
    aggregation: Literal["count", "sum"] | None
    decay_config: (
        NoDecayConfigRequestParam
        | LinearDecayConfigRequestParam
        | ExponentialDecayConfigRequestParam
        | None
    )


class UpdateObjectSortAttributes(TypedDict, total=False):
    name: str | None
    description: str | None
    ranking_cascade: (
        Sequence[
            AlgorithmRankingRequestParam
            | PropertyRankingRequestParam
            | RandomRankingRequestParam
            | UpdatedAtRankingRequestParam
            | CreatedAtRankingRequestParam
        ]
        | None
    )


class UpdateProfileRecordSetAttributes(TypedDict, total=False):
    name: str | None
    description: str | None
    source: EventAggregateSourceRequestParam | ObjectSourceRequestParam | None


class UpdateSourceMappingAttributes(TypedDict, total=False):
    property_mappings: (
        Sequence[ConstantPropertyMappingParam | SimplePropertyMappingParam] | None
    )
    relationship_mappings: Sequence[SimpleRelationshipMappingParam] | None
