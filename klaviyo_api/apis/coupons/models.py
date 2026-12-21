from __future__ import annotations
from enum import Enum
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


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class CouponAssignerConfigurationUsed(OpenStrEnum):
    """
    Controls when a new coupon code is issued relative to the customer's existing code being used.
    """

    always_assign = "ALWAYS_ASSIGN"
    assign_if_expired = "ASSIGN_IF_EXPIRED"
    never_assign = "NEVER_ASSIGN"


class CouponAssignerConfigurationUnusedExpired(OpenStrEnum):
    """
    Controls when a new coupon code is issued relative to the customer's existing, unused code expiring.
    """

    always_assign = "ALWAYS_ASSIGN"
    never_assign = "NEVER_ASSIGN"


class CouponAssignerConfiguration(KlaviyoModel):
    used: Annotated[
        CouponAssignerConfigurationUsed,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing code being used.",
            examples=["ALWAYS_ASSIGN"],
            title="CouponAssignerConfigurationUsed",
        ),
    ]
    unused_expired: Annotated[
        CouponAssignerConfigurationUnusedExpired,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing, unused code expiring.",
            examples=["ALWAYS_ASSIGN"],
            title="CouponAssignerConfigurationUnusedExpired",
        ),
    ]


class CouponCodeCreateJobResponseStatus(OpenStrEnum):
    """
    Status of the asynchronous job.
    """

    cancelled = "cancelled"
    complete = "complete"
    processing = "processing"
    queued = "queued"


class CouponCodeCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    unique_code: Annotated[
        str,
        Field(
            description="This is a unique string that will be or is assigned to each customer/profile and is associated with a coupon.",
            examples=["ASD325FHK324UJDOI2M3JNES99"],
        ),
    ]
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this coupon code will expire. If not specified or set to null, it will be automatically set to 1 year.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CouponCodeEnum(RootModel[Literal["coupon-code"]]):
    root: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")]


class CouponCodeResponseStatus(OpenStrEnum):
    """
    The current status of the coupon code.
    """

    assigned_to_profile = "ASSIGNED_TO_PROFILE"
    deleting = "DELETING"
    processing = "PROCESSING"
    unassigned = "UNASSIGNED"
    used = "USED"
    version_not_active = "VERSION_NOT_ACTIVE"


class CouponCodeResponseAttributes(KlaviyoModel):
    unique_code: Annotated[
        str | None,
        Field(
            description="This is a unique string that will be or is assigned to each customer/profile and is associated with a coupon.",
            examples=["ASD325FHK324UJDOI2M3JNES99"],
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this coupon code will expire. If not specified or set to null, it will be automatically set to 1 year.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    status: Annotated[
        CouponCodeResponseStatus | None,
        Field(
            description="The current status of the coupon code.",
            examples=["UNASSIGNED"],
            title="CouponCodeResponseStatus",
        ),
    ] = None


class CouponCodeUpdateQueryStatus(StrEnum):
    """
    The API status of our coupon codes.
    """

    assigned_to_profile = "ASSIGNED_TO_PROFILE"
    deleting = "DELETING"
    processing = "PROCESSING"
    unassigned = "UNASSIGNED"
    used = "USED"
    version_not_active = "VERSION_NOT_ACTIVE"


class CouponCodeUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    status: Annotated[
        CouponCodeUpdateQueryStatus | None,
        Field(
            description="The API status of our coupon codes.",
            title="CouponCodeUpdateQueryStatus",
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this coupon code will expire. If not specified or set to null, it will be automatically set to 1 year.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None


class CouponCodeUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")] = (
        "coupon-code"
    )
    id: Annotated[
        str | None,
        Field(
            description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with.",
            examples=["10OFF-ASD325FHK324UJDOI2M3JNES99"],
        ),
    ] = None
    attributes: Annotated[
        CouponCodeUpdateQueryAttributes, Field(title="CouponCodeUpdateQueryAttributes")
    ]


class CouponCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    external_id: Annotated[
        str,
        Field(
            description="This is the id that is stored in an integration such as Shopify or Magento.",
            examples=["10OFF"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="A description of the coupon.",
            examples=["10% off for purchases over $50"],
        ),
    ] = None
    monitor_configuration: Annotated[
        dict[str, Any] | None,
        Field(
            description="The monitor configuration for the coupon.",
            examples=[{"low_balance_threshold": 500}],
            title="CouponCreateQueryMonitorConfiguration",
        ),
    ] = None
    assigner_configuration: Annotated[
        CouponAssignerConfiguration | None,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing code's used/expired state."
        ),
    ] = None


class CouponEnum(RootModel[Literal["coupon"]]):
    root: Annotated[Literal["coupon"], Field(title="CouponEnum")]


class CouponResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str,
        Field(
            description="This is the id that is stored in an integration such as Shopify or Magento.",
            examples=["10OFF"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="A description of the coupon.",
            examples=["10% off for purchases over $50"],
        ),
    ] = None
    monitor_configuration: Annotated[
        dict[str, Any] | None,
        Field(
            description="The monitor configuration for the coupon.",
            examples=[{"low_balance_threshold": 500}],
            title="CouponResponseMonitorConfiguration",
        ),
    ] = None
    assigner_configuration: Annotated[
        CouponAssignerConfiguration | None,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing code's used/expired state."
        ),
    ] = None


class CouponUpdateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    description: Annotated[
        str | None,
        Field(
            description="A description of the coupon.",
            examples=["10% off for purchases over $50"],
        ),
    ] = None
    monitor_configuration: Annotated[
        dict[str, Any] | None,
        Field(
            description="The monitor configuration for the coupon.",
            examples=[{"low_balance_threshold": 500}],
            title="CouponUpdateQueryMonitorConfiguration",
        ),
    ] = None
    assigner_configuration: Annotated[
        CouponAssignerConfiguration | None,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing code's used/expired state."
        ),
    ] = None


class CouponUpdateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["coupon"], Field(title="CouponEnum")] = "coupon"
    id: Annotated[
        str | None,
        Field(
            description="The internal id of a Coupon is equivalent to its external id stored within an integration.",
            examples=["10OFF"],
        ),
    ] = None
    attributes: Annotated[
        CouponUpdateQueryAttributes, Field(title="CouponUpdateQueryAttributes")
    ]


