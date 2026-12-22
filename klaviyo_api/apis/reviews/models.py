from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, KnownKinds, UnknownVariant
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


class CatalogItemEnum(RootModel[Literal["catalog-item"]]):
    root: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")]


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class EventEnum(RootModel[Literal["event"]]):
    root: Annotated[Literal["event"], Field(title="EventEnum")]


class EventResponseAttributes(KlaviyoModel):
    timestamp: Annotated[
        int | None, Field(description="Event timestamp in seconds")
    ] = None
    event_properties: Annotated[
        dict[str, Any] | None,
        Field(
            description="Event properties, can include identifiers and extra properties",
            title="EventResponseEventProperties",
        ),
    ] = None
    datetime: Annotated[
        AwareDatetime | None,
        Field(
            description="Event timestamp in ISO8601 format (YYYY-MM-DDTHH:MM:SS+hh:mm)",
            examples=["2022-11-08T01:23:45+00:00"],
        ),
    ] = None
    uuid: Annotated[
        str | None,
        Field(
            description="A unique identifier for the event, this can be used as a cursor in pagination"
        ),
    ] = None


class AttributionResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["attribution"], Field(title="AttributionEnum")]
    id: str


class Links(KlaviyoModel):
    self: str


class PatchReviewResponseDTODataReviewType(OpenStrEnum):
    """
    The type of this review — either a review, question, or rating
    """

    question = "question"
    rating = "rating"
    review = "review"
    store = "store"


class EventResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["event"], Field(title="EventEnum")]
    id: str


class CatalogItemResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["catalog-item"], Field(title="CatalogItemEnum")]
    id: str


class RejectReasonFake(KlaviyoModel):
    reason: Annotated[
        Literal["fake"],
        Field(
            description="rejected due to fake content", title="RejectReasonFakeReason"
        ),
    ]


class RejectReasonMisleading(KlaviyoModel):
    reason: Annotated[
        Literal["false_or_misleading"],
        Field(
            description="rejected due to false or misleading content",
            title="RejectReasonMisleadingReason",
        ),
    ]


class RejectReasonOther(KlaviyoModel):
    reason: Annotated[
        Literal["other"],
        Field(description="reject reason is other", title="RejectReasonOtherReason"),
    ]
    status_explanation: Annotated[
        str | None,
        Field(
            description="If review reject reason is other, we can provide further explanation",
            examples=[
                "This review is just really poorly detailed and there is another with the same content"
            ],
        ),
    ] = None


class RejectReasonPrivateInformation(KlaviyoModel):
    reason: Annotated[
        Literal["private_information"],
        Field(
            description="rejected due to private information",
            title="RejectReasonPrivateInformationReason",
        ),
    ]


class RejectReasonProfanity(KlaviyoModel):
    reason: Annotated[
        Literal["profanity_or_inappropriate"],
        Field(
            description="rejected due to profanity or inappropriate content",
            title="RejectReasonProfanityReason",
        ),
    ]


