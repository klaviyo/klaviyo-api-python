# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    ApiKeyUpdateRequest,
    ApiKeyUpdateRequestAttributes,
    GetApiKeyResponse,
    GetApiKeyResponseCollection,
    PatchApiKeyResponse,
)

from .params import (
    UpdateApiKeyAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_ApiKeyFields = Literal["created", "id", "name", "redacted_key", "scopes", "status"]

_BETA_REVISION = "2026-10-15.pre"


class AsyncApiKeys(Generic[_D]):
    """Klaviyo ApiKeys endpoints (BETA). Accessed as `client.beta.ApiKeys` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_api_key(
        self,
        id: Annotated[str, Field(description="Identifier for the key.")],
        *,
        additional_fields_api_key: Annotated[
            list[Literal["redacted_key"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'redacted_key'"
            ),
        ] = None,
        fields_api_key: Annotated[
            list[_ApiKeyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetApiKeyResponse | _D:
        """Get API Key.

        Retrieve a single private API key by id.

        Scopes: `credentials:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/api-keys/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_api_key is not None:
            params["additional-fields[api-key]"] = ",".join(
                str(_x) for _x in additional_fields_api_key
            )
        if fields_api_key is not None:
            params["fields[api-key]"] = ",".join(str(_x) for _x in fields_api_key)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetApiKeyResponse | _D",
            _to_response(
                GetApiKeyResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_api_key,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/api-keys/{id}",
            summary="Get API Key",
            description="Retrieve a single private API key by id.",
            scopes=("credentials:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_api_keys(
        self,
        *,
        additional_fields_api_key: Annotated[
            list[Literal["redacted_key"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'redacted_key'"
            ),
        ] = None,
        fields_api_key: Annotated[
            list[_ApiKeyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetApiKeyResponseCollection | _D:
        """Get API Keys.

        List the private API keys for the authenticated account.

        Scopes: `credentials:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = "/api/api-keys"
        params: dict[str, Any] = {}
        if additional_fields_api_key is not None:
            params["additional-fields[api-key]"] = ",".join(
                str(_x) for _x in additional_fields_api_key
            )
        if fields_api_key is not None:
            params["fields[api-key]"] = ",".join(str(_x) for _x in fields_api_key)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetApiKeyResponseCollection | _D",
            _to_response(
                GetApiKeyResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_api_keys,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/api-keys",
            summary="Get API Keys",
            description="List the private API keys for the authenticated account.",
            scopes=("credentials:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_api_key(
        self,
        id: Annotated[str, Field(description="Identifier for the key to update.")],
        body: ApiKeyUpdateRequest | dict[str, Any] | None = None,
        *,
        attributes: UpdateApiKeyAttributes
        | ApiKeyUpdateRequestAttributes
        | None = None,
        additional_fields_api_key: Annotated[
            list[Literal["redacted_key"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'redacted_key'"
            ),
        ] = None,
        fields_api_key: Annotated[
            list[_ApiKeyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchApiKeyResponse | _D | None:
        """Update API Key.

        Update the label or enable/disable the key.

        Scopes: `credentials:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/api-keys/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_api_key is not None:
            params["additional-fields[api-key]"] = ",".join(
                str(_x) for _x in additional_fields_api_key
            )
        if fields_api_key is not None:
            params["fields[api-key]"] = ",".join(str(_x) for _x in fields_api_key)
        payload = _build_body(
            ApiKeyUpdateRequest,
            body,
            resource_type="api-key",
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
            "PatchApiKeyResponse | _D | None",
            _to_response(
                PatchApiKeyResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        update_api_key,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/api-keys/{id}",
            summary="Update API Key",
            description="Update the label or enable/disable the key.",
            scopes=("credentials:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
