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
    FormCreateQuery,
    FormCreateQueryAttributes,
    FormPartialUpdateQuery,
    FormPartialUpdateQueryAttributes,
    FormPublishJobCreateQuery,
    FormResponseResource,
    FormUnpublishJobCreateQuery,
    FormVersionResourceIdentifier,
    FormVersionResponseResource,
    GetEncodedFormResponse,
    GetFormResponse,
    GetFormResponseCollection,
    GetFormVersionFormRelationshipResponse,
    GetFormVersionResponse,
    GetFormVersionResponseCollection,
    GetFormVersionsRelationshipsResponseCollection,
    PatchEncodedFormResponse,
    PostEncodedFormResponse,
    PostFormPublishJobResponse,
    PostFormUnpublishJobResponse,
)

from .params import (
    CreateFormAttributes,
    PublishFormRelationships,
    UnpublishFormRelationships,
    UpdateFormAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport

_FormFields = Literal[
    "ab_test",
    "created_at",
    "definition",
    "definition.versions",
    "id",
    "name",
    "status",
    "updated_at",
]
_FormVersionFields = Literal[
    "ab_test",
    "ab_test.variation_name",
    "created_at",
    "form_type",
    "id",
    "status",
    "updated_at",
    "variation_name",
]


class AsyncForms(Generic[_D]):
    """Klaviyo Forms endpoints. Accessed as `client.Forms` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_form(
        self,
        body: FormCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateFormAttributes | FormCreateQueryAttributes | None = None,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostEncodedFormResponse | _D | None:
        """Create Form.

        Create a new form.

        Scopes: `forms:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/forms"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        payload = _build_body(
            FormCreateQuery,
            body,
            resource_type="form",
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostEncodedFormResponse | _D | None",
            _to_response(
                PostEncodedFormResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        create_form,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/forms",
            summary="Create Form",
            description="Create a new form.",
            scopes=("forms:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    async def delete_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Delete Form.

        Delete a given form.

        Scopes: `forms:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/forms/{_path_segment(id)}"
        await self._t.request("DELETE", path, options=request_options)
        return None

    setattr(
        delete_form,
        "__metadata__",
        EndpointMeta(
            method="DELETE",
            path="/api/forms/{id}",
            summary="Delete Form",
            description="Delete a given form.",
            scopes=("forms:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetEncodedFormResponse | _D:
        """Get Form.

        Get the form with the given ID.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/forms/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetEncodedFormResponse | _D",
            _to_response(
                GetEncodedFormResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_form,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/forms/{id}",
            summary="Get Form",
            description="Get the form with the given ID.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_form_for_form_version(
        self,
        id: Annotated[str, Field(description="The ID of the form version")],
        *,
        fields_form: Annotated[
            list[Literal["ab_test", "created_at", "id", "name", "status", "updated_at"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFormResponse | _D | None:
        """Get Form for Form Version.

        Get the form associated with the given form version.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/form-versions/{_path_segment(id)}/form"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFormResponse | _D | None",
            _to_response(
                GetFormResponse, raw, return_dict=self._return_dict, nullable=True
            ),
        )

    setattr(
        get_form_for_form_version,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/form-versions/{id}/form",
            summary="Get Form for Form Version",
            description="Get the form associated with the given form version.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_form_version_form = _deprecated_alias(
        "get_form_version_form", "get_form_for_form_version"
    )

    async def get_form_id_for_form_version(
        self,
        id: Annotated[str, Field(description="The ID of the form version")],
        *,
        request_options: RequestOptions | None = None,
    ) -> GetFormVersionFormRelationshipResponse | _D | None:
        """Get Form ID for Form Version.

        Get the ID of the form associated with the given form version.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/form-versions/{_path_segment(id)}/relationships/form"
        raw = await self._t.request("GET", path, options=request_options)
        return cast(
            "GetFormVersionFormRelationshipResponse | _D | None",
            _to_response(
                GetFormVersionFormRelationshipResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        get_form_id_for_form_version,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/form-versions/{id}/relationships/form",
            summary="Get Form ID for Form Version",
            description="Get the ID of the form associated with the given form version.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    get_form_version_relationships_form = _deprecated_alias(
        "get_form_version_relationships_form", "get_form_id_for_form_version"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_form_version(
        self,
        id: Annotated[str, Field(description="The ID of the form version")],
        *,
        fields_form_version: Annotated[
            list[_FormVersionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_form: Annotated[
            list[Literal["ab_test", "created_at", "id", "name", "status", "updated_at"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["form"]] | None, Field(description="Include related form.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFormVersionResponse | _D:
        """Get Form Version.

        Get the form version with the given ID.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/form-versions/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_form_version is not None:
            params["fields[form-version]"] = ",".join(
                str(_x) for _x in fields_form_version
            )
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFormVersionResponse | _D",
            _to_response(
                GetFormVersionResponse,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    setattr(
        get_form_version,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/form-versions/{id}",
            summary="Get Form Version",
            description="Get the form version with the given ID.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    @requires_dict_responses_for_sparse_fields
    async def get_forms(
        self,
        *,
        fields_form: Annotated[
            list[Literal["ab_test", "created_at", "id", "name", "status", "updated_at"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `ab_test`: `equals` (boolean) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'live'`, `'draft'`)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFormResponseCollection | _D:
        """Get Forms.

        Get all forms in an account.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/forms"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFormResponseCollection | _D",
            _to_response(
                GetFormResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_forms(
        self,
        *,
        fields_form: Annotated[
            list[Literal["ab_test", "created_at", "id", "name", "status", "updated_at"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `ab_test`: `equals` (boolean) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'live'`, `'draft'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFormResponseCollection | _D]:
        """Iterate every page of `/api/forms`, calling `get_forms`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_forms(
                fields_form=fields_form,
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

    async def iter_forms_items(
        self,
        *,
        fields_form: Annotated[
            list[Literal["ab_test", "created_at", "id", "name", "status", "updated_at"]]
            | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `ab_test`: `equals` (boolean) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'live'`, `'draft'`)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FormResponseResource | _D]:
        """Iterate every resource of `/api/forms`, across pages: the
        items of each page `iter_forms` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_forms`).
        """
        async for page in self.iter_forms(
            fields_form=fields_form,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_forms,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/forms",
            summary="Get Forms",
            description="Get all forms in an account.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "id": {"operators": ["any", "equals"]},
                "name": {"operators": ["any", "contains", "equals"]},
                "ab_test": {"operators": ["equals"], "type": "bool"},
                "updated_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "created_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "status": {"operators": ["equals"], "enum": ["live", "draft"]},
            },
        ),
    )

    async def get_version_ids_for_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `form_type`: `any`, `equals` (allowed values: `'popup'`, `'embed'`, `'full_page'`, `'flyout'`, `'banner'`) `status`: `equals` (allowed values: `'live'`, `'draft'`) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFormVersionsRelationshipsResponseCollection | _D:
        """Get Version IDs for Form.

        Get the IDs of the form versions for the given form.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/forms/{_path_segment(id)}/relationships/form-versions"
        params: dict[str, Any] = {}
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFormVersionsRelationshipsResponseCollection | _D",
            _to_response(
                GetFormVersionsRelationshipsResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_version_ids_for_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `form_type`: `any`, `equals` (allowed values: `'popup'`, `'embed'`, `'full_page'`, `'flyout'`, `'banner'`) `status`: `equals` (allowed values: `'live'`, `'draft'`) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFormVersionsRelationshipsResponseCollection | _D]:
        """Iterate every page of `/api/forms/{id}/relationships/form-versions`, calling `get_version_ids_for_form`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_version_ids_for_form(
                id=id,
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

    async def iter_version_ids_for_form_items(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `form_type`: `any`, `equals` (allowed values: `'popup'`, `'embed'`, `'full_page'`, `'flyout'`, `'banner'`) `status`: `equals` (allowed values: `'live'`, `'draft'`) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FormVersionResourceIdentifier | _D]:
        """Iterate every resource of `/api/forms/{id}/relationships/form-versions`, across pages: the
        items of each page `iter_version_ids_for_form` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_version_ids_for_form`).
        """
        async for page in self.iter_version_ids_for_form(
            id=id,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_version_ids_for_form,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/forms/{id}/relationships/form-versions",
            summary="Get Version IDs for Form",
            description="Get the IDs of the form versions for the given form.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "form_type": {
                    "operators": ["any", "equals"],
                    "enum": ["popup", "embed", "full_page", "flyout", "banner"],
                },
                "status": {"operators": ["equals"], "enum": ["live", "draft"]},
                "updated_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "created_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_form_relationships_form_versions = _deprecated_alias(
        "get_form_relationships_form_versions", "get_version_ids_for_form"
    )
    get_form_relationships_versions = _deprecated_alias(
        "get_form_relationships_versions", "get_version_ids_for_form"
    )

    @requires_dict_responses_for_sparse_fields
    async def get_versions_for_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        fields_form_version: Annotated[
            list[_FormVersionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `form_type`: `any`, `equals` (allowed values: `'popup'`, `'embed'`, `'full_page'`, `'flyout'`, `'banner'`) `status`: `equals` (allowed values: `'live'`, `'draft'`) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_cursor: Annotated[
            str | None,
            Field(
                description="Cursor returned in the previous response's `links.next`; supply to fetch the next page of results."
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetFormVersionResponseCollection | _D:
        """Get Versions for Form.

        Get the form versions for the given form.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/forms/{_path_segment(id)}/form-versions"
        params: dict[str, Any] = {}
        if fields_form_version is not None:
            params["fields[form-version]"] = ",".join(
                str(_x) for _x in fields_form_version
            )
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if page_cursor is not None:
            params["page[cursor]"] = page_cursor
        if page_size is not None:
            params["page[size]"] = page_size
        if sort is not None:
            params["sort"] = sort
        raw = await self._t.request(
            "GET", path, params=params or None, options=request_options
        )
        return cast(
            "GetFormVersionResponseCollection | _D",
            _to_response(
                GetFormVersionResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_versions_for_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        fields_form_version: Annotated[
            list[_FormVersionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `form_type`: `any`, `equals` (allowed values: `'popup'`, `'embed'`, `'full_page'`, `'flyout'`, `'banner'`) `status`: `equals` (allowed values: `'live'`, `'draft'`) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[GetFormVersionResponseCollection | _D]:
        """Iterate every page of `/api/forms/{id}/form-versions`, calling `get_versions_for_form`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_versions_for_form(
                id=id,
                fields_form_version=fields_form_version,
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

    async def iter_versions_for_form_items(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        fields_form_version: Annotated[
            list[_FormVersionFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `form_type`: `any`, `equals` (allowed values: `'popup'`, `'embed'`, `'full_page'`, `'flyout'`, `'banner'`) `status`: `equals` (allowed values: `'live'`, `'draft'`) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time)"
            ),
        ] = None,
        page_size: Annotated[
            int | None, Field(description="Default: 20. Min: 1. Max: 100.")
        ] = None,
        sort: Annotated[
            Literal["created_at", "-created_at", "updated_at", "-updated_at"] | None,
            Field(
                description="Sort results by attribute. Prefix with `-` for descending order."
            ),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> AsyncIterator[FormVersionResponseResource | _D]:
        """Iterate every resource of `/api/forms/{id}/form-versions`, across pages: the
        items of each page `iter_versions_for_form` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_versions_for_form`).
        """
        async for page in self.iter_versions_for_form(
            id=id,
            fields_form_version=fields_form_version,
            filter=filter,
            page_size=page_size,
            sort=sort,
            request_options=request_options,
        ):
            for item in _page_items(page):
                yield item

    setattr(
        get_versions_for_form,
        "__metadata__",
        EndpointMeta(
            method="GET",
            path="/api/forms/{id}/form-versions",
            summary="Get Versions for Form",
            description="Get the form versions for the given form.",
            scopes=("forms:read",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
            filter_schema={
                "form_type": {
                    "operators": ["any", "equals"],
                    "enum": ["popup", "embed", "full_page", "flyout", "banner"],
                },
                "status": {"operators": ["equals"], "enum": ["live", "draft"]},
                "updated_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
                "created_at": {
                    "operators": [
                        "greater-or-equal",
                        "greater-than",
                        "less-or-equal",
                        "less-than",
                    ],
                    "type": "datetime",
                },
            },
        ),
    )

    get_form_form_versions = _deprecated_alias(
        "get_form_form_versions", "get_versions_for_form"
    )
    get_form_versions = _deprecated_alias("get_form_versions", "get_versions_for_form")

    @requires_dict_responses_for_sparse_fields
    async def publish_form(
        self,
        body: FormPublishJobCreateQuery | dict[str, Any] | None = None,
        *,
        relationships: PublishFormRelationships | None = None,
        fields_form_publish_job: Annotated[
            list[Literal["created_at", "id", "status"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFormPublishJobResponse | _D | None:
        """Publish Form.

        Publish the draft version of a form.

        Scopes: `forms:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/form-publish-jobs"
        params: dict[str, Any] = {}
        if fields_form_publish_job is not None:
            params["fields[form-publish-job]"] = ",".join(
                str(_x) for _x in fields_form_publish_job
            )
        payload = _build_body(
            FormPublishJobCreateQuery,
            body,
            resource_type="form-publish-job",
            relationships=relationships,
            relationship_spec={"form": ("form", "form", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFormPublishJobResponse | _D | None",
            _to_response(
                PostFormPublishJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        publish_form,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/form-publish-jobs",
            summary="Publish Form",
            description="Publish the draft version of a form.\n\nThe publish completes synchronously; the returned job resource cannot be retrieved afterwards. Forms with a draft A/B test are not supported and must be published from the form editor.",
            scopes=("forms:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_form_publish_job = _deprecated_alias(
        "create_form_publish_job", "publish_form"
    )

    @requires_dict_responses_for_sparse_fields
    async def unpublish_form(
        self,
        body: FormUnpublishJobCreateQuery | dict[str, Any] | None = None,
        *,
        relationships: UnpublishFormRelationships | None = None,
        fields_form_unpublish_job: Annotated[
            list[Literal["created_at", "id", "status"]] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostFormUnpublishJobResponse | _D | None:
        """Unpublish Form.

        Unpublish the live version of a form.

        Scopes: `forms:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `relationships=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/form-unpublish-jobs"
        params: dict[str, Any] = {}
        if fields_form_unpublish_job is not None:
            params["fields[form-unpublish-job]"] = ",".join(
                str(_x) for _x in fields_form_unpublish_job
            )
        payload = _build_body(
            FormUnpublishJobCreateQuery,
            body,
            resource_type="form-unpublish-job",
            relationships=relationships,
            relationship_spec={"form": ("form", "form", False)},
            required=True,
        )
        raw = await self._t.request(
            "POST", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PostFormUnpublishJobResponse | _D | None",
            _to_response(
                PostFormUnpublishJobResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        unpublish_form,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/form-unpublish-jobs",
            summary="Unpublish Form",
            description="Unpublish the live version of a form.\n\nThe unpublish completes synchronously; the returned job resource cannot be retrieved afterwards. Forms with a live A/B test are not supported and must be unpublished from the form editor.",
            scopes=("forms:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_form_unpublish_job = _deprecated_alias(
        "create_form_unpublish_job", "unpublish_form"
    )

    @requires_dict_responses_for_sparse_fields
    async def update_form(
        self,
        id: Annotated[str, Field(description="The ID of the form.")],
        body: FormPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateFormAttributes
        | FormPartialUpdateQueryAttributes
        | None = None,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchEncodedFormResponse | _D | None:
        """Update Form.

        Update a form.

        Scopes: `forms:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`. `data.id` comes from the
        `id` argument.
        """
        path = f"/api/forms/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        payload = _build_body(
            FormPartialUpdateQuery,
            body,
            resource_type="form",
            path_id=id,
            attributes=attributes,
            required=True,
        )
        raw = await self._t.request(
            "PATCH", path, params=params or None, json=payload, options=request_options
        )
        return cast(
            "PatchEncodedFormResponse | _D | None",
            _to_response(
                PatchEncodedFormResponse,
                raw,
                return_dict=self._return_dict,
                nullable=True,
            ),
        )

    setattr(
        update_form,
        "__metadata__",
        EndpointMeta(
            method="PATCH",
            path="/api/forms/{id}",
            summary="Update Form",
            description="Update a form.\n\nOnly submitted attributes change, and `definition` replaces the stored definition. Live versions and form lifecycle fields cannot be edited.",
            scopes=("forms:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
