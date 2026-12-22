from __future__ import annotations
from typing import Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import ConfigDict, Field, RootModel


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


class CampaignEnum(RootModel[Literal["campaign"]]):
    root: Annotated[Literal["campaign"], Field(title="CampaignEnum")]


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class FlowEnum(RootModel[Literal["flow"]]):
    root: Annotated[Literal["flow"], Field(title="FlowEnum")]


class CampaignResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["campaign"], Field(title="CampaignEnum")] = "campaign"
    id: str


class FlowResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["flow"], Field(title="FlowEnum")] = "flow"
    id: str


class ListEnum(RootModel[Literal["list"]]):
    root: Annotated[Literal["list"], Field(title="ListEnum")]


class Links(KlaviyoModel):
    self: str


class PostTagGroupResponseAttributes(KlaviyoModel):
    name: Annotated[
        str, Field(description="The Tag Group name", examples=["My Tag Group"])
    ]
    exclusive: Annotated[
        bool,
        Field(
            description="If a tag group is non-exclusive, any given related resource (campaign, flow, etc.) can be linked to multiple tags from that tag group. If a tag group is exclusive, any given related resource can only be linked to one tag from that tag group."
        ),
    ]
    default: Annotated[
        bool,
        Field(
            description="Every company automatically has one Default Tag Group. The Default Tag Group cannot be deleted, and no other Default Tag Groups can be created. This value is true for the Default Tag Group and false for all other Tag Groups."
        ),
    ]


class PostTagResponseAttributes(KlaviyoModel):
    name: Annotated[str, Field(description="The Tag name", examples=["My Tag"])]


class ListResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["list"], Field(title="ListEnum")] = "list"
    id: str


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


class SegmentEnum(RootModel[Literal["segment"]]):
    root: Annotated[Literal["segment"], Field(title="SegmentEnum")]


