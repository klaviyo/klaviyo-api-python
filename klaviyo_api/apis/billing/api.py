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
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    GetBillingUsageResponse,
    GetBillingUsageResponseCollection,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BillingUsageFields = Literal[
    "as_of",
    "id",
    "period_end",
    "period_start",
    "unit",
    "usage_max",
    "usage_used",
    "window_max",
    "window_name",
    "window_resets_at",
    "window_used",
]


class AsyncBilling(Generic[_D]):
    """Klaviyo Billing endpoints. Accessed as `client.Billing` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_billing_usage(
        self,
        id: Annotated[str, Field(description="The usage type to retrieve.")],
        *,
        fields_billing_usage: Annotated[
            list[_BillingUsageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBillingUsageResponse | _D:
        """Get Billing Usage.

        Get current-period usage and plan cap for a single usage type.

        Scopes: `usage:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/billing-usage/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_billing_usage is not None:
            params["fields[billing-usage]"] = ",".join(
                str(_x) for _x in fields_billing_usage
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBillingUsageResponse | _D",
            _to_response(
                GetBillingUsageResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_billing_usage,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/billing-usage/{id}",
            summary="Get Billing Usage",
            description="Get current-period usage and plan cap for a single usage type.",
            scopes=("usage:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def list_billing_usage(
        self,
        *,
        fields_billing_usage: Annotated[
            list[_BillingUsageFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(description="Allowed field(s)/operator(s): `id`: `any` (string)"),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetBillingUsageResponseCollection | _D:
        """List Billing Usage.

        List current-period usage and plan caps for the account.

        Scopes: `usage:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/billing-usage"
        params: dict[str, Any] = {}
        if fields_billing_usage is not None:
            params["fields[billing-usage]"] = ",".join(
                str(_x) for _x in fields_billing_usage
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetBillingUsageResponseCollection | _D",
            _to_response(
                GetBillingUsageResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        list_billing_usage,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/billing-usage",
            summary="List Billing Usage",
            description="List current-period usage and plan caps for the account.",
            scopes=("usage:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={"id": {"operators": ["any"]}},
        ),
    )
