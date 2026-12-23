from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class AccountResourceName(RootModel[Literal["account"]]):
    root: Annotated[Literal["account"], Field(title="AccountResourceName")]


class ApiLogClient(KlaviyoModel):
    ip: Annotated[
        str | None,
        Field(description="IP address the request came from", examples=["203.0.113.7"]),
    ] = None
    user_agent: Annotated[
        str | None,
        Field(
            description="User agent the client sent",
            examples=["klaviyo-api-node/8.0.0"],
        ),
    ] = None


class ApiLogResponseAuthType(OpenStrEnum):
    """
    Kind of credential used: private-key, oauth, or public-key for client APIs
    """

    private_key = "private-key"
    oauth = "oauth"
    public_key = "public-key"


class ApiKeyResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["api-key"], Field(title="ApiKeyResourceName")]
    id: str


class ApiLogResponseRelationshipsApiKey(KlaviyoModel):
    data: Annotated[
        ApiKeyResourceIdentifier | None, Field(title="ApiKeyResourceIdentifier")
    ] = None


class AccountResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["account"], Field(title="AccountResourceName")]
    id: str


class ApiLogResponseRelationshipsAccount(KlaviyoModel):
    data: Annotated[
        AccountResourceIdentifier | None, Field(title="AccountResourceIdentifier")
    ] = None


class ApiLogRevisions(KlaviyoModel):
    request: Annotated[
        str | None,
        Field(
            description="API revision the caller asked for. Empty if the revision header was missing or not a date",
            examples=["2026-07-15"],
        ),
    ] = None
    release: Annotated[
        str | None,
        Field(
            description="API revision that served the request. Empty if the request failed before a revision was chosen",
            examples=["2026-10-15"],
        ),
    ] = None


class ApplicationCategoryEnum(OpenStrEnum):
    """
    The marketplace category an application is listed under.

    Each member pairs its public value with the value the applications
        backend stores for that category, so the two cannot drift apart.
    """

    accounting = "accounting"
    advertising = "advertising"
    cdp = "cdp"
    crm = "crm"
    data_warehouse = "data_warehouse"
    design_and_content = "design_and_content"
    direct_mail = "direct_mail"
    donations = "donations"
    ecommerce_platform = "ecommerce_platform"
    email_service_provider = "email_service_provider"
    event_management = "event_management"
    fundraising = "fundraising"
    health_and_wellness = "health_and_wellness"
    journey_optimization = "journey_optimization"
    landing_pages_and_forms = "landing_pages_and_forms"
    payments = "payments"
    personalization = "personalization"
    pos = "pos"
    project_management = "project_management"
    quizzes_and_surveys = "quizzes_and_surveys"
    restaurants = "restaurants"
    reviews = "reviews"
    rewards = "rewards"
    shipping = "shipping"
    smtp = "smtp"
    subscriptions = "subscriptions"
    support_and_help_desk = "support_and_help_desk"
    travel = "travel"
    workflow_automation = "workflow_automation"


class ApplicationCreateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: str
    client_jwk: Annotated[
        dict[str, Any],
        Field(
            description="RSA public JWK object. Used to wrap the one-time client_secret as a compact JWE (RSA-OAEP-256 / A256GCM).",
            title="ApplicationCreateRequestRequestClientJwk",
        ),
    ]
    description: str | None = None
    oauth_callback_urls: list[str] | None = None
    scopes: list[str] | None = None


class ApplicationFeature(KlaviyoModel):
    title: Annotated[
        str, Field(description="Feature title.", examples=["Recover Abandoned Carts"])
    ]
    short_description: Annotated[
        str,
        Field(
            description="Feature description.",
            examples=[
                "Trigger custom abandoned cart email flows to recover lost sales."
            ],
        ),
    ]


class ApplicationFeatureRequest(ApplicationFeature):
    pass


class ApplicationInstallResponse(KlaviyoModel):
    installed_at: Annotated[
        AwareDatetime,
        Field(
            description="ISO 8601 timestamp when the application was installed.",
            examples=["2026-03-04T00:00:00Z"],
        ),
    ]