class RejectReasonUnrelated(KlaviyoModel):
    reason: Annotated[
        Literal["unrelated"],
        Field(
            description="rejected due to unrelated content",
            title="RejectReasonUnrelatedReason",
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


class ReviewProductDTO(KlaviyoModel):
    url: Annotated[
        str,
        Field(
            description="The URL of the product",
            examples=["https://example.com/product/123"],
        ),
    ]
    name: Annotated[str, Field(description="The name of the product")]
    image_url: Annotated[
        str | None,
        Field(
            description="The URL of the product image",
            examples=["https://example.com/image.jpg"],
        ),
    ] = None
    external_id: Annotated[
        str | None,
        Field(description="The external ID of the product", examples=["123456789"]),
    ] = None


class ReviewPublicReply(KlaviyoModel):
    content: Annotated[
        str,
        Field(
            description="The content of the public reply",
            examples=["Thanks for the review!"],
        ),
    ]
    author: Annotated[
        str, Field(description="The author of the public reply", examples=["Company X"])
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this public reply was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]


class ReviewResponseDTOObjectRelationshipsEvents(KlaviyoModel):
    data: list[EventResponseResource | EventResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class ReviewResponseDTOObjectRelationshipsItem(KlaviyoModel):
    data: Annotated[
        CatalogItemResourceIdentifier | None,
        Field(title="CatalogItemResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ReviewResponseDTOObjectRelationships(KlaviyoModel):
    events: Annotated[
        ReviewResponseDTOObjectRelationshipsEvents | None,
        Field(title="ReviewResponseDTOObjectRelationshipsEvents"),
    ] = None
    item: Annotated[
        ReviewResponseDTOObjectRelationshipsItem | None,
        Field(title="ReviewResponseDTOObjectRelationshipsItem"),
    ] = None


class ReviewStatusFeatured(KlaviyoModel):
    value: Annotated[
        Literal["featured"],
        Field(description="Featured review status", title="ReviewStatusFeaturedValue"),
    ]


class ReviewStatusPending(KlaviyoModel):
    value: Annotated[
        Literal["pending"],
        Field(description="Pending review status", title="ReviewStatusPendingValue"),
    ]


class ReviewStatusPublished(KlaviyoModel):
    value: Annotated[
        Literal["published"],
        Field(
            description="Published review status", title="ReviewStatusPublishedValue"
        ),
    ]


class ReviewStatusRejected(KlaviyoModel):
    value: Annotated[
        Literal["rejected"],
        Field(description="Rejected review status", title="ReviewStatusRejectedValue"),
    ]
    rejection_reason: Annotated[
        RejectReasonOther
        | RejectReasonFake
        | RejectReasonMisleading
        | RejectReasonPrivateInformation
        | RejectReasonProfanity
        | RejectReasonUnrelated
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "reason",
                "fake",
                "false_or_misleading",
                "other",
                "private_information",
                "profanity_or_inappropriate",
                "unrelated",
            ),
        ],
        Field(description="The updated status intended for the review with this ID"),
    ]


class ReviewStatusUnpublished(KlaviyoModel):
    value: Annotated[
        Literal["unpublished"],
        Field(
            description="Unpublished review status",
            title="ReviewStatusUnpublishedValue",
        ),
    ]


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")]
    id: str


class EventResponseRelationshipsProfile(KlaviyoModel):
    data: Annotated[
        ProfileResourceIdentifier | None, Field(title="ProfileResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class MetricResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["metric"], Field(title="MetricEnum")]
    id: str


class EventResponseRelationshipsMetric(KlaviyoModel):
    data: Annotated[
        MetricResourceIdentifier | None, Field(title="MetricResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class EventResponseRelationshipsAttributions(KlaviyoModel):
    data: list[AttributionResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class EventResponseRelationships(KlaviyoModel):
    profile: Annotated[
        EventResponseRelationshipsProfile | None,
        Field(title="EventResponseRelationshipsProfile"),
    ] = None
    metric: Annotated[
        EventResponseRelationshipsMetric | None,
        Field(title="EventResponseRelationshipsMetric"),
    ] = None
    attributions: Annotated[
        EventResponseRelationshipsAttributions | None,
        Field(title="EventResponseRelationshipsAttributions"),
    ] = None


class EventResponseResource(KlaviyoModel):
    type: Annotated[Literal["event"], Field(title="EventEnum")] = "event"
    id: Annotated[str, Field(description="The Event ID")]
    attributes: Annotated[
        EventResponseAttributes, Field(title="EventResponseAttributes")
    ]
    relationships: Annotated[
        EventResponseRelationships | None, Field(title="EventResponseRelationships")
    ] = None
    links: Links


class PatchReviewResponseDTODataAttributes(KlaviyoModel):
    email: Annotated[
        str | None,
        Field(
            description="The email of the author of this review",
            examples=["john@doe.com"],
        ),
    ] = None
    status: Annotated[
        ReviewStatusRejected
        | ReviewStatusFeatured
        | ReviewStatusPublished
        | ReviewStatusUnpublished
        | ReviewStatusPending
        | None
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "value", "featured", "pending", "published", "rejected", "unpublished"
            ),
        ],
        Field(description="The status of this review"),
    ] = None
    verified: Annotated[
        bool,
        Field(
            description="The verification status of this review (aka whether or not we have confirmation that the customer bought the product)",
            examples=[True],
        ),
    ]
    review_type: Annotated[
        PatchReviewResponseDTODataReviewType,
        Field(
            description="The type of this review — either a review, question, or rating",
            examples=["review"],
            title="PatchReviewResponseDTODataReviewType",
        ),
    ]
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this review was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this review was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    images: Annotated[
        list[str],
        Field(
            description="The list of images submitted with this review (represented as a list of urls). If there are no images, this field will be an empty list.",
            examples=[
                ["https://example.com/image1.jpg", "https://example.com/image2.jpg"]
            ],
        ),
    ]
    product: Annotated[
        ReviewProductDTO | None,
        Field(description="The product associated with this review"),
    ] = None
    rating: Annotated[
        int | None,
        Field(
            description='The rating of this review on a scale from 1-5. If the review type is "question", this field will be null.',
            examples=[2],
        ),
    ] = None
    author: Annotated[
        str | None, Field(description="The author of this review", examples=["John D"])
    ] = None
    content: Annotated[
        str | None,
        Field(
            description="The content of this review",
            examples=["Great product! I love the smell. I will be buying again."],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of this review",
            examples=["Smells great, would recommend"],
        ),
    ] = None
    smart_quote: Annotated[
        str | None,
        Field(
            description="A quote from this review that summarizes the content",
            examples=["I love the smell"],
        ),
    ] = None
    public_reply: Annotated[
        ReviewPublicReply | None,
        Field(description="The public reply to this review (if one exists)"),
    ] = None


class PatchReviewResponseDTODataRelationshipsEvents(
    ReviewResponseDTOObjectRelationshipsEvents
):
    pass


class PatchReviewResponseDTODataRelationshipsItem(
    ReviewResponseDTOObjectRelationshipsItem
):
    pass


class PatchReviewResponseDTODataRelationships(KlaviyoModel):
    events: Annotated[
        PatchReviewResponseDTODataRelationshipsEvents | None,
        Field(title="PatchReviewResponseDTODataRelationshipsEvents"),
    ] = None
    item: Annotated[
        PatchReviewResponseDTODataRelationshipsItem | None,
        Field(title="PatchReviewResponseDTODataRelationshipsItem"),
    ] = None


class PatchReviewResponseDTOData(KlaviyoModel):
    type: Annotated[Literal["review"], Field(title="ReviewEnum")] = "review"
    id: Annotated[
        str,
        Field(
            description="The ID of the review",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        PatchReviewResponseDTODataAttributes,
        Field(title="PatchReviewResponseDTODataAttributes"),
    ]
    relationships: Annotated[
        PatchReviewResponseDTODataRelationships | None,
        Field(title="PatchReviewResponseDTODataRelationships"),
    ] = None
    links: Links


class PatchReviewResponseDTO(KlaviyoModel):
    data: Annotated[
        PatchReviewResponseDTOData, Field(title="PatchReviewResponseDTOData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class ReviewPatchQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    status: Annotated[
        ReviewStatusRejected
        | ReviewStatusFeatured
        | ReviewStatusPublished
        | ReviewStatusUnpublished
        | ReviewStatusPending
        | None,
        Field(description="The updated status intended for the review with this ID"),
    ] = None


class ReviewPatchQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["review"], Field(title="ReviewEnum")] = "review"
    id: Annotated[
        str | None, Field(description="The id of the review (review ID).")
    ] = None
    attributes: Annotated[
        ReviewPatchQueryAttributes, Field(title="ReviewPatchQueryAttributes")
    ]


class ReviewResponseDTOObjectAttributes(KlaviyoModel):
    email: Annotated[
        str | None,
        Field(
            description="The email of the author of this review",
            examples=["john@doe.com"],
        ),
    ] = None
    status: Annotated[
        ReviewStatusRejected
        | ReviewStatusFeatured
        | ReviewStatusPublished
        | ReviewStatusUnpublished
        | ReviewStatusPending
        | None
        | Annotated[
            UnknownVariant,
            KnownKinds(
                "value", "featured", "pending", "published", "rejected", "unpublished"
            ),
        ],
        Field(description="The status of this review"),
    ] = None
    verified: Annotated[
        bool,
        Field(
            description="The verification status of this review (aka whether or not we have confirmation that the customer bought the product)",
            examples=[True],
        ),
    ]
    review_type: Annotated[
        PatchReviewResponseDTODataReviewType,
        Field(
            description="The type of this review — either a review, question, or rating",
            examples=["review"],
            title="ReviewResponseDTOObjectReviewType",
        ),
    ]
    created: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this review was created",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    updated: Annotated[
        AwareDatetime,
        Field(
            description="The datetime when this review was updated",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    images: Annotated[
        list[str],
        Field(
            description="The list of images submitted with this review (represented as a list of urls). If there are no images, this field will be an empty list.",
            examples=[
                ["https://example.com/image1.jpg", "https://example.com/image2.jpg"]
            ],
        ),
    ]
    product: Annotated[
        ReviewProductDTO | None,
        Field(description="The product associated with this review"),
    ] = None
    rating: Annotated[
        int | None,
        Field(
            description='The rating of this review on a scale from 1-5. If the review type is "question", this field will be null.',
            examples=[2],
        ),
    ] = None
    author: Annotated[
        str | None, Field(description="The author of this review", examples=["John D"])
    ] = None
    content: Annotated[
        str | None,
        Field(
            description="The content of this review",
            examples=["Great product! I love the smell. I will be buying again."],
        ),
    ] = None
    title: Annotated[
        str | None,
        Field(
            description="The title of this review",
            examples=["Smells great, would recommend"],
        ),
    ] = None
    smart_quote: Annotated[
        str | None,
        Field(
            description="A quote from this review that summarizes the content",
            examples=["I love the smell"],
        ),
    ] = None
    public_reply: Annotated[
        ReviewPublicReply | None,
        Field(description="The public reply to this review (if one exists)"),
    ] = None


class ReviewResponseDTOObjectResource(KlaviyoModel):
    type: Annotated[Literal["review"], Field(title="ReviewEnum")] = "review"
    id: Annotated[
        str,
        Field(
            description="The ID of the review",
            examples=["925e385b52fb405715f3616c337cc65c"],
        ),
    ]
    attributes: Annotated[
        ReviewResponseDTOObjectAttributes,
        Field(title="ReviewResponseDTOObjectAttributes"),
    ]
    relationships: Annotated[
        ReviewResponseDTOObjectRelationships | None,
        Field(title="ReviewResponseDTOObjectRelationships"),
    ] = None
    links: Links


class GetReviewResponseDTOCollection(KlaviyoModel):
    data: list[ReviewResponseDTOObjectResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[EventResponseResource] | None = None


class GetReviewResponseDTO(KlaviyoModel):
    data: ReviewResponseDTOObjectResource
    included: list[EventResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class ReviewPatchQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ReviewPatchQueryResource
