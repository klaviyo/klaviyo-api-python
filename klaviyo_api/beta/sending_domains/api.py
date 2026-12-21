# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    GetManagedDnsRecordChangeJobResponse,
    GetManagedDnsRecordListJobResponse,
    GetSendingDomainResponse,
    GetSendingDomainResponseCollection,
    ManagedDnsRecordChangeJobCreateQuery,
    ManagedDnsRecordChangeJobCreateQueryAttributes,
    ManagedDnsRecordListJobCreateQuery,
    PostManagedDnsRecordChangeJobResponse,
    PostManagedDnsRecordListJobResponse,
    PostSendingDomainActivationJobResponse,
    PostSendingDomainResponse,
    PostSendingDomainVerificationJobResponse,
    SendingDomainActivationJobCreateQuery,
    SendingDomainActivationJobCreateQueryAttributes,
    SendingDomainCreateQuery,
    SendingDomainCreateQueryAttributes,
    SendingDomainResponseResource,
    SendingDomainVerificationJobCreateQuery,
)

from .params import (
    CreateManagedDnsRecordChangeJobAttributes,
    CreateManagedDnsRecordChangeJobRelationships,
    CreateManagedDnsRecordListJobRelationships,
    CreateSendingDomainActivationJobAttributes,
    CreateSendingDomainActivationJobRelationships,
    CreateSendingDomainAttributes,
    CreateSendingDomainVerificationJobRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ManagedDnsRecordChangeJobFields = Literal[
    "action",
    "error_code",
    "errors",
    "host",
    "id",
    "record_type",
    "status",
    "ttl",
    "values",
]
_ManagedDnsRecordListJobFields = Literal[
    "error_code", "errors", "id", "records", "status"
]
_SendingDomainFields = Literal[
    "configuration",
    "created_at",
    "dkim_selector",
    "dns_records",
    "domain",
    "id",
    "purpose",
    "status",
    "updated_at",
]

_BETA_REVISION = "2026-10-15.pre"


class AsyncSendingDomains(Generic[_D]):
    """Klaviyo SendingDomains endpoints (BETA). Accessed as `client.beta.SendingDomains` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_managed_dns_record_change_job(
        self,
        body: ManagedDnsRecordChangeJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateManagedDnsRecordChangeJobAttributes
        | ManagedDnsRecordChangeJobCreateQueryAttributes
        | None = None,
        relationships: CreateManagedDnsRecordChangeJobRelationships | None = None,
        fields_managed_dns_record_change_job: Annotated[
            list[_ManagedDnsRecordChangeJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostManagedDnsRecordChangeJobResponse | _D | None:
        """Create Managed Dns Record Change Job.

        Start a job to upsert or delete DNS records in a delegated managed zone.

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/managed-dns-record-change-jobs"
        params: dict[str, Any] = {}
        if fields_managed_dns_record_change_job is not None:
            params["fields[managed-dns-record-change-job]"] = ",".join(
                str(_x) for _x in fields_managed_dns_record_change_job
            )
        payload = _build_body(
            ManagedDnsRecordChangeJobCreateQuery,
            body,
            resource_type="managed-dns-record-change-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "sending-domain": ("sending-domain", "sending-domain", False)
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
            "PostManagedDnsRecordChangeJobResponse | _D | None",
            _to_response(
                PostManagedDnsRecordChangeJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_managed_dns_record_change_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/managed-dns-record-change-jobs",
            summary="Create Managed Dns Record Change Job",
            description="Start a job to upsert or delete DNS records in a delegated managed zone.",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_managed_dns_record_list_job(
        self,
        body: ManagedDnsRecordListJobCreateQuery | dict[str, Any] | None = None,
        *,
        relationships: CreateManagedDnsRecordListJobRelationships | None = None,
        fields_managed_dns_record_list_job: Annotated[
            list[_ManagedDnsRecordListJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostManagedDnsRecordListJobResponse | _D | None:
        """Create Managed Dns Record List Job.

        Start a job to list DNS records for a delegated managed zone.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/managed-dns-record-list-jobs"
        params: dict[str, Any] = {}
        if fields_managed_dns_record_list_job is not None:
            params["fields[managed-dns-record-list-job]"] = ",".join(
                str(_x) for _x in fields_managed_dns_record_list_job
            )
        payload = _build_body(
            ManagedDnsRecordListJobCreateQuery,
            body,
            resource_type="managed-dns-record-list-job",
            relationships=relationships,
            relationship_spec={
                "sending-domain": ("sending-domain", "sending-domain", False)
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
            "PostManagedDnsRecordListJobResponse | _D | None",
            _to_response(
                PostManagedDnsRecordListJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_managed_dns_record_list_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/managed-dns-record-list-jobs",
            summary="Create Managed Dns Record List Job",
            description="Start a job to list DNS records for a delegated managed zone.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_sending_domain(
        self,
        body: SendingDomainCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateSendingDomainAttributes
        | SendingDomainCreateQueryAttributes
        | None = None,
        fields_sending_domain: Annotated[
            list[_SendingDomainFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSendingDomainResponse | _D | None:
        """Create Sending Domain.

        Register a new sending domain and return the DNS records to configure.

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/sending-domains"
        params: dict[str, Any] = {}
        if fields_sending_domain is not None:
            params["fields[sending-domain]"] = ",".join(
                str(_x) for _x in fields_sending_domain
            )
        payload = _build_body(
            SendingDomainCreateQuery,
            body,
            resource_type="sending-domain",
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
            "PostSendingDomainResponse | _D | None",
            _to_response(
                PostSendingDomainResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_sending_domain,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/sending-domains",
            summary="Create Sending Domain",
            description="Register a new sending domain and return the DNS records to configure.",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_sending_domain_activation_job(
        self,
        body: SendingDomainActivationJobCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateSendingDomainActivationJobAttributes
        | SendingDomainActivationJobCreateQueryAttributes
        | None = None,
        relationships: CreateSendingDomainActivationJobRelationships | None = None,
        fields_sending_domain_activation_job: Annotated[
            list[Literal["activated_at", "id", "status"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSendingDomainActivationJobResponse | _D | None:
        """Create Sending Domain Activation Job.

        Activate the referenced sending domain (requires prior verify to pass).

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=` and `relationships=`, and the SDK
        builds the JSON:API document; or pass the whole document as `body=`.
        """
        path = "/api/sending-domain-activation-jobs"
        params: dict[str, Any] = {}
        if fields_sending_domain_activation_job is not None:
            params["fields[sending-domain-activation-job]"] = ",".join(
                str(_x) for _x in fields_sending_domain_activation_job
            )
        payload = _build_body(
            SendingDomainActivationJobCreateQuery,
            body,
            resource_type="sending-domain-activation-job",
            attributes=attributes,
            relationships=relationships,
            relationship_spec={
                "sending-domain": ("sending-domain", "sending-domain", False)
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
            "PostSendingDomainActivationJobResponse | _D | None",
            _to_response(
                PostSendingDomainActivationJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_sending_domain_activation_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/sending-domain-activation-jobs",
            summary="Create Sending Domain Activation Job",
            description="Activate the referenced sending domain (requires prior verify to pass).",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def create_sending_domain_verification_job(
        self,
        body: SendingDomainVerificationJobCreateQuery | dict[str, Any] | None = None,
        *,
        relationships: CreateSendingDomainVerificationJobRelationships | None = None,
        fields_sending_domain_verification_job: Annotated[
            list[
                Literal[
                    "checked_at",
                    "dns_records",
                    "error_code",
                    "id",
                    "verification_state",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostSendingDomainVerificationJobResponse | _D | None:
        """Create Sending Domain Verification Job.

        Run a DNS verification check for the referenced sending domain.

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/sending-domain-verification-jobs"
        params: dict[str, Any] = {}
        if fields_sending_domain_verification_job is not None:
            params["fields[sending-domain-verification-job]"] = ",".join(
                str(_x) for _x in fields_sending_domain_verification_job
            )
        payload = _build_body(
            SendingDomainVerificationJobCreateQuery,
            body,
            resource_type="sending-domain-verification-job",
            relationships=relationships,
            relationship_spec={
                "sending-domain": ("sending-domain", "sending-domain", False)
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
            "PostSendingDomainVerificationJobResponse | _D | None",
            _to_response(
                PostSendingDomainVerificationJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_sending_domain_verification_job,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/sending-domain-verification-jobs",
            summary="Create Sending Domain Verification Job",
            description="Run a DNS verification check for the referenced sending domain.",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    async def delete_sending_domain(
        self,
        id: Annotated[str, Field(description="The ID of the sending domain.")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Sending Domain.

        Delete a sending domain.

        Scopes: `sender-config:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/sending-domains/{_path_segment(id)}"
        await self._t.request(
            "DELETE", path, revision=_BETA_REVISION, options=request_options
        )
        return None

    setattr(
        delete_sending_domain,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/sending-domains/{id}",
            summary="Delete Sending Domain",
            description="Delete a sending domain.",
            scopes=("sender-config:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_managed_dns_record_change_job(
        self,
        id: Annotated[str, Field(description="The ID of the change job.")],
        *,
        fields_managed_dns_record_change_job: Annotated[
            list[_ManagedDnsRecordChangeJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetManagedDnsRecordChangeJobResponse | _D:
        """Get Managed Dns Record Change Job.

        Get a managed DNS record change job by ID.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/managed-dns-record-change-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_managed_dns_record_change_job is not None:
            params["fields[managed-dns-record-change-job]"] = ",".join(
                str(_x) for _x in fields_managed_dns_record_change_job
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetManagedDnsRecordChangeJobResponse | _D",
            _to_response(
                GetManagedDnsRecordChangeJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_managed_dns_record_change_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/managed-dns-record-change-jobs/{id}",
            summary="Get Managed Dns Record Change Job",
            description="Get a managed DNS record change job by ID.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_managed_dns_record_list_job(
        self,
        id: Annotated[str, Field(description="The ID of the list job.")],
        *,
        fields_managed_dns_record_list_job: Annotated[
            list[_ManagedDnsRecordListJobFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetManagedDnsRecordListJobResponse | _D:
        """Get Managed Dns Record List Job.

        Get a managed DNS record list job by ID.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/managed-dns-record-list-jobs/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_managed_dns_record_list_job is not None:
            params["fields[managed-dns-record-list-job]"] = ",".join(
                str(_x) for _x in fields_managed_dns_record_list_job
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetManagedDnsRecordListJobResponse | _D",
            _to_response(
                GetManagedDnsRecordListJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_managed_dns_record_list_job,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/managed-dns-record-list-jobs/{id}",
            summary="Get Managed Dns Record List Job",
            description="Get a managed DNS record list job by ID.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_sending_domain(
        self,
        id: Annotated[str, Field(description="The ID of the sending domain.")],
        *,
        fields_sending_domain: Annotated[
            list[_SendingDomainFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSendingDomainResponse | _D:
        """Get Sending Domain.

        Get the sending domain with the given ID.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/sending-domains/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_sending_domain is not None:
            params["fields[sending-domain]"] = ",".join(
                str(_x) for _x in fields_sending_domain
            )
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetSendingDomainResponse | _D",
            _to_response(
                GetSendingDomainResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_sending_domain,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/sending-domains/{id}",
            summary="Get Sending Domain",
            description="Get the sending domain with the given ID.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_sending_domains(
        self,
        *,
        fields_sending_domain: Annotated[
            list[_SendingDomainFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 20.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetSendingDomainResponseCollection | _D:
        """Get Sending Domains.

        List all sending domains configured for the account.

        Scopes: `sender-config:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = "/api/sending-domains"
        params: dict[str, Any] = {}
        if fields_sending_domain is not None:
            params["fields[sending-domain]"] = ",".join(
                str(_x) for _x in fields_sending_domain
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
            "GetSendingDomainResponseCollection | _D",
            _to_response(
                GetSendingDomainResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_sending_domains(
        self,
        *,
        fields_sending_domain: Annotated[
            list[_SendingDomainFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 20.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetSendingDomainResponseCollection | _D]:
        """Iterate every page of `/api/sending-domains`, calling `get_sending_domains`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_sending_domains(
                fields_sending_domain=fields_sending_domain,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_sending_domains_items(
        self,
        *,
        fields_sending_domain: Annotated[
            list[_SendingDomainFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 20.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[SendingDomainResponseResource | _D]:
        """Iterate every resource of `/api/sending-domains`, across pages: the
        items of each page `iter_sending_domains` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_sending_domains`).
        """
        async for page in self.iter_sending_domains(
            fields_sending_domain=fields_sending_domain,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_sending_domains,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/sending-domains",
            summary="Get Sending Domains",
            description="List all sending domains configured for the account.",
            scopes=("sender-config:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