class TagCampaignOp(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[CampaignResourceIdentifier]


class TagCreateQueryAttributes(PostTagResponseAttributes):
    pass


class TagEnum(RootModel[Literal["tag"]]):
    root: Annotated[Literal["tag"], Field(title="TagEnum")]


class TagFlowOp(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[FlowResourceIdentifier]


class TagGroupCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str, Field(description="The Tag Group name", examples=["My Tag Group"])
    ]
    exclusive: bool | None = False


class TagGroupEnum(RootModel[Literal["tag-group"]]):
    root: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")]


class TagGroupResponseAttributes(PostTagGroupResponseAttributes):
    pass


class TagResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")]
    id: str


class TagGroupResponseRelationshipsTags(KlaviyoModel):
    data: list[TagResponseResource | TagResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagGroupResponseRelationships(KlaviyoModel):
    tags: Annotated[
        TagGroupResponseRelationshipsTags | None,
        Field(title="TagGroupResponseRelationshipsTags"),
    ] = None


class TagGroupResponseResource(KlaviyoModel):
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")] = "tag-group"
    id: Annotated[
        str,
        Field(
            description="The Tag Group ID",
            examples=["zyxw9876-vu54-ts32-rq10-zyxwvu654321"],
        ),
    ]
    attributes: Annotated[
        TagGroupResponseAttributes, Field(title="TagGroupResponseAttributes")
    ]
    relationships: Annotated[
        TagGroupResponseRelationships | None,
        Field(title="TagGroupResponseRelationships"),
    ] = None
    links: Links


class TagGroupUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[
        str, Field(description="The Tag Group name", examples=["My Tag Group"])
    ]
    return_fields: list[str] | None = None


class TagGroupUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")] = "tag-group"
    id: Annotated[
        str | None,
        Field(
            description="The Tag Group ID",
            examples=["zyxw9876-vu54-ts32-rq10-zyxwvu654321"],
        ),
    ] = None
    attributes: Annotated[
        TagGroupUpdateQueryAttributes, Field(title="TagGroupUpdateQueryAttributes")
    ]


class TagListOp(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[ListResourceIdentifier]


class TagResponseAttributes(PostTagResponseAttributes):
    pass


class TagGroupResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")] = "tag-group"
    id: str


class TagResponseRelationshipsTagGroup(KlaviyoModel):
    data: Annotated[
        TagGroupResponseResource | TagGroupResourceIdentifier | None,
        Field(title="TagGroupResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsLists(KlaviyoModel):
    data: list[ListResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class SegmentResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["segment"], Field(title="SegmentEnum")] = "segment"
    id: str


class TagResponseRelationshipsSegments(KlaviyoModel):
    data: list[SegmentResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsCampaigns(KlaviyoModel):
    data: list[CampaignResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationshipsFlows(KlaviyoModel):
    data: list[FlowResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class TagResponseRelationships(KlaviyoModel):
    tag_group: Annotated[
        TagResponseRelationshipsTagGroup | None,
        Field(alias="tag-group", title="TagResponseRelationshipsTagGroup"),
    ] = None
    lists: Annotated[
        TagResponseRelationshipsLists | None,
        Field(title="TagResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        TagResponseRelationshipsSegments | None,
        Field(title="TagResponseRelationshipsSegments"),
    ] = None
    campaigns: Annotated[
        TagResponseRelationshipsCampaigns | None,
        Field(title="TagResponseRelationshipsCampaigns"),
    ] = None
    flows: Annotated[
        TagResponseRelationshipsFlows | None,
        Field(title="TagResponseRelationshipsFlows"),
    ] = None


class TagResponseResource(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    id: Annotated[
        str,
        Field(
            description="The Tag ID", examples=["abcd1234-ef56-gh78-ij90-abcdef123456"]
        ),
    ]
    attributes: Annotated[TagResponseAttributes, Field(title="TagResponseAttributes")]
    relationships: Annotated[
        TagResponseRelationships | None, Field(title="TagResponseRelationships")
    ] = None
    links: Links


class TagSegmentOp(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: list[SegmentResourceIdentifier]


class TagUpdateQueryAttributes(PostTagResponseAttributes):
    pass


class TagUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    id: Annotated[
        str | None,
        Field(
            description="The Tag ID", examples=["abcd1234-ef56-gh78-ij90-abcdef123456"]
        ),
    ] = None
    attributes: Annotated[
        TagUpdateQueryAttributes, Field(title="TagUpdateQueryAttributes")
    ]


class GetTagCampaignRelationshipsResponseCollection(KlaviyoModel):
    data: list[CampaignResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagFlowRelationshipsResponseCollection(KlaviyoModel):
    data: list[FlowResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagGroupRelationshipResponse(KlaviyoModel):
    data: Annotated[
        TagGroupResourceIdentifier, Field(title="TagGroupResourceIdentifier")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTagGroupResponse(KlaviyoModel):
    data: Annotated[TagGroupResponseResource, Field(title="GetTagGroupResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTagGroupResponseCollection(KlaviyoModel):
    data: list[TagGroupResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagGroupTagsRelationshipsResponseCollection(KlaviyoModel):
    data: list[TagResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagListRelationshipsResponseCollection(KlaviyoModel):
    data: list[ListResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetTagResponseCollection(KlaviyoModel):
    data: list[TagResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[TagGroupResponseResource] | None = None


class GetTagResponse(KlaviyoModel):
    data: TagResponseResource
    included: list[TagGroupResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetTagSegmentRelationshipsResponseCollection(KlaviyoModel):
    data: list[SegmentResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class PostTagGroupResponseRelationshipsTags(TagGroupResponseRelationshipsTags):
    pass


class PostTagGroupResponseRelationships(KlaviyoModel):
    tags: Annotated[
        PostTagGroupResponseRelationshipsTags | None,
        Field(title="PostTagGroupResponseRelationshipsTags"),
    ] = None


class PostTagGroupResponseData(KlaviyoModel):
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")] = "tag-group"
    id: Annotated[
        str,
        Field(
            description="The Tag Group ID",
            examples=["zyxw9876-vu54-ts32-rq10-zyxwvu654321"],
        ),
    ]
    attributes: Annotated[
        PostTagGroupResponseAttributes, Field(title="PostTagGroupResponseAttributes")
    ]
    relationships: Annotated[
        PostTagGroupResponseRelationships | None,
        Field(title="PostTagGroupResponseRelationships"),
    ] = None
    links: Links


class PostTagGroupResponse(KlaviyoModel):
    data: Annotated[PostTagGroupResponseData, Field(title="PostTagGroupResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostTagResponseRelationshipsTagGroup(TagResponseRelationshipsTagGroup):
    pass


class PostTagResponseRelationshipsLists(TagResponseRelationshipsLists):
    pass


class PostTagResponseRelationshipsSegments(TagResponseRelationshipsSegments):
    pass


class PostTagResponseRelationshipsCampaigns(TagResponseRelationshipsCampaigns):
    pass


class PostTagResponseRelationshipsFlows(TagResponseRelationshipsFlows):
    pass


class PostTagResponseRelationships(KlaviyoModel):
    tag_group: Annotated[
        PostTagResponseRelationshipsTagGroup | None,
        Field(alias="tag-group", title="PostTagResponseRelationshipsTagGroup"),
    ] = None
    lists: Annotated[
        PostTagResponseRelationshipsLists | None,
        Field(title="PostTagResponseRelationshipsLists"),
    ] = None
    segments: Annotated[
        PostTagResponseRelationshipsSegments | None,
        Field(title="PostTagResponseRelationshipsSegments"),
    ] = None
    campaigns: Annotated[
        PostTagResponseRelationshipsCampaigns | None,
        Field(title="PostTagResponseRelationshipsCampaigns"),
    ] = None
    flows: Annotated[
        PostTagResponseRelationshipsFlows | None,
        Field(title="PostTagResponseRelationshipsFlows"),
    ] = None


class PostTagResponseData(KlaviyoModel):
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    id: Annotated[
        str,
        Field(
            description="The Tag ID", examples=["abcd1234-ef56-gh78-ij90-abcdef123456"]
        ),
    ]
    attributes: Annotated[
        PostTagResponseAttributes, Field(title="PostTagResponseAttributes")
    ]
    relationships: Annotated[
        PostTagResponseRelationships | None, Field(title="PostTagResponseRelationships")
    ] = None
    links: Links


class PostTagResponse(KlaviyoModel):
    data: Annotated[PostTagResponseData, Field(title="PostTagResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class TagCreateQueryRelationshipsTagGroup(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[
        TagGroupResourceIdentifier, Field(title="TagGroupResourceIdentifier")
    ]


class TagCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    tag_group: Annotated[
        TagCreateQueryRelationshipsTagGroup | None,
        Field(alias="tag-group", title="TagCreateQueryRelationshipsTagGroup"),
    ] = None


class TagCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["tag"], Field(title="TagEnum")] = "tag"
    attributes: Annotated[
        TagCreateQueryAttributes, Field(title="TagCreateQueryAttributes")
    ]
    relationships: Annotated[
        TagCreateQueryRelationships | None, Field(title="TagCreateQueryRelationships")
    ] = None


class TagGroupCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["tag-group"], Field(title="TagGroupEnum")] = "tag-group"
    attributes: Annotated[
        TagGroupCreateQueryAttributes, Field(title="TagGroupCreateQueryAttributes")
    ]


class TagGroupUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TagGroupUpdateQueryResource


class TagUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TagUpdateQueryResource


class TagCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TagCreateQueryResource


class TagGroupCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: TagGroupCreateQueryResource