class ApplicationInstallResponseRelationshipsAccount(
    ApiLogResponseRelationshipsAccount
):
    pass


class ApplicationResourceName(RootModel[Literal["application"]]):
    root: Annotated[Literal["application"], Field(title="ApplicationResourceName")]


class ApplicationResponseStatus(OpenStrEnum):
    """
    Where the application sits in the marketplace listing lifecycle.
    """

    draft = "draft"
    submitted_for_review = "submitted_for_review"
    published = "published"
    unpublished = "unpublished"


class ApplicationResponseRelationshipsAccount(ApiLogResponseRelationshipsAccount):
    pass


class ApplicationInstallResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["application-install"], Field(title="ApplicationInstallResourceName")
    ]
    id: str


class ApplicationStatus(OpenStrEnum):
    """
    Where an application sits in the marketplace listing lifecycle.
    """

    draft = "draft"
    submitted_for_review = "submitted_for_review"
    published = "published"
    unpublished = "unpublished"


class ApplicationUpdateRequestRequestStatus(StrEnum):
    """
    Listing lifecycle status. Public API may move DRAFT ↔ SUBMITTED_FOR_REVIEW and PUBLISHED → UNPUBLISHED only.
    """

    draft = "draft"
    submitted_for_review = "submitted_for_review"
    published = "published"
    unpublished = "unpublished"


class ArticleType(OpenStrEnum):
    """
    Article type.
    """

    user_guide = "user_guide"
    case_study = "case_study"


class Article(KlaviyoModel):
    type: Annotated[
        ArticleType,
        Field(
            description="Article type.", examples=["user_guide"], title="ArticleType"
        ),
    ]
    title: Annotated[
        str,
        Field(description="Article title.", examples=["Getting started with 29 Next"]),
    ]
    link: Annotated[
        str,
        Field(
            description="URL of the article.",
            examples=["https://example.com/docs/getting-started"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="Article description. Set on user-guide articles.",
            examples=["Step-by-step setup walkthrough."],
        ),
    ] = None
    image_url: Annotated[
        str | None,
        Field(
            description="URL of the article's cover image. Set on case-study articles.",
            examples=["https://static.klaviyo.com/applications/01HQXYZ/article1.png"],
        ),
    ] = None


class ArticleRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        ArticleType,
        Field(
            description="Article type.",
            examples=["user_guide"],
            title="ArticleRequestType",
        ),
    ]
    title: Annotated[
        str,
        Field(description="Article title.", examples=["Getting started with 29 Next"]),
    ]
    link: Annotated[
        str,
        Field(
            description="URL of the article.",
            examples=["https://example.com/docs/getting-started"],
        ),
    ]
    description: Annotated[
        str | None,
        Field(
            description="Article description. Set on user-guide articles.",
            examples=["Step-by-step setup walkthrough."],
        ),
    ] = None
    image_url: Annotated[
        str | None,
        Field(
            description="URL of the article's cover image. Set on case-study articles.",
            examples=["https://static.klaviyo.com/applications/01HQXYZ/article1.png"],
        ),
    ] = None


class CollectionLinks(KlaviyoModel):
    self: str
    prev: str | None = None
    next: str | None = None


class GalleryItem(KlaviyoModel):
    image_url: Annotated[
        str,
        Field(
            description="URL of the gallery image.",
            examples=["https://static.klaviyo.com/applications/01HQXYZ/gallery1.png"],
        ),
    ]


class Links(KlaviyoModel):
    self: str


class RelationshipLinks(KlaviyoModel):
    self: str
    related: str


class VideoLink(KlaviyoModel):
    video_id: Annotated[
        str, Field(description="YouTube video ID.", examples=["dQw4w9WgXcQ"])
    ]


