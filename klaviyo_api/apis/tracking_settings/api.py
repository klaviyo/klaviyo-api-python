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
    GetTrackingSettingResponse,
    GetTrackingSettingResponseCollection,
    PatchTrackingSettingResponse,
    TrackingSettingPartialUpdateQuery,
    TrackingSettingPartialUpdateQueryAttributes,
    TrackingSettingResponseResource,
)

from .params import (
    UpdateTrackingSettingAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_TrackingSettingFields = Literal[
    "auto_add_parameters",
    "custom_parameters",
    "id",
    "utm_campaign",
    "utm_campaign.campaign",
    "utm_campaign.campaign.type",
    "utm_campaign.campaign.value",
    "utm_campaign.flow",
    "utm_campaign.flow.type",
    "utm_campaign.flow.value",
    "utm_id",
    "utm_id.campaign",
    "utm_id.campaign.type",
    "utm_id.campaign.value",
    "utm_id.flow",
    "utm_id.flow.type",
    "utm_id.flow.value",
    "utm_medium",
    "utm_medium.campaign",
    "utm_medium.campaign.type",
    "utm_medium.campaign.value",
    "utm_medium.flow",
    "utm_medium.flow.type",
    "utm_medium.flow.value",
    "utm_source",
    "utm_source.campaign",
    "utm_source.campaign.type",
    "utm_source.campaign.value",
    "utm_source.flow",
    "utm_source.flow.type",
    "utm_source.flow.value",
    "utm_term",
    "utm_term.campaign",
    "utm_term.campaign.type",
    "utm_term.campaign.value",
    "utm_term.flow",
    "utm_term.flow.type",
    "utm_term.flow.value",
]


class AsyncTrackingSettings(Generic[_D]):
    """Klaviyo TrackingSettings endpoints. Accessed as `client.TrackingSettings` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def get_tracking_setting(
        self,
        id: Annotated[
            str, Field(description="The id of the tracking setting (account ID).")
        ],
        *,
        fields_tracking_setting: Annotated[
            list[_TrackingSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTrackingSettingResponse | _D:
        """Get Tracking Setting.

        Get the UTM tracking setting with the given account ID.

        Scopes: `tracking-settings:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = f"/api/tracking-settings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_tracking_setting is not None:
            params["fields[tracking-setting]"] = ",".join(
                str(_x) for _x in fields_tracking_setting
            )
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTrackingSettingResponse | _D",
            _to_response(
                GetTrackingSettingResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_tracking_setting,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tracking-settings/{id}",
            summary="Get Tracking Setting",
            description="Get the UTM tracking setting with the given account ID.\n\nMore information about UTM tracking settings can be found [here](https://help.klaviyo.com/hc/en-us/articles/115005247808).",
            scopes=("tracking-settings:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_tracking_settings(
        self,
        *,
        fields_tracking_setting: Annotated[
            list[_TrackingSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 1. Min: 1. Max: 1.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetTrackingSettingResponseCollection | _D:
        """Get Tracking Settings.

        Get all UTM tracking settings in an account. Returns an array with a single tracking setting.

        Scopes: `tracking-settings:read`.
        Rate limit: Burst: 10/s · Steady: 150/m.
        """
        path = "/api/tracking-settings"
        params: dict[str, Any] = {}
        if fields_tracking_setting is not None:
            params["fields[tracking-setting]"] = ",".join(
                str(_x) for _x in fields_tracking_setting
            )
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetTrackingSettingResponseCollection | _D",
            _to_response(
                GetTrackingSettingResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_tracking_settings(
        self,
        *,
        fields_tracking_setting: Annotated[
            list[_TrackingSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 1. Min: 1. Max: 1.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetTrackingSettingResponseCollection | _D]:
        """Iterate every page of `/api/tracking-settings`, calling `get_tracking_settings`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_tracking_settings(
                fields_tracking_setting=fields_tracking_setting,
                page_size=page_size,
                page_cursor=cursor,
                request_options=request_options,
            )
            yield page
            next_cursor = _next_cursor(page)
            if next_cursor is None or next_cursor == cursor:
                return
            cursor = next_cursor

    async def iter_tracking_settings_items(
        self,
        *,
        fields_tracking_setting: Annotated[
            list[_TrackingSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 1. Min: 1. Max: 1.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[TrackingSettingResponseResource | _D]:
        """Iterate every resource of `/api/tracking-settings`, across pages: the
        items of each page `iter_tracking_settings` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_tracking_settings`).
        """
        async for page in self.iter_tracking_settings(
            fields_tracking_setting=fields_tracking_setting,
            page_size=page_size,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_tracking_settings,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/tracking-settings",
            summary="Get Tracking Settings",
            description="Get all UTM tracking settings in an account. Returns an array with a single tracking setting.\n\nMore information about UTM tracking settings can be found [here](https://help.klaviyo.com/hc/en-us/articles/115005247808).",
            scopes=("tracking-settings:read",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def update_tracking_setting(
        self,
        id: Annotated[
            str, Field(description="The id of the tracking setting (account ID).")
        ],
        body: TrackingSettingPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateTrackingSettingAttributes
        | TrackingSettingPartialUpdateQueryAttributes
        | None = None,
        fields_tracking_setting: Annotated[
            list[_TrackingSettingFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchTrackingSettingResponse | _D | None:
        """Update Tracking Setting.

        Update the UTM tracking setting with the given account ID.

        Scopes: `tracking-settings:write`.
        Rate limit: Burst: 10/s · Steady: 150/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/tracking-settings/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_tracking_setting is not None:
            params["fields[tracking-setting]"] = ",".join(
                str(_x) for _x in fields_tracking_setting
            )
        payload = _build_body(
            TrackingSettingPartialUpdateQuery,
            body,
            resource_type="tracking-setting",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchTrackingSettingResponse | _D | None",
            _to_response(
                PatchTrackingSettingResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_tracking_setting,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/tracking-settings/{id}",
            summary="Update Tracking Setting",
            description="Update the UTM tracking setting with the given account ID.\n\nMore information about UTM tracking settings can be found [here](https://help.klaviyo.com/hc/en-us/articles/115005247808).",
            scopes=("tracking-settings:write",),
            rate_limits=("Burst: 10/s", "Steady: 150/m"),
        ),
    )
