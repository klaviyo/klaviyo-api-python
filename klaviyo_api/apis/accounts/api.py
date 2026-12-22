# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    GetAccountResponse,
    GetAccountResponseCollection,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_AccountFields = Literal[
    "contact_information",
    "contact_information.default_sender_email",
    "contact_information.default_sender_name",
    "contact_information.organization_name",
    "contact_information.street_address",
    "contact_information.street_address.address1",
    "contact_information.street_address.address2",
    "contact_information.street_address.city",
    "contact_information.street_address.country",
    "contact_information.street_address.region",
    "contact_information.street_address.zip",
    "contact_information.website_url",
    "id",
    "industry",
    "locale",
    "preferred_currency",
    "public_api_key",
    "test_account",
    "timezone",
]


class AsyncAccounts(Generic[_D]):
    """Klaviyo Accounts endpoints. Accessed as `client.Accounts` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_account(
        self,
        id: Annotated[str, Field(description="The ID of the account")],
        *,
        fields_account: Annotated[
            list[_AccountFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetAccountResponse | _D:
        """Get Account.

        Retrieve a single account object by its account ID. You can only request the account by which the private API key was generated.

        Scopes: `accounts:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/accounts/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_account is not None:
            params["fields[account]"] = ",".join(str(_x) for _x in fields_account)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetAccountResponse | _D",
            _to_response(
                GetAccountResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_account,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/accounts/{id}",
            summary="Get Account",
            description="Retrieve a single account object by its account ID. You can only request the account by which the private API key was generated.",
            scopes=("accounts:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_accounts(
        self,
        *,
        fields_account: Annotated[
            list[_AccountFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetAccountResponseCollection | _D:
        """Get Accounts.

        Retrieve the account(s) associated with a given private API key. This will return 1 account object within the array.

        Scopes: `accounts:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = "/api/accounts"
        params: dict[str, Any] = {}
        if fields_account is not None:
            params["fields[account]"] = ",".join(str(_x) for _x in fields_account)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetAccountResponseCollection | _D",
            _to_response(
                GetAccountResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_accounts,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/accounts",
            summary="Get Accounts",
            description="Retrieve the account(s) associated with a given private API key. This will return 1 account object within the array.\n\nYou can use this to retrieve account-specific data (contact information, timezone, currency, Public API key, etc.) or test if a Private API Key belongs to the correct account prior to performing subsequent actions with the API.",
            scopes=("accounts:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