class ApiLogResponse(KlaviyoModel):
    created: Annotated[
        AwareDatetime,
        Field(
            description="When the request was received",
            examples=["2022-11-08T00:00:00+00:00"],
        ),
    ]
    method: Annotated[str, Field(description="HTTP method", examples=["POST"])]
    route: Annotated[
        str | None,
        Field(
            description="Route of the request, with path parameters replaced by `{}`",
            examples=["/api/profiles/{}"],
        ),
    ] = None
    path: Annotated[
        str | None,
        Field(
            description="Path of the request, without its query string",
            examples=["/api/profiles/01GDDKASAP8TKDDA2GRZDSVP4H"],
        ),
    ] = None
    status_code: Annotated[
        int, Field(description="HTTP status code returned", examples=[429])
    ]
    revisions: Annotated[
        ApiLogRevisions | None,
        Field(
            description="The API revisions of the request",
            title="ApiLogResponseRevisions",
        ),
    ] = None
    client: Annotated[
        ApiLogClient | None,
        Field(description="Where the request came from", title="ApiLogResponseClient"),
    ] = None
    auth_type: Annotated[
        ApiLogResponseAuthType | None,
        Field(
            description="Kind of credential used: private-key, oauth, or public-key for client APIs",
            examples=["private-key"],
            title="ApiLogResponseAuthType",
        ),
    ] = None


class ApplicationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")]
    id: str


class ApiLogResponseRelationshipsApplication(KlaviyoModel):
    data: Annotated[
        ApplicationResponseData | ApplicationResourceIdentifier | None,
        Field(title="ApplicationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ApiLogResponseRelationships(KlaviyoModel):
    application: Annotated[
        ApiLogResponseRelationshipsApplication | None,
        Field(title="ApiLogResponseRelationshipsApplication"),
    ] = None
    api_key: Annotated[
        ApiLogResponseRelationshipsApiKey | None,
        Field(alias="api-key", title="ApiLogResponseRelationshipsApiKey"),
    ] = None
    account: Annotated[
        ApiLogResponseRelationshipsAccount | None,
        Field(title="ApiLogResponseRelationshipsAccount"),
    ] = None


class ApiLogResponseData(KlaviyoModel):
    type: Annotated[Literal["api-log"], Field(title="ApiLogResourceName")] = "api-log"
    id: str
    attributes: ApiLogResponse
    relationships: Annotated[
        ApiLogResponseRelationships | None, Field(title="ApiLogResponseRelationships")
    ] = None
    links: Links


class ApiLogResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["api-log"], Field(title="ApiLogResourceName")]
    id: str
    links: Links


class ApiLogResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[ApiLogResponseIdOnlyData]
    links: CollectionLinks | None = None


class ApplicationCreateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")] = (
        "application"
    )
    attributes: ApplicationCreateRequestRequest


class ApplicationCreateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ApplicationCreateRequestRequestData


class ApplicationInstallResponseRelationshipsApplication(
    ApiLogResponseRelationshipsApplication
):
    pass


class ApplicationInstallResponseRelationships(KlaviyoModel):
    application: Annotated[
        ApplicationInstallResponseRelationshipsApplication,
        Field(title="ApplicationInstallResponseRelationshipsApplication"),
    ]
    account: Annotated[
        ApplicationInstallResponseRelationshipsAccount,
        Field(title="ApplicationInstallResponseRelationshipsAccount"),
    ]


class ApplicationInstallResponseData(KlaviyoModel):
    type: Annotated[
        Literal["application-install"], Field(title="ApplicationInstallResourceName")
    ] = "application-install"
    id: Annotated[
        str,
        Field(
            description="The ID of the application install: the application ID and the account ID joined by a colon.",
            examples=["01HQXYZAPPULID000000000000:abc123"],
        ),
    ]
    attributes: ApplicationInstallResponse
    relationships: Annotated[
        ApplicationInstallResponseRelationships,
        Field(title="ApplicationInstallResponseRelationships"),
    ]
    links: Links


class ApplicationInstallResponseIdOnlyData(KlaviyoModel):
    type: Annotated[
        Literal["application-install"], Field(title="ApplicationInstallResourceName")
    ]
    id: Annotated[
        str,
        Field(
            description="The ID of the application install: the application ID and the account ID joined by a colon.",
            examples=["01HQXYZAPPULID000000000000:abc123"],
        ),
    ]
    links: Links


