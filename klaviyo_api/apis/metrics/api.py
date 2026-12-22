# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _build_body,
    _deprecated_alias,
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    CustomMetricCreateQuery,
    CustomMetricCreateQueryAttributes,
    CustomMetricPartialUpdateQuery,
    CustomMetricPartialUpdateQueryAttributes,
    GetCustomMetricMetricsRelationshipsResponseCollection,
    GetCustomMetricResponse,
    GetCustomMetricResponseCollection,
    GetFlowResponseCollection,
    GetMappedMetricCustomMetricRelationshipResponse,
    GetMappedMetricMetricRelationshipResponse,
    GetMappedMetricResponse,
    GetMappedMetricResponseCollection,
    GetMetricFlowTriggersRelationshipsResponseCollection,
    GetMetricPropertiesRelationshipsResponseCollection,
    GetMetricPropertyMetricRelationshipResponse,
    GetMetricPropertyResponse,
    GetMetricPropertyResponseCollection,
    GetMetricResponse,
    GetMetricResponseCollection,
    MappedMetricPartialUpdateQuery,
    MetricAggregateQuery,
    MetricAggregateQueryAttributes,
    MetricResponseResource,
    PatchCustomMetricResponse,
    PatchMappedMetricResponse,
    PostCustomMetricResponse,
    PostMetricAggregateResponse,
)

