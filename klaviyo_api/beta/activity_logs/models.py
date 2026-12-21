from __future__ import annotations
from enum import Enum
from klaviyo_api._compat import OpenStrEnum, StrEnum
from typing import Any, Literal
from typing_extensions import Annotated
from klaviyo_api._models import KlaviyoModel, UnknownVariant
from pydantic import AwareDatetime, ConfigDict, Field, RootModel


class AccountResourceName(RootModel[Literal["account"]]):
    root: Annotated[Literal["account"], Field(title="AccountResourceName")]


class ApiKeyResourceName(RootModel[Literal["api-key"]]):
    root: Annotated[Literal["api-key"], Field(title="ApiKeyResourceName")]


class ApiLogBody(KlaviyoModel):
    json_: Annotated[
        dict[str, Any] | None,
        Field(
            alias="json",
            description="The body, when it is a JSON object",
            title="ApiLogBodyJson",
        ),
    ] = None
    base64: Annotated[
        str | None,
        Field(description="The body as base64, when it is not a JSON object"),
    ] = None
    truncated: Annotated[
        bool | None,
        Field(
            description="Whether the body was too large to keep. Its content is then left out"
        ),
    ] = False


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


class ApiLogDetailResponseAuthType(OpenStrEnum):
    """
    Kind of credential used: private-key, oauth, or public-key for client APIs
    """

    private_key = "private-key"
    oauth = "oauth"
    public_key = "public-key"


class ApiKeyResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["api-key"], Field(title="ApiKeyResourceName")]
    id: str


class ApiLogDetailResponseRelationshipsApiKey(KlaviyoModel):
    data: Annotated[
        ApiKeyResourceIdentifier | None, Field(title="ApiKeyResourceIdentifier")
    ] = None


class AccountResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["account"], Field(title="AccountResourceName")]
    id: str


class ApiLogDetailResponseRelationshipsAccount(KlaviyoModel):
    data: Annotated[
        AccountResourceIdentifier | None, Field(title="AccountResourceIdentifier")
    ] = None


class ApiLogMessage(KlaviyoModel):
    headers: Annotated[
        dict[str, Any] | None,
        Field(
            description="Headers, with credentials, cookies and internal headers removed or masked",
            title="ApiLogMessageHeaders",
        ),
    ] = None
    body: Annotated[
        ApiLogBody | None,
        Field(
            description="The body. Empty if the call had none",
            title="ApiLogMessageBody",
        ),
    ] = None


class ApiLogReportTimeframeRequestKey(StrEnum):
    """
    Named preset window.
    """

    last_24_hours = "last_24_hours"
    last_7_days = "last_7_days"
    last_14_days = "last_14_days"
    last_30_days = "last_30_days"
    last_90_days = "last_90_days"
    last_365_days = "last_365_days"


class ApiLogReportTimeframeRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    key: Annotated[
        ApiLogReportTimeframeRequestKey | None,
        Field(
            description="Named preset window.", title="ApiLogReportTimeframeRequestKey"
        ),
    ] = None
    start: Annotated[
        AwareDatetime | None,
        Field(
            description="Inclusive lower bound of the window. A time without an offset is UTC.",
            examples=["2027-01-01T00:00:00+00:00"],
        ),
    ] = None
    end: Annotated[
        AwareDatetime | None,
        Field(
            description="Exclusive upper bound of the window. A time without an offset is UTC.",
            examples=["2027-01-08T00:00:00+00:00"],
        ),
    ] = None


class ApiLogRequest(KlaviyoModel):
    headers: Annotated[
        dict[str, Any] | None,
        Field(
            description="Headers, with credentials, cookies and internal headers removed or masked",
            title="ApiLogRequestHeaders",
        ),
    ] = None
    body: Annotated[
        ApiLogBody | None,
        Field(
            description="The body. Empty if the call had none",
            title="ApiLogRequestBody",
        ),
    ] = None
    query: Annotated[
        str | None,
        Field(
            description="Query string of the request, without the leading `?`",
            examples=["filter=equals(email,'sarah.mason@klaviyo-demo.com')"],
        ),
    ] = None


class ApiLogResponseRelationshipsApiKey(ApiLogDetailResponseRelationshipsApiKey):
    pass


class ApiLogResponseRelationshipsAccount(ApiLogDetailResponseRelationshipsAccount):
    pass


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


class ApiLogSeriesReportQueryRequestInterval(StrEnum):
    """
    Length of each interval, in UTC.
    """

    hourly = "hourly"
    daily = "daily"


class ApiLogValuesData(KlaviyoModel):
    groupings: Annotated[
        dict[str, Any],
        Field(
            description="Value of each requested grouping for this bucket. Empty without groupings.",
            title="ApiLogValuesDataGroupings",
        ),
    ]
    statistics: Annotated[
        dict[str, Any],
        Field(
            description="The requested statistics for this bucket. `count` is a number, and `last_usage` is the time of the bucket's latest request.",
            title="ApiLogValuesDataStatistics",
        ),
    ]