class ApplicationInstallResponseIdOnlyDataListWrapper(KlaviyoModel):
    data: list[ApplicationInstallResponseIdOnlyData]
    links: CollectionLinks | None = None


class ApplicationInstallResponseIdOnlyDataWrapper(KlaviyoModel):
    data: ApplicationInstallResponseIdOnlyData
    links: Links | None = None


class ApplicationManagementResponse(KlaviyoModel):
    title: str
    status: ApplicationStatus
    description: str | None = None
    oauth_callback_urls: list[str] | None = None
    scopes: list[str] | None = None
    client_id: str | None = None
    client_secret_jwe: Annotated[
        str | None,
        Field(
            description="Compact JWE of the plaintext client secret (RSA-OAEP-256 / A256GCM). Returned only on create; never logged in plaintext."
        ),
    ] = None
    install_url: Annotated[
        str | None,
        Field(
            description="OAuth authorize URL that begins the install flow for this application. Populated on create."
        ),
    ] = None
    created_at: Annotated[
        AwareDatetime | None, Field(examples=["2022-11-08T00:00:00+00:00"])
    ] = None


class ApplicationManagementResponseData(KlaviyoModel):
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")] = (
        "application"
    )
    id: str
    attributes: ApplicationManagementResponse
    links: Links


class ApplicationManagementResponseDataWrapper(KlaviyoModel):
    data: ApplicationManagementResponseData
    links: Links | None = None


class ApplicationResponse(KlaviyoModel):
    name: Annotated[
        str, Field(description="Display name of the application.", examples=["29 Next"])
    ]
    developed_by: Annotated[
        str,
        Field(
            description="Display name of the developer that built the application.",
            examples=["29 Next"],
        ),
    ]
    status: Annotated[
        ApplicationResponseStatus,
        Field(
            description="Where the application sits in the marketplace listing lifecycle.",
            examples=["published"],
            title="ApplicationResponseStatus",
        ),
    ]
    icon_url: Annotated[
        str,
        Field(
            description="URL of the application's icon image.",
            examples=["https://static.klaviyo.com/applications/01HQXYZ/icon.svg"],
        ),
    ]
    install_url: Annotated[
        str | None,
        Field(
            description="URL that begins the install flow for this application. Null when none has been set.",
            examples=["https://accounts.example.com/oauth/marketing/klaviyo"],
        ),
    ] = None
    privacy_policy_link: Annotated[
        str,
        Field(
            description="URL of the application's privacy policy.",
            examples=["https://example.com/privacy"],
        ),
    ]
    categories: Annotated[
        list[ApplicationCategoryEnum],
        Field(
            description="Marketplace categories the application is listed under.",
            examples=[["ecommerce_platform"]],
        ),
    ]
    features: Annotated[
        list[ApplicationFeature],
        Field(
            description="Highlighted features of the application.",
            examples=[
                [
                    {
                        "title": "Grow Your Email and SMS Lists",
                        "short_description": "Automatically sync customers and their purchases to Klaviyo.",
                    }
                ]
            ],
        ),
    ]
    gallery_items: Annotated[
        list[GalleryItem],
        Field(
            description="Images shown in the application's media gallery.",
            examples=[
                [
                    {
                        "image_url": "https://static.klaviyo.com/applications/01HQXYZ/gallery1.png"
                    }
                ]
            ],
        ),
    ]
    articles: Annotated[
        list[Article],
        Field(
            description="User guides and case studies attached to the application.",
            examples=[
                [
                    {
                        "type": "user_guide",
                        "title": "Getting started",
                        "link": "https://example.com/docs/getting-started",
                        "description": "Step-by-step setup walkthrough.",
                    }
                ]
            ],
        ),
    ]
    client_id: Annotated[
        str | None,
        Field(
            description="OAuth client ID of the application. Null when the application does not install through OAuth.",
            examples=["8b1a9953-c461-4a3f-9d2e-7c5f0e4b6a17"],
        ),
    ] = None
    scopes: Annotated[
        list[str] | None,
        Field(
            description="API scopes the application requests when an account installs it. Empty when the application does not install through OAuth.",
            examples=[["events:read", "profiles:read"]],
        ),
    ] = []
    oauth_callback_urls: Annotated[
        list[str] | None,
        Field(
            description="OAuth redirect URIs registered for the application. Returned only to the account that owns the application, and null otherwise.",
            examples=[["https://example.com/oauth/callback"]],
        ),
    ] = None
    short_description: Annotated[
        str | None,
        Field(
            description="One-line description of the application.",
            examples=[
                "DTC ecommerce platform designed for performance-obsessed brands."
            ],
        ),
    ] = None
    description: Annotated[
        str | None,
        Field(
            description="Long-form description of the application.",
            examples=["29 Next helps DTC merchants unlock profitable growth."],
        ),
    ] = None
    banner_image_url: Annotated[
        str | None,
        Field(
            description="URL of the application's banner image. Set on featured tiles.",
            examples=["https://static.klaviyo.com/applications/01HQXYZ/banner.png"],
        ),
    ] = None
    preferences_link: Annotated[
        str | None,
        Field(
            description="URL where end users manage the installed application.",
            examples=["https://example.com/manage"],
        ),
    ] = None
    support_link: Annotated[
        str | None,
        Field(
            description="How to contact the application's support team. Either an `https://` URL or a `mailto:` address.",
            examples=["https://example.com/support"],
        ),
    ] = None
    website_link: Annotated[
        str | None,
        Field(
            description="URL of the developer's website.",
            examples=["https://example.com"],
        ),
    ] = None
    video: Annotated[
        VideoLink | None,
        Field(
            description="YouTube video shown in the media gallery, when set.",
            examples=[{"video_id": "dQw4w9WgXcQ"}],
            title="ApplicationResponseVideo",
        ),
    ] = None
    pricing_information_link: Annotated[
        str | None,
        Field(
            description="URL of the application's pricing information.",
            examples=["https://example.com/pricing"],
        ),
    ] = None
    created_at: Annotated[
        AwareDatetime | None,
        Field(
            description="ISO 8601 timestamp when the application was created.",
            examples=["2024-03-04T00:00:00Z"],
        ),
    ] = None


class ApplicationResponseRelationshipsApplicationInstall(KlaviyoModel):
    data: Annotated[
        ApplicationInstallResponseData | ApplicationInstallResourceIdentifier | None,
        Field(title="ApplicationInstallResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ApplicationResponseRelationships(KlaviyoModel):
    account: Annotated[
        ApplicationResponseRelationshipsAccount | None,
        Field(title="ApplicationResponseRelationshipsAccount"),
    ] = None
    application_install: Annotated[
        ApplicationResponseRelationshipsApplicationInstall | None,
        Field(
            alias="application-install",
            title="ApplicationResponseRelationshipsApplicationInstall",
        ),
    ] = None


class ApplicationResponseData(KlaviyoModel):
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")] = (
        "application"
    )
    id: Annotated[
        str,
        Field(
            description="The ID of the application.",
            examples=["01HQXYZAAAAAAAAAAAAAAAAAAA"],
        ),
    ]
    attributes: ApplicationResponse
    relationships: Annotated[
        ApplicationResponseRelationships | None,
        Field(title="ApplicationResponseRelationships"),
    ] = None
    links: Links


class ApplicationResponseDataList(KlaviyoModel):
    data: list[ApplicationResponseData]
    links: CollectionLinks | None = None
    included: list[ApplicationInstallResponseData] | None = None


class ApplicationResponseDataListWrapper(KlaviyoModel):
    data: list[ApplicationResponseData]
    links: CollectionLinks | None = None


class ApplicationResponseDataWrapper(KlaviyoModel):
    data: ApplicationResponseData
    links: Links | None = None


class ApplicationResponseIdOnlyData(KlaviyoModel):
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")]
    id: Annotated[
        str,
        Field(
            description="The ID of the application.",
            examples=["01HQXYZAAAAAAAAAAAAAAAAAAA"],
        ),
    ]
    links: Links


class ApplicationResponseIdOnlyDataWrapper(KlaviyoModel):
    data: ApplicationResponseIdOnlyData
    links: Links | None = None


class ApplicationUpdateRequestRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    title: str | None = None
    description: str | None = None
    oauth_callback_urls: list[str] | None = None
    scopes: list[str] | None = None
    status: Annotated[
        ApplicationUpdateRequestRequestStatus | None,
        Field(
            description="Listing lifecycle status. Public API may move DRAFT ↔ SUBMITTED_FOR_REVIEW and PUBLISHED → UNPUBLISHED only.",
            title="ApplicationUpdateRequestRequestStatus",
        ),
    ] = None
    short_description: Annotated[
        str | None,
        Field(
            description="One-line description of the application. It cannot be null or empty.",
            examples=[
                "DTC ecommerce platform designed for performance-obsessed brands."
            ],
        ),
    ] = None
    developed_by: Annotated[
        str | None,
        Field(
            description="Display name of the developer that built the application. It cannot be null or empty.",
            examples=["29 Next"],
        ),
    ] = None
    features: Annotated[
        list[ApplicationFeatureRequest] | None,
        Field(
            description="Highlighted features of the application. The list replaces every feature the application has. It cannot be null or empty.",
            examples=[
                [
                    {
                        "title": "Grow Your Email and SMS Lists",
                        "short_description": "Automatically sync customers and their purchases to Klaviyo.",
                    }
                ]
            ],
        ),
    ] = None
    support_link: Annotated[
        str | None,
        Field(
            description="How to contact the application's support team. Either an `https://` URL or a `mailto:` address. It cannot be null or empty.",
            examples=["https://example.com/support"],
        ),
    ] = None
    website_link: Annotated[
        str | None,
        Field(
            description="URL of the developer's website. It cannot be null or empty.",
            examples=["https://example.com"],
        ),
    ] = None
    preferences_link: Annotated[
        str | None,
        Field(
            description="URL where end users manage the installed application. It cannot be null or empty.",
            examples=["https://example.com/manage"],
        ),
    ] = None
    installation_link: Annotated[
        str | None,
        Field(
            description="URL that begins the install flow for this application. It is returned as `install_url` when you read the application. It cannot be null or empty.",
            examples=["https://accounts.example.com/oauth/marketing/klaviyo"],
        ),
    ] = None
    privacy_policy_link: Annotated[
        str | None,
        Field(
            description="URL of the application's privacy policy. It cannot be null or empty.",
            examples=["https://example.com/privacy"],
        ),
    ] = None
    articles: Annotated[
        list[ArticleRequest] | None,
        Field(
            description="User guides and case studies attached to the application. The list replaces every article the application has. It cannot be null or empty. A user guide needs `description`. A case study needs `image_url`: the URL that reading the application returns for it, or the image's key.",
            examples=[
                [
                    {
                        "type": "user_guide",
                        "title": "Getting started",
                        "link": "https://example.com/docs/getting-started",
                        "description": "Step-by-step setup walkthrough.",
                    }
                ]
            ],
        ),
    ] = None


class ApplicationUpdateRequestRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")] = (
        "application"
    )
    id: str | None = None
    attributes: ApplicationUpdateRequestRequest


class ApplicationUpdateRequestRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ApplicationUpdateRequestRequestData


class ApplicationInstallResponseDocument(KlaviyoModel):
    data: ApplicationInstallResponseData
    links: Links | None = None
    included: list[ApplicationResponseData] | None = None


class ApplicationResponseDocument(KlaviyoModel):
    data: ApplicationResponseData
    links: Links | None = None
    included: list[ApplicationInstallResponseData] | None = None


class ApiLogResponseDataList(KlaviyoModel):
    data: list[ApiLogResponseData]
    links: CollectionLinks | None = None
    included: list[ApplicationResponseData] | None = None


class ApplicationInstallResponseDataList(KlaviyoModel):
    data: list[ApplicationInstallResponseData]
    links: CollectionLinks | None = None
    included: list[ApplicationResponseData] | None = None