from .params import (
    CreateCustomMetricAttributes,
    QueryMetricAggregatesAttributes,
    UpdateCustomMetricAttributes,
    UpdateMappedMetricRelationships,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_CustomMetricFields = Literal[
    "created",
    "definition",
    "definition.aggregation_method",
    "definition.metric_groups",
    "id",
    "name",
    "updated",
]
_FlowFields = Literal[
    "archived", "created", "id", "name", "status", "trigger_type", "updated"
]
_MappedMetricFields = Literal["id", "updated"]
_MetricFields = Literal[
    "created", "id", "integration", "metric_type", "name", "updated"
]
_MetricPropertyFields = Literal[
    "id", "inferred_type", "label", "property", "sample_values"
]


class AsyncMetrics(Generic[_D]):
    """Klaviyo Metrics endpoints. Accessed as `client.Metrics` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_custom_metric(
        self,
        body: CustomMetricCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateCustomMetricAttributes
        | CustomMetricCreateQueryAttributes
        | None = None,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostCustomMetricResponse | _D | None:
        """Create Custom Metric.

        Create a new custom metric.

        Scopes: `metrics:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/custom-metrics"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        payload = _build_body(
            CustomMetricCreateQuery,
            body,
            resource_type="custom-metric",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostCustomMetricResponse | _D | None",
            _to_response(
                PostCustomMetricResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_custom_metric,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/custom-metrics",
            summary="Create Custom Metric",
            description="Create a new custom metric.\n\nCustom metric objects must include a `name` and `definition`.",
            scopes=("metrics:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    async def delete_custom_metric(
        self,
        id: Annotated[str, Field(description="The ID of the custom metric")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Custom Metric.

        Delete a custom metric with the given custom metric ID.

        Scopes: `metrics:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/custom-metrics/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_custom_metric,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/custom-metrics/{id}",
            summary="Delete Custom Metric",
            description="Delete a custom metric with the given custom metric ID.",
            scopes=("metrics:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_custom_metric(
        self,
        id: Annotated[str, Field(description="The ID of the custom metric")],
        *,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["metrics"]] | None,
            Field(description="Include related metrics."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCustomMetricResponse | _D:
        """Get Custom Metric.

        Get a custom metric with the given custom metric ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/custom-metrics/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCustomMetricResponse | _D",
            _to_response(
                GetCustomMetricResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_custom_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/custom-metrics/{id}",
            summary="Get Custom Metric",
            description="Get a custom metric with the given custom metric ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_custom_metric_for_mapped_metric(
        self,
        id: Annotated[
            Literal[
                "added_to_cart",
                "cancelled_sales",
                "ordered_product",
                "refunded_sales",
                "revenue",
                "started_checkout",
                "viewed_product",
            ],
            Field(description="The type of mapping."),
        ],
        *,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCustomMetricResponse | _D | None:
        """Get Custom Metric for Mapped Metric.

        Get the custom metric for the given mapped metric ID (if applicable).

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/mapped-metrics/{_path_segment(id)}/custom-metric"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCustomMetricResponse | _D | None",
            _to_response(
                GetCustomMetricResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_custom_metric_for_mapped_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/mapped-metrics/{id}/custom-metric",
            summary="Get Custom Metric for Mapped Metric",
            description="Get the custom metric for the given mapped metric ID (if applicable).",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_mapped_metric_custom_metric = _deprecated_alias(
        "get_mapped_metric_custom_metric", "get_custom_metric_for_mapped_metric"
    )

    async def get_custom_metric_id_for_mapped_metric(
        self,
        id: Annotated[
            Literal[
                "added_to_cart",
                "cancelled_sales",
                "ordered_product",
                "refunded_sales",
                "revenue",
                "started_checkout",
                "viewed_product",
            ],
            Field(description="The type of mapping."),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetMappedMetricCustomMetricRelationshipResponse | _D | None:
        """Get Custom Metric ID for Mapped Metric.

        Get the ID of the custom metric for the given mapped metric.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/mapped-metrics/{_path_segment(id)}/relationships/custom-metric"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetMappedMetricCustomMetricRelationshipResponse | _D | None",
            _to_response(
                GetMappedMetricCustomMetricRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_custom_metric_id_for_mapped_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/mapped-metrics/{id}/relationships/custom-metric",
            summary="Get Custom Metric ID for Mapped Metric",
            description="Get the ID of the custom metric for the given mapped metric.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_mapped_metric_relationships_custom_metric = _deprecated_alias(
        "get_mapped_metric_relationships_custom_metric",
        "get_custom_metric_id_for_mapped_metric",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_custom_metrics(
        self,
        *,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["metrics"]] | None,
            Field(description="Include related metrics."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetCustomMetricResponseCollection | _D:
        """Get Custom Metrics.

        Get all custom metrics in an account.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/custom-metrics"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetCustomMetricResponseCollection | _D",
            _to_response(
                GetCustomMetricResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_custom_metrics,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/custom-metrics",
            summary="Get Custom Metrics",
            description="Get all custom metrics in an account.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_flows_triggered_by_metric(
        self,
        id: str,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFlowResponseCollection | _D:
        """Get Flows Triggered by Metric.

        Get all flows where the given metric is being used as the trigger.

        Scopes: `flows:read`, `metrics:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/metrics/{_path_segment(id)}/flow-triggers"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFlowResponseCollection | _D",
            _to_response(
                GetFlowResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_flows_triggered_by_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metrics/{id}/flow-triggers",
            summary="Get Flows Triggered by Metric",
            description="Get all flows where the given metric is being used as the trigger.",
            scopes=("flows:read", "metrics:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_flow_triggers_for_metric = _deprecated_alias(
        "get_flow_triggers_for_metric", "get_flows_triggered_by_metric"
    )
    get_metric_flow_triggers = _deprecated_alias(
        "get_metric_flow_triggers", "get_flows_triggered_by_metric"
    )

    async def get_ids_for_flows_triggered_by_metric(
        self,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> GetMetricFlowTriggersRelationshipsResponseCollection | _D:
        """Get IDs for Flows Triggered by Metric.

        Get the IDs of all flows where the given metric is being used as the trigger.

        Scopes: `flows:read`, `metrics:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/metrics/{_path_segment(id)}/relationships/flow-triggers"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetMetricFlowTriggersRelationshipsResponseCollection | _D",
            _to_response(
                GetMetricFlowTriggersRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_ids_for_flows_triggered_by_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metrics/{id}/relationships/flow-triggers",
            summary="Get IDs for Flows Triggered by Metric",
            description="Get the IDs of all flows where the given metric is being used as the trigger.",
            scopes=("flows:read", "metrics:read"),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    get_flow_trigger_ids_for_metric = _deprecated_alias(
        "get_flow_trigger_ids_for_metric", "get_ids_for_flows_triggered_by_metric"
    )
    get_metric_relationships_flow_triggers = _deprecated_alias(
        "get_metric_relationships_flow_triggers",
        "get_ids_for_flows_triggered_by_metric",
    )

    @requires_dict_responses_for_sparse_fields
    async def get_mapped_metric(
        self,
        id: Annotated[
            Literal[
                "added_to_cart",
                "cancelled_sales",
                "ordered_product",
                "refunded_sales",
                "revenue",
                "started_checkout",
                "viewed_product",
            ],
            Field(description="The type of mapping."),
        ],
        *,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_mapped_metric: Annotated[
            list[_MappedMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["custom-metric", "metric"]] | None,
            Field(description="Include related custom-metric or metric."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMappedMetricResponse | _D:
        """Get Mapped Metric.

        Get the mapped metric with the given ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/mapped-metrics/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        if fields_mapped_metric is not None:
            params["fields[mapped-metric]"] = ",".join(
                str(_x) for _x in fields_mapped_metric
            )
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMappedMetricResponse | _D",
            _to_response(
                GetMappedMetricResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_mapped_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/mapped-metrics/{id}",
            summary="Get Mapped Metric",
            description="Get the mapped metric with the given ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_mapped_metrics(
        self,
        *,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_mapped_metric: Annotated[
            list[_MappedMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["custom-metric", "metric"]] | None,
            Field(description="Include related custom-metric or metric."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMappedMetricResponseCollection | _D:
        """Get Mapped Metrics.

        Get all mapped metrics in an account.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/mapped-metrics"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        if fields_mapped_metric is not None:
            params["fields[mapped-metric]"] = ",".join(
                str(_x) for _x in fields_mapped_metric
            )
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMappedMetricResponseCollection | _D",
            _to_response(
                GetMappedMetricResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_mapped_metrics,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/mapped-metrics",
            summary="Get Mapped Metrics",
            description="Get all mapped metrics in an account.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metric(
        self,
        id: Annotated[str, Field(description="Metric ID")],
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers"]] | None,
            Field(description="Include related flow-triggers."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricResponse | _D:
        """Get Metric.

        Get a metric with the given metric ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/metrics/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricResponse | _D",
            _to_response(
                GetMetricResponse, raw, return_dict=self._return_dict, nullable=False
            ),
        )

    setattr(
        get_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metrics/{id}",
            summary="Get Metric",
            description="Get a metric with the given metric ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metric_for_mapped_metric(
        self,
        id: Annotated[
            Literal[
                "added_to_cart",
                "cancelled_sales",
                "ordered_product",
                "refunded_sales",
                "revenue",
                "started_checkout",
                "viewed_product",
            ],
            Field(description="The type of mapping."),
        ],
        *,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricResponse | _D | None:
        """Get Metric for Mapped Metric.

        Get the metric for the given mapped metric ID (if applicable).

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/mapped-metrics/{_path_segment(id)}/metric"
        params: dict[str, Any] = {}
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricResponse | _D | None",
            _to_response(
                GetMetricResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_metric_for_mapped_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/mapped-metrics/{id}/metric",
            summary="Get Metric for Mapped Metric",
            description="Get the metric for the given mapped metric ID (if applicable).",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_mapped_metric_metric = _deprecated_alias(
        "get_mapped_metric_metric", "get_metric_for_mapped_metric"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metric_for_metric_property(
        self,
        id: Annotated[str, Field(description="The ID of the metric property")],
        *,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricResponse | _D | None:
        """Get Metric for Metric Property.

        Get the metric for the given metric property ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/metric-properties/{_path_segment(id)}/metric"
        params: dict[str, Any] = {}
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricResponse | _D | None",
            _to_response(
                GetMetricResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_metric_for_metric_property,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metric-properties/{id}/metric",
            summary="Get Metric for Metric Property",
            description="Get the metric for the given metric property ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    get_metric_property_metric = _deprecated_alias(
        "get_metric_property_metric", "get_metric_for_metric_property"
    )

    async def get_metric_id_for_mapped_metric(
        self,
        id: Annotated[
            Literal[
                "added_to_cart",
                "cancelled_sales",
                "ordered_product",
                "refunded_sales",
                "revenue",
                "started_checkout",
                "viewed_product",
            ],
            Field(description="The type of mapping."),
        ],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetMappedMetricMetricRelationshipResponse | _D | None:
        """Get Metric ID for Mapped Metric.

        Get the ID of the metric for the given mapped metric.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/mapped-metrics/{_path_segment(id)}/relationships/metric"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetMappedMetricMetricRelationshipResponse | _D | None",
            _to_response(
                GetMappedMetricMetricRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_metric_id_for_mapped_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/mapped-metrics/{id}/relationships/metric",
            summary="Get Metric ID for Mapped Metric",
            description="Get the ID of the metric for the given mapped metric.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_mapped_metric_relationships_metric = _deprecated_alias(
        "get_mapped_metric_relationships_metric", "get_metric_id_for_mapped_metric"
    )

    async def get_metric_id_for_metric_property(
        self,
        id: Annotated[str, Field(description="The ID of the metric property")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetMetricPropertyMetricRelationshipResponse | _D | None:
        """Get Metric ID for Metric Property.

        Get the ID of the metric for the given metric property.

        Scopes: `metrics:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/metric-properties/{_path_segment(id)}/relationships/metric"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetMetricPropertyMetricRelationshipResponse | _D | None",
            _to_response(
                GetMetricPropertyMetricRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_metric_id_for_metric_property,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metric-properties/{id}/relationships/metric",
            summary="Get Metric ID for Metric Property",
            description="Get the ID of the metric for the given metric property.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    get_metric_property_relationships_metric = _deprecated_alias(
        "get_metric_property_relationships_metric", "get_metric_id_for_metric_property"
    )

    async def get_metric_ids_for_custom_metric(
        self,
        id: Annotated[str, Field(description="The ID of the custom metric")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetCustomMetricMetricsRelationshipsResponseCollection | _D:
        """Get Metric IDs for Custom Metric.

        Get all metrics for the given custom metric ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/custom-metrics/{_path_segment(id)}/relationships/metrics"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetCustomMetricMetricsRelationshipsResponseCollection | _D",
            _to_response(
                GetCustomMetricMetricsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_metric_ids_for_custom_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/custom-metrics/{id}/relationships/metrics",
            summary="Get Metric IDs for Custom Metric",
            description="Get all metrics for the given custom metric ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_custom_metric_relationships_metrics = _deprecated_alias(
        "get_custom_metric_relationships_metrics", "get_metric_ids_for_custom_metric"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metric_property(
        self,
        id: Annotated[str, Field(description="The ID of the metric property")],
        *,
        additional_fields_metric_property: Annotated[
            list[Literal["sample_values"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'sample_values'"
            ),
        ] = None,
        fields_metric_property: Annotated[
            list[_MetricPropertyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["metric"]] | None, Field(description="Include related metric.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricPropertyResponse | _D:
        """Get Metric Property.

        Get a metric property with the given metric property ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/metric-properties/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if additional_fields_metric_property is not None:
            params["additional-fields[metric-property]"] = ",".join(
                str(_x) for _x in additional_fields_metric_property
            )
        if fields_metric_property is not None:
            params["fields[metric-property]"] = ",".join(
                str(_x) for _x in fields_metric_property
            )
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricPropertyResponse | _D",
            _to_response(
                GetMetricPropertyResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_metric_property,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metric-properties/{id}",
            summary="Get Metric Property",
            description="Get a metric property with the given metric property ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metrics(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `integration.name`: `equals` (string) `integration.category`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers"]] | None,
            Field(description="Include related flow-triggers."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricResponseCollection | _D:
        """Get Metrics.

        Get all metrics in an account.

        Scopes: `metrics:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/metrics"
        params: dict[str, Any] = {}
        if fields_flow is not None:
            params["fields[flow]"] = ",".join(str(_x) for _x in fields_flow)
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricResponseCollection | _D",
            _to_response(
                GetMetricResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_metrics(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `integration.name`: `equals` (string) `integration.category`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers"]] | None,
            Field(description="Include related flow-triggers."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetMetricResponseCollection | _D]:
        """Iterate every page of `/api/metrics`, calling `get_metrics`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_metrics(
                fields_flow=fields_flow,
                fields_metric=fields_metric,
                filter=filter,
                include=include,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_metrics_items(
        self,
        *,
        fields_flow: Annotated[
            list[_FlowFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `integration.name`: `equals` (string) `integration.category`: `equals` (string)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["flow-triggers"]] | None,
            Field(description="Include related flow-triggers."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[MetricResponseResource | _D]:
        """Iterate every resource of `/api/metrics`, across pages: the
        items of each page `iter_metrics` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_metrics`).
        """
        async for page in self.iter_metrics(
            fields_flow=fields_flow,
            fields_metric=fields_metric,
            filter=filter,
            include=include,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_metrics,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metrics",
            summary="Get Metrics",
            description="Get all metrics in an account.\n\nRequests can be filtered by the following fields: integration `name`, integration `category`\n\nReturns a maximum of 200 results per page.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "integration.name": {"operators": ["equals"]},
                "integration.category": {"operators": ["equals"]},
            },
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_metrics_for_custom_metric(
        self,
        id: Annotated[str, Field(description="The ID of the custom metric")],
        *,
        fields_metric: Annotated[
            list[_MetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricResponseCollection | _D:
        """Get Metrics for Custom Metric.

        Get all metrics for the given custom metric ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/custom-metrics/{_path_segment(id)}/metrics"
        params: dict[str, Any] = {}
        if fields_metric is not None:
            params["fields[metric]"] = ",".join(str(_x) for _x in fields_metric)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricResponseCollection | _D",
            _to_response(
                GetMetricResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_metrics_for_custom_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/custom-metrics/{id}/metrics",
            summary="Get Metrics for Custom Metric",
            description="Get all metrics for the given custom metric ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_custom_metric_metrics = _deprecated_alias(
        "get_custom_metric_metrics", "get_metrics_for_custom_metric"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_properties_for_metric(
        self,
        id: Annotated[str, Field(description="The ID of the metric")],
        *,
        additional_fields_metric_property: Annotated[
            list[Literal["sample_values"]] | None,
            Field(
                description="Request additional fields not included by default in the response. Supported values: 'sample_values'"
            ),
        ] = None,
        fields_metric_property: Annotated[
            list[_MetricPropertyFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetMetricPropertyResponseCollection | _D:
        """Get Properties for Metric.

        Get the metric properties for the given metric ID.

        Scopes: `metrics:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/metrics/{_path_segment(id)}/metric-properties"
        params: dict[str, Any] = {}
        if additional_fields_metric_property is not None:
            params["additional-fields[metric-property]"] = ",".join(
                str(_x) for _x in additional_fields_metric_property
            )
        if fields_metric_property is not None:
            params["fields[metric-property]"] = ",".join(
                str(_x) for _x in fields_metric_property
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetMetricPropertyResponseCollection | _D",
            _to_response(
                GetMetricPropertyResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_properties_for_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metrics/{id}/metric-properties",
            summary="Get Properties for Metric",
            description="Get the metric properties for the given metric ID.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    get_metric_metric_properties = _deprecated_alias(
        "get_metric_metric_properties", "get_properties_for_metric"
    )
    get_metric_properties = _deprecated_alias(
        "get_metric_properties", "get_properties_for_metric"
    )

    async def get_property_ids_for_metric(
        self,
        id: Annotated[str, Field(description="The ID of the metric")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetMetricPropertiesRelationshipsResponseCollection | _D:
        """Get Property IDs for Metric.

        Get the IDs of metric properties for the given metric.

        Scopes: `metrics:read`.
        Rate limit: Burst: 1/s · Steady: 15/m.
        """
        path = f"/api/metrics/{_path_segment(id)}/relationships/metric-properties"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetMetricPropertiesRelationshipsResponseCollection | _D",
            _to_response(
                GetMetricPropertiesRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_property_ids_for_metric,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/metrics/{id}/relationships/metric-properties",
            summary="Get Property IDs for Metric",
            description="Get the IDs of metric properties for the given metric.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    get_metric_relationships_metric_properties = _deprecated_alias(
        "get_metric_relationships_metric_properties", "get_property_ids_for_metric"
    )
    get_metric_relationships_properties = _deprecated_alias(
        "get_metric_relationships_properties", "get_property_ids_for_metric"
    )

    @requires_dict_responses_for_sparse_fields
    async def query_metric_aggregates(
        self,
        body: MetricAggregateQuery | dict[str, Any] | None = None,
        *,
        attributes: QueryMetricAggregatesAttributes
        | MetricAggregateQueryAttributes
        | None = None,
        fields_metric_aggregate: Annotated[
            list[Literal["data", "dates", "id"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostMetricAggregateResponse | _D | None:
        """Query Metric Aggregates.

        Query and aggregate event data associated with a metric, including native Klaviyo metrics, integration-specific metrics, and custom events (not to be confused with custom metrics, which are not supported at this time). Queries must be passed in the JSON body of your `POST` request.

        Scopes: `metrics:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/metric-aggregates"
        params: dict[str, Any] = {}
        if fields_metric_aggregate is not None:
            params["fields[metric-aggregate]"] = ",".join(
                str(_x) for _x in fields_metric_aggregate
            )
        payload = _build_body(
            MetricAggregateQuery,
            body,
            resource_type="metric-aggregate",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostMetricAggregateResponse | _D | None",
            _to_response(
                PostMetricAggregateResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        query_metric_aggregates,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/metric-aggregates",
            summary="Query Metric Aggregates",
            description="Query and aggregate event data associated with a metric, including native Klaviyo metrics, integration-specific metrics, and custom events (not to be confused with custom metrics, which are not supported at this time). Queries must be passed in the JSON body of your `POST` request.\n\nTo request campaign and flow performance data that matches the data shown in Klaviyo's UI, we recommend the Reporting API.\n\nResults can be filtered and grouped by time, event, or profile dimensions.\n\nTo learn more about how to use this endpoint, check out our new Using the Query Metric Aggregates Endpoint guide.\n\nFor a comprehensive list of request body parameters, native Klaviyo metrics, and their associated attributes for grouping and filtering, please refer to the metrics attributes guide.",
            scopes=("metrics:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_metric_aggregate = _deprecated_alias(
        "create_metric_aggregate", "query_metric_aggregates"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_custom_metric(
        self,
        id: Annotated[str, Field(description="The ID of the custom metric")],
        body: CustomMetricPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateCustomMetricAttributes
        | CustomMetricPartialUpdateQueryAttributes
        | None = None,
        fields_custom_metric: Annotated[
            list[_CustomMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchCustomMetricResponse | _D | None:
        """Update Custom Metric.

        Update a custom metric with the given custom metric ID.

        Scopes: `metrics:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/custom-metrics/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_custom_metric is not None:
            params["fields[custom-metric]"] = ",".join(
                str(_x) for _x in fields_custom_metric
            )
        payload = _build_body(
            CustomMetricPartialUpdateQuery,
            body,
            resource_type="custom-metric",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchCustomMetricResponse | _D | None",
            _to_response(
                PatchCustomMetricResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_custom_metric,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/custom-metrics/{id}",
            summary="Update Custom Metric",
            description="Update a custom metric with the given custom metric ID.",
            scopes=("metrics:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_mapped_metric(
        self,
        id: Annotated[
            Literal[
                "added_to_cart",
                "cancelled_sales",
                "ordered_product",
                "refunded_sales",
                "revenue",
                "started_checkout",
                "viewed_product",
            ],
            Field(description="The type of mapping."),
        ],
        body: MappedMetricPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        relationships: UpdateMappedMetricRelationships | None = None,
        fields_mapped_metric: Annotated[
            list[_MappedMetricFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchMappedMetricResponse | _D | None:
        """Update Mapped Metric.

        Update the mapped metric with the given ID.

        Scopes: `metrics:write`.
        Rate limit: Burst: 1/s · Steady: 15/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/mapped-metrics/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_mapped_metric is not None:
            params["fields[mapped-metric]"] = ",".join(
                str(_x) for _x in fields_mapped_metric
            )
        payload = _build_body(
            MappedMetricPartialUpdateQuery,
            body,
            resource_type="mapped-metric",
            path_id=id,
            relationships=relationships,
            relationship_spec={
                "metric": ("metric", "metric", False),
                "custom-metric": ("custom-metric", "custom-metric", False),
            },
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchMappedMetricResponse | _D | None",
            _to_response(
                PatchMappedMetricResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_mapped_metric,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/mapped-metrics/{id}",
            summary="Update Mapped Metric",
            description="Update the mapped metric with the given ID.",
            scopes=("metrics:write",),
            rate_limits=("Burst: 1/s", "Steady: 15/m"),
        ),
    )