class ErrorSource(KlaviyoModel):
    pointer: Annotated[
        str | None,
        Field(
            description="A pointer to the source of the error in the request payload.",
            examples=["/data"],
        ),
    ] = "/data"


class CouponResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["coupon"], Field(title="CouponEnum")] = "coupon"
    id: str


class CouponCodeResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")]
    id: str


class Links(KlaviyoModel):
    self: str


class PatchCouponCodeResponseAttributes(KlaviyoModel):
    unique_code: Annotated[
        str | None,
        Field(
            description="This is a unique string that will be or is assigned to each customer/profile and is associated with a coupon.",
            examples=["ASD325FHK324UJDOI2M3JNES99"],
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this coupon code will expire. If not specified or set to null, it will be automatically set to 1 year.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    status: Annotated[
        CouponCodeResponseStatus | None,
        Field(
            description="The current status of the coupon code.",
            examples=["UNASSIGNED"],
            title="PatchCouponCodeResponseStatus",
        ),
    ] = None


class PatchCouponResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str,
        Field(
            description="This is the id that is stored in an integration such as Shopify or Magento.",
            examples=["10OFF"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="A description of the coupon.",
            examples=["10% off for purchases over $50"],
        ),
    ] = None
    monitor_configuration: Annotated[
        dict[str, Any] | None,
        Field(
            description="The monitor configuration for the coupon.",
            examples=[{"low_balance_threshold": 500}],
            title="PatchCouponResponseMonitorConfiguration",
        ),
    ] = None
    assigner_configuration: Annotated[
        CouponAssignerConfiguration | None,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing code's used/expired state."
        ),
    ] = None


class PatchCouponResponseData(KlaviyoModel):
    type: Annotated[Literal["coupon"], Field(title="CouponEnum")] = "coupon"
    id: Annotated[
        str,
        Field(
            description="The internal id of a Coupon is equivalent to its external id stored within an integration.",
            examples=["10OFF"],
        ),
    ]
    attributes: Annotated[
        PatchCouponResponseAttributes, Field(title="PatchCouponResponseAttributes")
    ]
    links: Links


class PostCouponCodeResponseAttributes(KlaviyoModel):
    unique_code: Annotated[
        str | None,
        Field(
            description="This is a unique string that will be or is assigned to each customer/profile and is associated with a coupon.",
            examples=["ASD325FHK324UJDOI2M3JNES99"],
        ),
    ] = None
    expires_at: Annotated[
        AwareDatetime | None,
        Field(
            description="The datetime when this coupon code will expire. If not specified or set to null, it will be automatically set to 1 year.",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ] = None
    status: Annotated[
        CouponCodeResponseStatus | None,
        Field(
            description="The current status of the coupon code.",
            examples=["UNASSIGNED"],
            title="PostCouponCodeResponseStatus",
        ),
    ] = None


class PostCouponResponseAttributes(KlaviyoModel):
    external_id: Annotated[
        str,
        Field(
            description="This is the id that is stored in an integration such as Shopify or Magento.",
            examples=["10OFF"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="A description of the coupon.",
            examples=["10% off for purchases over $50"],
        ),
    ] = None
    monitor_configuration: Annotated[
        dict[str, Any] | None,
        Field(
            description="The monitor configuration for the coupon.",
            examples=[{"low_balance_threshold": 500}],
            title="PostCouponResponseMonitorConfiguration",
        ),
    ] = None
    assigner_configuration: Annotated[
        CouponAssignerConfiguration | None,
        Field(
            description="Controls when a new coupon code is issued relative to the customer's existing code's used/expired state."
        ),
    ] = None


class PostCouponResponseData(KlaviyoModel):
    type: Annotated[Literal["coupon"], Field(title="CouponEnum")] = "coupon"
    id: Annotated[
        str,
        Field(
            description="The internal id of a Coupon is equivalent to its external id stored within an integration.",
            examples=["10OFF"],
        ),
    ]
    attributes: Annotated[
        PostCouponResponseAttributes, Field(title="PostCouponResponseAttributes")
    ]
    links: Links


class ProfileEnum(RootModel[Literal["profile"]]):
    root: Annotated[Literal["profile"], Field(title="ProfileEnum")]


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class ResponseMeta(KlaviyoModel):
    """
    Response-level metadata
    """

    agent_hints: AgentHints | None = None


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


class CouponCodeCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CouponCodeCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="CouponCodeCreateJobResponseStatus",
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


class CouponCodeCreateJobResponseRelationshipsCouponCodes(KlaviyoModel):
    data: list[CouponCodeResponseResource | CouponCodeResourceIdentifier] | None = None
    links: RelationshipLinks | None = None


class CouponCodeCreateJobResponseRelationships(KlaviyoModel):
    coupon_codes: Annotated[
        CouponCodeCreateJobResponseRelationshipsCouponCodes | None,
        Field(
            alias="coupon-codes",
            title="CouponCodeCreateJobResponseRelationshipsCouponCodes",
        ),
    ] = None


class CouponCodeCreateJobResponseResource(KlaviyoModel):
    type: Annotated[
        Literal["coupon-code-bulk-create-job"],
        Field(title="CouponCodeBulkCreateJobEnum"),
    ] = "coupon-code-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        CouponCodeCreateJobResponseAttributes,
        Field(title="CouponCodeCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        CouponCodeCreateJobResponseRelationships | None,
        Field(title="CouponCodeCreateJobResponseRelationships"),
    ] = None
    links: Links


class CouponCodeCreateQueryRelationshipsCoupon(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: Annotated[CouponResourceIdentifier, Field(title="CouponResourceIdentifier")]


class CouponCodeCreateQueryRelationships(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    coupon: Annotated[
        CouponCodeCreateQueryRelationshipsCoupon,
        Field(title="CouponCodeCreateQueryRelationshipsCoupon"),
    ]


class CouponCodeCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")] = (
        "coupon-code"
    )
    attributes: Annotated[
        CouponCodeCreateQueryAttributes, Field(title="CouponCodeCreateQueryAttributes")
    ]
    relationships: Annotated[
        CouponCodeCreateQueryRelationships,
        Field(title="CouponCodeCreateQueryRelationships"),
    ]


class CouponCodeResponseRelationshipsCoupon(KlaviyoModel):
    data: Annotated[
        CouponResponseResource | CouponResourceIdentifier | None,
        Field(title="CouponResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ProfileResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["profile"], Field(title="ProfileEnum")]
    id: str


class CouponCodeResponseRelationshipsProfile(KlaviyoModel):
    data: Annotated[
        ProfileResourceIdentifier | None, Field(title="ProfileResourceIdentifier")
    ] = None
    links: RelationshipLinks | None = None


class CouponCodeResponseRelationships(KlaviyoModel):
    coupon: Annotated[
        CouponCodeResponseRelationshipsCoupon | None,
        Field(title="CouponCodeResponseRelationshipsCoupon"),
    ] = None
    profile: Annotated[
        CouponCodeResponseRelationshipsProfile | None,
        Field(title="CouponCodeResponseRelationshipsProfile"),
    ] = None


class CouponCodeResponseResource(KlaviyoModel):
    type: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")] = (
        "coupon-code"
    )
    id: Annotated[
        str,
        Field(
            description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with.",
            examples=["10OFF-ASD325FHK324UJDOI2M3JNES99"],
        ),
    ]
    attributes: Annotated[
        CouponCodeResponseAttributes, Field(title="CouponCodeResponseAttributes")
    ]
    relationships: Annotated[
        CouponCodeResponseRelationships | None,
        Field(title="CouponCodeResponseRelationships"),
    ] = None
    links: Links


class CouponCodeUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CouponCodeUpdateQueryResource


class CouponCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["coupon"], Field(title="CouponEnum")] = "coupon"
    attributes: Annotated[
        CouponCreateQueryAttributes, Field(title="CouponCreateQueryAttributes")
    ]


class CouponResponseResource(KlaviyoModel):
    type: Annotated[Literal["coupon"], Field(title="CouponEnum")] = "coupon"
    id: Annotated[
        str,
        Field(
            description="The internal id of a Coupon is equivalent to its external id stored within an integration.",
            examples=["10OFF"],
        ),
    ]
    attributes: Annotated[
        CouponResponseAttributes, Field(title="CouponResponseAttributes")
    ]
    links: Links


class CouponUpdateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CouponUpdateQueryResource


class GetCouponCodeCouponRelationshipResponse(KlaviyoModel):
    data: Annotated[CouponResourceIdentifier, Field(title="CouponResourceIdentifier")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCouponCodeCreateJobResponseCollection(KlaviyoModel):
    data: list[CouponCodeCreateJobResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCouponCodeCreateJobResponse(KlaviyoModel):
    data: CouponCodeCreateJobResponseResource
    included: list[CouponCodeResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCouponCodeResponseCollection(KlaviyoModel):
    data: list[CouponCodeResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None
    included: list[CouponResponseResource] | None = None


class GetCouponCodeResponse(KlaviyoModel):
    data: CouponCodeResponseResource
    included: list[CouponResponseResource] | None = None
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCouponCodesRelationshipsResponseCollection(KlaviyoModel):
    data: list[CouponCodeResourceIdentifier]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class GetCouponResponse(KlaviyoModel):
    data: Annotated[CouponResponseResource, Field(title="GetCouponResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class GetCouponResponseCollection(KlaviyoModel):
    data: list[CouponResponseResource]
    links: CollectionLinks | None = None
    meta: ResponseMeta | None = None


class PatchCouponCodeResponseRelationshipsCoupon(CouponCodeResponseRelationshipsCoupon):
    pass


class PatchCouponCodeResponseRelationshipsProfile(
    CouponCodeResponseRelationshipsProfile
):
    pass


class PatchCouponCodeResponseRelationships(KlaviyoModel):
    coupon: Annotated[
        PatchCouponCodeResponseRelationshipsCoupon | None,
        Field(title="PatchCouponCodeResponseRelationshipsCoupon"),
    ] = None
    profile: Annotated[
        PatchCouponCodeResponseRelationshipsProfile | None,
        Field(title="PatchCouponCodeResponseRelationshipsProfile"),
    ] = None


class PatchCouponCodeResponseData(KlaviyoModel):
    type: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")] = (
        "coupon-code"
    )
    id: Annotated[
        str,
        Field(
            description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with.",
            examples=["10OFF-ASD325FHK324UJDOI2M3JNES99"],
        ),
    ]
    attributes: Annotated[
        PatchCouponCodeResponseAttributes,
        Field(title="PatchCouponCodeResponseAttributes"),
    ]
    relationships: Annotated[
        PatchCouponCodeResponseRelationships | None,
        Field(title="PatchCouponCodeResponseRelationships"),
    ] = None
    links: Links


class PatchCouponCodeResponse(KlaviyoModel):
    data: Annotated[
        PatchCouponCodeResponseData, Field(title="PatchCouponCodeResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PatchCouponResponse(KlaviyoModel):
    data: Annotated[PatchCouponResponseData, Field(title="PatchCouponResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCouponCodeCreateJobResponseAttributes(KlaviyoModel):
    status: Annotated[
        CouponCodeCreateJobResponseStatus,
        Field(
            description="Status of the asynchronous job.",
            examples=["processing"],
            title="PostCouponCodeCreateJobResponseStatus",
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


class PostCouponCodeCreateJobResponseRelationshipsCouponCodes(
    CouponCodeCreateJobResponseRelationshipsCouponCodes
):
    pass


class PostCouponCodeCreateJobResponseRelationships(KlaviyoModel):
    coupon_codes: Annotated[
        PostCouponCodeCreateJobResponseRelationshipsCouponCodes | None,
        Field(
            alias="coupon-codes",
            title="PostCouponCodeCreateJobResponseRelationshipsCouponCodes",
        ),
    ] = None


class PostCouponCodeCreateJobResponseData(KlaviyoModel):
    type: Annotated[
        Literal["coupon-code-bulk-create-job"],
        Field(title="CouponCodeBulkCreateJobEnum"),
    ] = "coupon-code-bulk-create-job"
    id: Annotated[
        str,
        Field(
            description="Unique identifier for retrieving the job. Generated by Klaviyo."
        ),
    ]
    attributes: Annotated[
        PostCouponCodeCreateJobResponseAttributes,
        Field(title="PostCouponCodeCreateJobResponseAttributes"),
    ]
    relationships: Annotated[
        PostCouponCodeCreateJobResponseRelationships | None,
        Field(title="PostCouponCodeCreateJobResponseRelationships"),
    ] = None
    links: Links


class PostCouponCodeCreateJobResponse(KlaviyoModel):
    data: Annotated[
        PostCouponCodeCreateJobResponseData,
        Field(title="PostCouponCodeCreateJobResponseData"),
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCouponCodeResponseRelationshipsCoupon(CouponCodeResponseRelationshipsCoupon):
    pass


class PostCouponCodeResponseRelationshipsProfile(
    CouponCodeResponseRelationshipsProfile
):
    pass


class PostCouponCodeResponseRelationships(KlaviyoModel):
    coupon: Annotated[
        PostCouponCodeResponseRelationshipsCoupon | None,
        Field(title="PostCouponCodeResponseRelationshipsCoupon"),
    ] = None
    profile: Annotated[
        PostCouponCodeResponseRelationshipsProfile | None,
        Field(title="PostCouponCodeResponseRelationshipsProfile"),
    ] = None


class PostCouponCodeResponseData(KlaviyoModel):
    type: Annotated[Literal["coupon-code"], Field(title="CouponCodeEnum")] = (
        "coupon-code"
    )
    id: Annotated[
        str,
        Field(
            description="The id of a coupon code is a combination of its unique code and the id of the coupon it is associated with.",
            examples=["10OFF-ASD325FHK324UJDOI2M3JNES99"],
        ),
    ]
    attributes: Annotated[
        PostCouponCodeResponseAttributes,
        Field(title="PostCouponCodeResponseAttributes"),
    ]
    relationships: Annotated[
        PostCouponCodeResponseRelationships | None,
        Field(title="PostCouponCodeResponseRelationships"),
    ] = None
    links: Links


class PostCouponCodeResponse(KlaviyoModel):
    data: Annotated[
        PostCouponCodeResponseData, Field(title="PostCouponCodeResponseData")
    ]
    links: Links | None = None
    meta: ResponseMeta | None = None


class PostCouponResponse(KlaviyoModel):
    data: Annotated[PostCouponResponseData, Field(title="PostCouponResponseData")]
    links: Links | None = None
    meta: ResponseMeta | None = None


class CouponCodeCreateJobCreateQueryCouponCodes(KlaviyoModel):
    """
    Array of coupon codes to create.
    """

    model_config = ConfigDict(extra="forbid")
    data: list[CouponCodeCreateQueryResource]


class CouponCodeCreateJobCreateQueryAttributes(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    coupon_codes: Annotated[
        CouponCodeCreateJobCreateQueryCouponCodes,
        Field(
            alias="coupon-codes",
            description="Array of coupon codes to create.",
            title="CouponCodeCreateJobCreateQueryCouponCodes",
        ),
    ]


class CouponCodeCreateJobCreateQueryResource(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["coupon-code-bulk-create-job"],
        Field(title="CouponCodeBulkCreateJobEnum"),
    ] = "coupon-code-bulk-create-job"
    attributes: Annotated[
        CouponCodeCreateJobCreateQueryAttributes,
        Field(title="CouponCodeCreateJobCreateQueryAttributes"),
    ]


class CouponCodeCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CouponCodeCreateQueryResource


class CouponCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CouponCreateQueryResource


class CouponCodeCreateJobCreateQuery(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: CouponCodeCreateJobCreateQueryResource