class ApiLogValuesReportResponse(KlaviyoModel):
    results: Annotated[list[ApiLogValuesData], Field(description="One row per bucket.")]


class ApiLogValuesStatistic(StrEnum):
    """
    A statistic to compute for each bucket.

    `count` is the number of requests, and `last_usage` is the time of
        the latest one.
    """

    count = "count"
    last_usage = "last_usage"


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


class ApplicationResponseRelationshipsAccount(ApiLogDetailResponseRelationshipsAccount):
    pass


class ApplicationInstallResourceIdentifier(KlaviyoModel):
    type: Annotated[
        Literal["application-install"], Field(title="ApplicationInstallResourceName")
    ]
    id: str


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


class ReportGrouping(StrEnum):
    """
    Dimensions a report can be broken down by.
    """

    status_code = "status_code"
    status_code_family = "status_code_family"
    method = "method"
    route = "route"
    revisions_request = "revisions.request"
    revisions_release = "revisions.release"
    application_id = "application_id"
    api_key_id = "api_key_id"
    auth_type = "auth_type"


class SeriesData(KlaviyoModel):
    groupings: Annotated[
        dict[str, Any],
        Field(
            description="Value of each requested grouping for this group. Empty without groupings.",
            title="SeriesDataGroupings",
        ),
    ]
    statistics: Annotated[
        dict[str, Any],
        Field(
            description="The requested statistics for each interval, in the order of `date_times`.",
            title="SeriesDataStatistics",
        ),
    ]


class VideoLink(KlaviyoModel):
    video_id: Annotated[
        str, Field(description="YouTube video ID.", examples=["dQw4w9WgXcQ"])
    ]


class ApiLogDetailResponse(KlaviyoModel):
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
            title="ApiLogDetailResponseRevisions",
        ),
    ] = None
    client: Annotated[
        ApiLogClient | None,
        Field(
            description="Where the request came from",
            title="ApiLogDetailResponseClient",
        ),
    ] = None
    auth_type: Annotated[
        ApiLogDetailResponseAuthType | None,
        Field(
            description="Kind of credential used: private-key, oauth, or public-key for client APIs",
            examples=["private-key"],
            title="ApiLogDetailResponseAuthType",
        ),
    ] = None
    request: Annotated[
        ApiLogRequest | None,
        Field(
            description="The request's query string, headers and body",
            title="ApiLogDetailResponseRequest",
        ),
    ] = None
    response: Annotated[
        ApiLogMessage | None,
        Field(
            description="The response's headers and body",
            title="ApiLogDetailResponseResponse",
        ),
    ] = None


class ApplicationResourceIdentifier(KlaviyoModel):
    type: Annotated[Literal["application"], Field(title="ApplicationResourceName")]
    id: str


class ApiLogDetailResponseRelationshipsApplication(KlaviyoModel):
    data: Annotated[
        ApplicationResponseData | ApplicationResourceIdentifier | None,
        Field(title="ApplicationResourceIdentifier"),
    ] = None
    links: RelationshipLinks | None = None


class ApiLogDetailResponseRelationships(KlaviyoModel):
    application: Annotated[
        ApiLogDetailResponseRelationshipsApplication | None,
        Field(title="ApiLogDetailResponseRelationshipsApplication"),
    ] = None
    api_key: Annotated[
        ApiLogDetailResponseRelationshipsApiKey | None,
        Field(alias="api-key", title="ApiLogDetailResponseRelationshipsApiKey"),
    ] = None
    account: Annotated[
        ApiLogDetailResponseRelationshipsAccount | None,
        Field(title="ApiLogDetailResponseRelationshipsAccount"),
    ] = None


class ApiLogDetailResponseData(KlaviyoModel):
    type: Annotated[Literal["api-log"], Field(title="ApiLogResourceName")] = "api-log"
    id: str
    attributes: ApiLogDetailResponse
    relationships: Annotated[
        ApiLogDetailResponseRelationships | None,
        Field(title="ApiLogDetailResponseRelationships"),
    ] = None
    links: Links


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
        ApiLogDetailResponseAuthType | None,
        Field(
            description="Kind of credential used: private-key, oauth, or public-key for client APIs",
            examples=["private-key"],
            title="ApiLogResponseAuthType",
        ),
    ] = None


class ApiLogResponseRelationshipsApplication(
    ApiLogDetailResponseRelationshipsApplication
):
    pass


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


class ApiLogSeriesReportQueryRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    statistics: Annotated[
        list[Literal["count"]],
        Field(description="Statistics to compute for each interval."),
    ]
    timeframe: Annotated[
        ApiLogReportTimeframeRequest,
        Field(
            description="Time window for the series, within the last year. An explicit window must start and end on an interval boundary in UTC. Hourly series cover at most 31 days, and daily series at most 366 days.",
            title="ApiLogSeriesReportQueryRequestTimeframe",
        ),
    ]
    interval: Annotated[
        ApiLogSeriesReportQueryRequestInterval,
        Field(
            description="Length of each interval, in UTC.",
            title="ApiLogSeriesReportQueryRequestInterval",
        ),
    ]
    groupings: Annotated[
        list[ReportGrouping],
        Field(
            description="At most one dimension to break the result down by. `application_id` is empty for requests not made with an OAuth token, or whose application no longer exists. `api_key_id` is empty for requests not made with a private key, or whose key no longer exists. `auth_type` is `private-key`, `oauth` or `public-key`. `status_code_family` is the first digit of the status code, such as `4`. `revisions.request` is empty if the revision header was missing or not a date."
        ),
    ] = []


class ApiLogSeriesReportQueryRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["api-log-series-report"], Field(title="ApiLogSeriesReportResourceName")
    ] = "api-log-series-report"
    attributes: ApiLogSeriesReportQueryRequest


class ApiLogSeriesReportQueryRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ApiLogSeriesReportQueryRequestData


class ApiLogSeriesReportResponse(KlaviyoModel):
    results: Annotated[list[SeriesData], Field(description="One row per group.")]
    date_times: Annotated[
        list[AwareDatetime],
        Field(
            description="Start of each interval. Each statistic's values are in this order.",
            examples=[["2027-01-05T00:00:00+00:00", "2027-01-05T01:00:00+00:00"]],
        ),
    ]


class ApiLogSeriesReportResponseData(KlaviyoModel):
    type: Annotated[
        Literal["api-log-series-report"], Field(title="ApiLogSeriesReportResourceName")
    ] = "api-log-series-report"
    id: Annotated[str, Field(description="Opaque identifier for this report.")]
    attributes: ApiLogSeriesReportResponse
    links: Links


class ApiLogSeriesReportResponseDataWrapper(KlaviyoModel):
    data: ApiLogSeriesReportResponseData
    links: Links | None = None


class ApiLogValuesReportQueryRequest(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    statistics: Annotated[
        list[ApiLogValuesStatistic],
        Field(description="Statistics to compute for each bucket."),
    ]
    timeframe: Annotated[
        ApiLogReportTimeframeRequest,
        Field(
            description="Time window for the report, within the last year. An explicit window must start and end on a whole hour in UTC.",
            title="ApiLogValuesReportQueryRequestTimeframe",
        ),
    ]
    groupings: Annotated[
        list[ReportGrouping],
        Field(
            description="At most one dimension to break the result down by. `application_id` is empty for requests not made with an OAuth token, or whose application no longer exists. `api_key_id` is empty for requests not made with a private key, or whose key no longer exists. `auth_type` is `private-key`, `oauth` or `public-key`. `status_code_family` is the first digit of the status code, such as `4`. `revisions.request` is empty if the revision header was missing or not a date."
        ),
    ] = []


class ApiLogValuesReportQueryRequestData(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[
        Literal["api-log-values-report"], Field(title="ApiLogValuesReportResourceName")
    ] = "api-log-values-report"
    attributes: ApiLogValuesReportQueryRequest


class ApiLogValuesReportQueryRequestDataWrapper(KlaviyoModel):
    model_config = ConfigDict(extra="forbid")
    data: ApiLogValuesReportQueryRequestData


class ApiLogValuesReportResponseData(KlaviyoModel):
    type: Annotated[
        Literal["api-log-values-report"], Field(title="ApiLogValuesReportResourceName")
    ] = "api-log-values-report"
    id: Annotated[str, Field(description="Opaque identifier for this report.")]
    attributes: ApiLogValuesReportResponse
    links: Links


class ApiLogValuesReportResponseDataWrapper(KlaviyoModel):
    data: ApiLogValuesReportResponseData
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
        ApplicationInstallResourceIdentifier | None,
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


class ApplicationResponseIdOnlyIdOnlyData(ApplicationResponseIdOnlyData):
    pass


class ApplicationResponseIdOnlyIdOnlyOrApplicationResponseIdOnlyDataWrapper(
    KlaviyoModel
):
    data: Annotated[
        ApplicationResponseIdOnlyIdOnlyData
        | ApplicationResponseIdOnlyData
        | UnknownVariant,
        Field(title="ApplicationResponseIdOnlyIdOnlyOrApplicationResponseIdOnlyData"),
    ]
    links: Links | None = None


class ApplicationResponseIdOnlyOrApplicationResponseDataWrapper(KlaviyoModel):
    data: Annotated[
        ApplicationResponseIdOnlyData | ApplicationResponseData | UnknownVariant,
        Field(title="ApplicationResponseIdOnlyOrApplicationResponseData"),
    ]
    links: Links | None = None


class ApiLogDetailResponseDocument(KlaviyoModel):
    data: ApiLogDetailResponseData
    links: Links | None = None
    included: list[ApplicationResponseData] | None = None


class ApiLogResponseDataList(KlaviyoModel):
    data: list[ApiLogResponseData]
    links: CollectionLinks | None = None
    included: list[ApplicationResponseData] | None = None
