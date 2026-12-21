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
    FormPublishJobCreateQuery,
    FormUnpublishJobCreateQuery,
    GetPolymorphicFormResponse,
    GetPolymorphicFormResponseCollection,
    PatchPolymorphicFormResponse,
    PolymorphicFormCreateQuery,
    PolymorphicFormCreateQueryAttributes,
    PolymorphicFormPartialUpdateQuery,
    PolymorphicFormPartialUpdateQueryAttributes,
    PolymorphicFormResponseResource,
    PostFormPublishJobResponse,
    PostFormUnpublishJobResponse,
    PostPolymorphicFormResponse,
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
    "definition.type",
    "definition.versions",
    "id",
    "name",
    "status",
    "updated_at",
]
_TagFields = Literal["id", "name"]

_BETA_REVISION = "2026-10-15.pre"


class AsyncForms(Generic[_D]):
    """Klaviyo Forms endpoints (BETA). Accessed as `client.beta.Forms` on `AsyncKlaviyoClient`. Every call sends revision `2026-10-15.pre`, whatever `revision=` the client has."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    @requires_dict_responses_for_sparse_fields
    async def create_form(
        self,
        body: PolymorphicFormCreateQuery | dict[str, Any] | None = None,
        *,
        attributes: CreateFormAttributes
        | PolymorphicFormCreateQueryAttributes
        | None = None,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PostPolymorphicFormResponse | _D | None:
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
            PolymorphicFormCreateQuery,
            body,
            resource_type="form",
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
            "PostPolymorphicFormResponse | _D | None",
            _to_response(
                PostPolymorphicFormResponse,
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

    @requires_dict_responses_for_sparse_fields
    async def get_form(
        self,
        id: Annotated[str, Field(description="The ID of the form")],
        *,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        include: Annotated[
            list[Literal["tags"]] | None, Field(description="Include related tags.")
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> GetPolymorphicFormResponse | _D:
        """Get Form.

        Get the form with the given ID.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = f"/api/forms/{_path_segment(id)}"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
        raw = await self._t.request(
            "GET",
            path,
            params=params or None,
            revision=_BETA_REVISION,
            options=request_options,
        )
        return cast(
            "GetPolymorphicFormResponse | _D",
            _to_response(
                GetPolymorphicFormResponse,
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
    async def get_forms(
        self,
        *,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `ab_test`: `equals` (boolean) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'live'`, `'draft'`) `channel_type`: `equals` (allowed values: `'web'`, `'in-app'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["tags"]] | None, Field(description="Include related tags.")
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
    ) -> GetPolymorphicFormResponseCollection | _D:
        """Get Forms.

        Get all Web and In-App forms in an account.

        Scopes: `forms:read`.
        Rate limit: Burst: 3/s · Steady: 60/m.
        """
        path = "/api/forms"
        params: dict[str, Any] = {}
        if fields_form is not None:
            params["fields[form]"] = ",".join(str(_x) for _x in fields_form)
        if fields_tag is not None:
            params["fields[tag]"] = ",".join(str(_x) for _x in fields_tag)
        if filter is not None:
            params["filter"] = _filter_value(filter)
        if include is not None:
            params["include"] = ",".join(str(_x) for _x in include)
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
            "GetPolymorphicFormResponseCollection | _D",
            _to_response(
                GetPolymorphicFormResponseCollection,
                raw,
                return_dict=self._return_dict,
                nullable=False,
            ),
        )

    async def iter_forms(
        self,
        *,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `ab_test`: `equals` (boolean) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'live'`, `'draft'`) `channel_type`: `equals` (allowed values: `'web'`, `'in-app'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["tags"]] | None, Field(description="Include related tags.")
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
    ) -> AsyncIterator[GetPolymorphicFormResponseCollection | _D]:
        """Iterate every page of `/api/forms`, calling `get_forms`
        with each page's cursor. Pages are typed models, or dicts with
        `dict_responses=True`.
        """
        cursor: str | None = None
        while True:
            page = await self.get_forms(
                fields_form=fields_form,
                fields_tag=fields_tag,
                filter=filter,
                include=include,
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
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        fields_tag: Annotated[
            list[_TagFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        filter: Annotated[
            str | FilterBuilder | None,
            Field(
                description="Allowed field(s)/operator(s): `id`: `any`, `equals` (string) `name`: `any`, `contains`, `equals` (string) `ab_test`: `equals` (boolean) `updated_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `created_at`: `greater-or-equal`, `greater-than`, `less-or-equal`, `less-than` (date-time) `status`: `equals` (allowed values: `'live'`, `'draft'`) `channel_type`: `equals` (allowed values: `'web'`, `'in-app'`)"
            ),
        ] = None,
        include: Annotated[
            list[Literal["tags"]] | None, Field(description="Include related tags.")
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
    ) -> AsyncIterator[PolymorphicFormResponseResource | _D]:
        """Iterate every resource of `/api/forms`, across pages: the
        items of each page `iter_forms` yields. With `inline_includes=True`
        each item carries its related resources; otherwise a page's
        `included` isn't reachable from here (use `iter_forms`).
        """
        async for page in self.iter_forms(
            fields_form=fields_form,
            fields_tag=fields_tag,
            filter=filter,
            include=include,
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
            description="Get all Web and In-App forms in an account.",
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
                "channel_type": {"operators": ["equals"], "enum": ["web", "in-app"]},
            },
        ),
    )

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
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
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
            "POST",
            path,
            params=params or None,
            json=payload,
            revision=_BETA_REVISION,
            options=request_options,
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
        body: PolymorphicFormPartialUpdateQuery | dict[str, Any] | None = None,
        *,
        attributes: UpdateFormAttributes
        | PolymorphicFormPartialUpdateQueryAttributes
        | None = None,
        fields_form: Annotated[
            list[_FormFields] | None,
            Field(description="Return only a subset of fields in the response."),
        ] = None,
        request_options: RequestOptions | None = None,
    ) -> PatchPolymorphicFormResponse | _D | None:
        """Update Form.

        Update a form's name or complete editable definition.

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
            PolymorphicFormPartialUpdateQuery,
            body,
            resource_type="form",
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
            "PatchPolymorphicFormResponse | _D | None",
            _to_response(
                PatchPolymorphicFormResponse,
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
            description="Update a form's name or complete editable definition.\n\nOnly name and definition may be supplied. Omitted attributes retain their values. The channel, version IDs, and live versions cannot change. Omitted editable entities are deleted from a supplied definition. A definition from an earlier GET can overwrite subsequent edits; this endpoint does not provide optimistic concurrency checks.",
            scopes=("forms:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )
