# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, AsyncIterator, Generic, Literal, TYPE_CHECKING, cast

from typing_extensions import Annotated
from pydantic import Field

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import (
    _next_cursor,
    _page_items,
    _path_segment,
    _to_response,
    requires_dict_responses_for_sparse_fields,
)
from klaviyo_api._endpoint_meta import EndpointMeta
from klaviyo_api._filter_builder import FilterBuilder, _filter_value

from .models import (
    ExperimentDetailResponseDataWrapper,
    ExperimentResponseData,
    ExperimentResponseDataListWrapper,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_BETA_REVISION = "2026-10-15.pre"


class AsyncExperiments(Generic[_D]):
    """Klaviyo Experiments endpoints (BETA). Accessed as `client.beta.Experiments` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_experiment(
        self,
        id: str,
        *,
        fields_experiment: Annotated[
            list[
                Literal[
                    "ended_at",
                    "experiment_type",
                    "id",
                    "name",
                    "results",
                    "results.end_reason",
                    "results.winning_variation",
                    "started_at",
                    "status",
                    "variations",
                    "winning_metric",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> ExperimentDetailResponseDataWrapper | _D:
        """Get Experiment.

        Get an experiment by ID, including its variations and any results. Use the experiment `id` returned by Get Experiments.

        Scopes: `experiments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/experiments/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_experiment is not None:
            params["fields[experiment]"] = ",".join(str(_x) for _x in fields_experiment)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ExperimentDetailResponseDataWrapper | _D",
            _to_response(
                ExperimentDetailResponseDataWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_experiment,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/experiments/{id}",
            summary="Get Experiment",
            description="Get an experiment by ID, including its variations and any results. Use the experiment `id` returned by Get Experiments.\n\nThis beta includes push and WhatsApp tests in flows. Where enabled, it also includes push campaign tests created in the Klaviyo UI. Email and SMS tests and push tests created through the Campaigns API are not yet fully available. Form A/B tests are not included.",
            scopes=("experiments:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_experiments(
        self,
        *,
        fields_experiment: Annotated[
            list[
                Literal[
                    "ended_at",
                    "experiment_type",
                    "id",
                    "name",
                    "started_at",
                    "status",
                    "winning_metric",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `status`: `any`, `equals` (allowed values: `'draft'`, `'live'`, `'completed'`, `'canceled'`) `experiment_type`: `any`, `equals` (allowed values: `'email_content'`, `'email_send_time'`, `'sms_content'`, `'sms_send_time'`, `'push_content'`, `'push_send_time'`, `'whatsapp_content'`) `flow-action`: `has` `campaign-message`: `has`"
            ),
        ] = None,
        page_cursor: Annotated[str | None, Field(description="Page cursor")] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Literal["id", "-id", "started_at", "-started_at", "ended_at", "-ended_at"]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> ExperimentResponseDataListWrapper | _D:
        """Get Experiments.

        List A/B tests for flows and campaigns, including drafts and canceled tests. Use each experiment's `id` to get its variations and results.

        Scopes: `experiments:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/experiments"
        params: dict[str, Any] = {}
        if fields_experiment is not None:
            params["fields[experiment]"] = ",".join(str(_x) for _x in fields_experiment)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "ExperimentResponseDataListWrapper | _D",
            _to_response(
                ExperimentResponseDataListWrapper,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_experiments(
        self,
        *,
        fields_experiment: Annotated[
            list[
                Literal[
                    "ended_at",
                    "experiment_type",
                    "id",
                    "name",
                    "started_at",
                    "status",
                    "winning_metric",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `status`: `any`, `equals` (allowed values: `'draft'`, `'live'`, `'completed'`, `'canceled'`) `experiment_type`: `any`, `equals` (allowed values: `'email_content'`, `'email_send_time'`, `'sms_content'`, `'sms_send_time'`, `'push_content'`, `'push_send_time'`, `'whatsapp_content'`) `flow-action`: `has` `campaign-message`: `has`"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Literal["id", "-id", "started_at", "-started_at", "ended_at", "-ended_at"]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ExperimentResponseDataListWrapper | _D]:
        """Iterate every page of `/api/experiments`, calling `get_experiments`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_experiments(
                fields_experiment=fields_experiment,
                filter=filter,
                page_size=page_size,
                sort=sort,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_experiments_items(
        self,
        *,
        fields_experiment: Annotated[
            list[
                Literal[
                    "ended_at",
                    "experiment_type",
                    "id",
                    "name",
                    "started_at",
                    "status",
                    "winning_metric",
                ]
            ]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `name`: `contains` (string) `status`: `any`, `equals` (allowed values: `'draft'`, `'live'`, `'completed'`, `'canceled'`) `experiment_type`: `any`, `equals` (allowed values: `'email_content'`, `'email_send_time'`, `'sms_content'`, `'sms_send_time'`, `'push_content'`, `'push_send_time'`, `'whatsapp_content'`) `flow-action`: `has` `campaign-message`: `has`"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Literal["id", "-id", "started_at", "-started_at", "ended_at", "-ended_at"]
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[ExperimentResponseData | _D]:
        """Iterate every resource of `/api/experiments`, across pages: the
        items of each page `iter_experiments` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_experiments`).
        """
        async for page in self.iter_experiments(
            fields_experiment=fields_experiment,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_experiments,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/experiments",
            summary="Get Experiments",
            description='List A/B tests for flows and campaigns, including drafts and canceled tests. Use each experiment\'s `id` to get its variations and results.\n\nUse `any` to match multiple values for `status` or `experiment_type`. Combine filters with `and`, for example `and(has(flow-action),any(status,["live","completed"]))`. Follow `links.next` to get the next page.\n\nThis beta includes push and WhatsApp tests in flows. Where enabled, it also includes push campaign tests created in the Klaviyo UI. Email and SMS tests and push tests created through the Campaigns API are not yet fully available. Form A/B tests are not included. An empty page does not mean the account has no A/B tests.',
            scopes=("experiments:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
            filter_schema={
                "name": {"operators": ["contains"]},
                "status": {
                    "operators": ["equals"],
                    "enum": ["draft", "live", "completed", "canceled"],
                },
                "experiment_type": {
                    "operators": ["equals"],
                    "enum": [
                        "email_content",
                        "email_send_time",
                        "sms_content",
                        "sms_send_time",
                        "push_content",
                        "push_send_time",
                        "whatsapp_content",
                    ],
                },
                "flow-action": {"operators": ["has"]},
                "campaign-message": {"operators": ["has"]},
            },
        ),
    )
