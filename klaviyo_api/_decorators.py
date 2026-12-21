"""Cross-cutting decorators and helpers for endpoint methods.

Everything here except the two decorators is shared by both clients: the
sync client's `_sync_decorators` re-exports it.
"""

from __future__ import annotations

import copy
import functools
import re
import sys
import typing
import warnings
from contextvars import ContextVar
from typing import (
    Any,
    Awaitable,
    Callable,
    Literal,
    Mapping,
    Sequence,
    TypeVar,
    Union,
    get_args,
    get_origin,
)
from urllib.parse import parse_qs, quote, urlparse

from pydantic import BaseModel, TypeAdapter, ValidationError
from pydantic_core import to_jsonable_python
from typing_extensions import ParamSpec

from ._compat import accept_unknown_enum_values
from ._models import KlaviyoModel, UnknownVariant, parsing, strict_request
from ._types import RawResponse
from .exceptions import KlaviyoResponseValidationError


# `X | Y` syntax produces `types.UnionType` (PEP 604, Python 3.10+);
# `Union[X, Y]` produces `typing.Union`. `get_origin` returns the right
# one — we check both because codegen output uses the `X | None` form.
_UNION_ORIGINS: set[Any] = {Union}
if sys.version_info >= (3, 10):
    import types as _types

    _UNION_ORIGINS.add(_types.UnionType)

T = TypeVar("T")
P = ParamSpec("P")


def _static_literal_value(annotation: Any) -> Any:
    """Return the lone value if `annotation` is `Literal[X]` with one arg,
    else `None`. Walks `Annotated[Literal[...], ...]` to find the Literal.
    Used to detect JSON:API `type:` discriminator fields that have a
    Pydantic default but get dropped by `exclude_unset=True`."""
    # Unwrap Annotated[...] to get its first arg.
    origin = get_origin(annotation)
    if origin is typing.Annotated:
        annotation = get_args(annotation)[0]
        origin = get_origin(annotation)
    if origin is Literal:
        args = get_args(annotation)
        if len(args) == 1:
            return args[0]
    return None


def _unwrap_annotated(ann: Any) -> Any:
    """Strip `Annotated[X, ...]` and `T | None` (Optional) wrappers,
    returning the inner type. Unions with multiple non-None arms come
    back unchanged — callers can branch on `get_origin`."""
    if get_origin(ann) is typing.Annotated:
        ann = get_args(ann)[0]
    if get_origin(ann) in _UNION_ORIGINS:
        non_none = [a for a in get_args(ann) if a is not type(None)]
        if len(non_none) == 1:
            ann = non_none[0]
    return ann


def _as_model_class(ann: Any) -> type[BaseModel] | None:
    """If `ann` resolves to a single BaseModel subclass (possibly wrapped
    in `Annotated[...]` or `T | None`), return it. Returns `None` for
    Unions with multiple BaseModel arms — those need runtime disambiguation."""
    inner = _unwrap_annotated(ann)
    if isinstance(inner, type) and issubclass(inner, BaseModel):
        return inner
    return None


def _inject_static_type_fields(dumped: Any, model_cls: type[BaseModel]) -> None:
    """For each field on `model_cls` whose annotation is a single-value
    `Literal[X]`, and that's `type` or has a default, ensure the dumped dict
    has the value. Other required one-value fields (a form's
    `status: "draft"`) stay the caller's to give, as the models require.
    Recurses into nested BaseModel fields, including `list[XxxResource]`
    fields used by JSON:API bulk endpoints (e.g. `data: list[ProfileResource]`
    on profile-bulk-create-jobs).

    JSON:API requires `type:` on every resource object. Codegen defaults
    those fields to their static value so callers can omit the kwarg, but
    `model_dump(exclude_unset=True)` (correct for PATCH semantics on the
    rest of the body) drops defaults from the wire. This pass adds them
    back so the wire payload includes the type even when the caller
    didn't pass it.

    Inside a union (flow conditions, form blocks) it follows the member
    whose `type` the dict names, which the caller has to give: the
    generated `TypedDict`s leave `type` out only where there's one choice.
    """
    if not isinstance(dumped, dict):
        return
    if any(
        isinstance(f.annotation, (str, typing.ForwardRef))
        for f in model_cls.model_fields.values()
    ):
        model_cls.model_rebuild(force=True)  # `defer_build`: resolve its annotations
    for name, field_info in model_cls.model_fields.items():
        ann = field_info.annotation
        # A body dict may use the wire name (`campaign-messages`) or, with
        # `populate_by_name`, the field name.
        keys = [k for k in (field_info.alias, name) if k]
        key = next((k for k in keys if k in dumped), keys[0])

        static = _static_literal_value(ann)
        if (
            static is not None
            and key not in dumped
            and (name == "type" or not field_info.is_required())
        ):
            dumped[key] = static

        value = dumped.get(key)
        if value is not None:
            _inject_into(value, ann)


def _inject_into(value: Any, ann: Any) -> None:
    """`_inject_static_type_fields` for a field's value: a model, a list of
    them (bulk endpoints' `data: list[XxxResource]`), or a union member."""
    inner = _unwrap_annotated(ann)
    if get_origin(inner) is list and isinstance(value, list):
        (item,) = get_args(inner) or (Any,)
        for v in value:
            _inject_into(v, item)
        return
    if not isinstance(value, dict):
        return
    target = _as_model_class(inner)
    if target is None and get_origin(inner) in _UNION_ORIGINS:
        tagged = [m for m in _union_models(inner) if _tag_matches(m, value)]
        target = tagged[0] if len(tagged) == 1 else None
    if target is not None:
        _inject_static_type_fields(value, target)


def _union_models(ann: Any) -> list[type[BaseModel]]:
    """The model members of a union, through nested and `Annotated` unions."""
    found: list[type[BaseModel]] = []
    for member in get_args(ann):
        member = _unwrap_annotated(member)
        if get_origin(member) in _UNION_ORIGINS:
            found += _union_models(member)
        elif isinstance(member, type) and issubclass(member, BaseModel):
            found.append(member)
    return found


def _mark_static_fields(obj: Any) -> None:
    """Count every single-value `Literal` field (a `type` tag) as set,
    throughout a model tree, so `exclude_unset` keeps it. The tree's own
    instances say which tag each one has; walking the classes can't, inside
    a union (flow triggers, form blocks)."""
    if isinstance(obj, BaseModel):
        for name, field in type(obj).model_fields.items():
            if _static_literal_value(field.annotation) is not None:
                obj.model_fields_set.add(name)
            _mark_static_fields(getattr(obj, name, None))
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            _mark_static_fields(item)
    elif isinstance(obj, dict):
        for item in obj.values():
            _mark_static_fields(item)


def _dump_request_model(model: BaseModel) -> Any:
    """`model` as JSON, keeping only the fields the caller set plus the
    `type` tags, at every level. Works on a copy: the caller's model is
    unchanged."""
    marked = model.model_copy(deep=True)
    _mark_static_fields(marked)
    return marked.model_dump(mode="json", by_alias=True, exclude_unset=True)


def _serialize_request_body(body: BaseModel | dict[str, Any] | None) -> Any:
    """Serialize a request body for transport. Accepts either a typed
    pydantic model (validated input) or a raw dict (escape hatch — caller
    accepts responsibility for the shape, e.g., when the live spec has a
    field the SDK's schema snapshot doesn't yet)."""
    if body is None:
        return None
    if isinstance(body, BaseModel):
        # `mode="json"` renders non-JSON-native scalars (datetime, date,
        # UUID, Enum, Decimal) to their JSON-safe forms here, instead of
        # leaving raw Python objects for httpx's stdlib `json.dumps` to
        # choke on (e.g. `TypeError: Object of type datetime is not JSON
        # serializable` when a caller passes a `datetime` send time).
        # `exclude_unset` (not `exclude_none`) preserves explicit `None`s as
        # JSON `null`. PATCH callers need that to clear a field — e.g.
        # `MyResource(name=None)` would be silently dropped under
        # `exclude_none`. Untouched optional fields stay omitted.
        dumped = _dump_request_model(body)
        # JSON:API `type:` fields default to a static value at the class
        # level, but `exclude_unset=True` drops defaults. Re-inject them.
        _inject_static_type_fields(dumped, type(body))
        return dumped
    # A dict can hold `datetime`s and other values `json.dumps` can't
    # write; render them the way the models do.
    return to_jsonable_python(body)


# `relationships=` description, per relationship: Python name ->
# (wire name, the related resource's `type`, whether it's to-many).
RelationshipSpec = Mapping[str, "tuple[str, str, bool]"]


def _fill_path_id(payload: Any, path_id: str | None) -> None:
    """For an update by ID: put the path's ID in `data.id` when the body
    leaves it out, and refuse a body whose `data.id` names another resource."""
    if path_id is None or not isinstance(payload, dict):
        return
    data = payload.get("data")
    if not isinstance(data, dict):
        return
    current = data.get("id")
    if current is None:
        data["id"] = path_id
    elif current != path_id:
        raise ValueError(
            f"the body's data.id ({current!r}) doesn't match the id argument "
            f"({path_id!r}); leave data.id out and the SDK fills it in"
        )


def _expand_relationships(
    relationships: Mapping[str, Any], spec: RelationshipSpec
) -> dict[str, Any]:
    """`{"tags": ["t1"]}` -> `{"tags": {"data": [{"type": "tag", "id": "t1"}]}}`,
    using each relationship's wire name and related type from `spec`."""
    out: dict[str, Any] = {}
    for name, value in relationships.items():
        if name not in spec:
            raise TypeError(
                f"unknown relationship {name!r}; expected one of {sorted(spec)}"
            )
        wire, related_type, to_many = spec[name]
        if to_many:
            if isinstance(value, (str, bytes)) or not isinstance(value, Sequence):
                raise TypeError(f"relationship {name!r} is to-many: pass a list of IDs")
            out[wire] = {"data": [{"type": related_type, "id": i} for i in value]}
        elif value is None:
            out[wire] = {"data": None}
        else:
            if not isinstance(value, str):
                raise TypeError(f"relationship {name!r} is to-one: pass one ID")
            out[wire] = {"data": {"type": related_type, "id": value}}
    return out


def _build_body(
    model: type[BaseModel],
    body: BaseModel | Mapping[str, Any] | None,
    *,
    resource_type: str | None = None,
    path_id: str | None = None,
    attributes: Any = None,
    relationships: Mapping[str, Any] | None = None,
    relationship_spec: RelationshipSpec | None = None,
    meta: Any = None,
    resource_id: str | None = None,
    ids: Sequence[str] | None = None,
    required: bool = False,
) -> Any:
    """The JSON payload for an endpoint's request body, from either form the
    generated method takes:

    - `body=`: the whole JSON:API document, as the typed model or a dict.
      A dict is otherwise sent as is, but gets the resources' missing
      `type`s filled in (see `_inject_static_type_fields`), on a copy.
    - `attributes=`, `relationships=`, `meta=` (`data.meta`), `id=`
      (`resource_id`) or `ids=`: the SDK builds the
      `{"data": {"type": ..., ...}}` wrapper and validates it against
      `model`, so a misspelled attribute raises before sending.

    For an update by ID, `path_id` fills `data.id` in either form, and a
    body whose `data.id` disagrees with it raises `ValueError`. Passing
    both forms raises `TypeError`, as does passing neither to an endpoint
    whose body is `required`.
    """
    flattened = (
        attributes is not None
        or relationships is not None
        or meta is not None
        or resource_id is not None
        or ids is not None
    )
    if body is not None:
        if flattened:
            raise TypeError(
                "pass either body= or attributes=/relationships=/meta=/id=/ids=, not both"
            )
        if isinstance(body, BaseModel):
            payload = _serialize_request_body(body)
        else:
            payload = copy.deepcopy(dict(body))
            _inject_static_type_fields(payload, model)
            # `datetime`s and other values `json.dumps` can't write, rendered
            # the way the models do.
            payload = to_jsonable_python(payload)
        _fill_path_id(payload, path_id)
        return payload
    if not flattened:
        if required:
            raise TypeError(
                "this endpoint needs a request body: pass attributes= or body="
            )
        return None
    if ids is not None:
        if isinstance(ids, (str, bytes)):
            raise TypeError("ids= takes a list of IDs")
        document: dict[str, Any] = {
            "data": [{"type": resource_type, "id": i} for i in ids]
        }
    else:
        data: dict[str, Any] = {"type": resource_type}
        if resource_id is not None or path_id is not None:
            data["id"] = resource_id if resource_id is not None else path_id
        if attributes is not None:
            data["attributes"] = (
                _dump_request_model(attributes)
                if isinstance(attributes, BaseModel)
                else copy.deepcopy(dict(attributes))  # filled in below
            )
        elif _requires_attributes(model):
            # A resource whose attributes are required but can all be left
            # out (an export job with only relationships).
            data["attributes"] = {}
        if relationships is not None:
            data["relationships"] = _expand_relationships(
                relationships, relationship_spec or {}
            )
        if meta is not None:
            data["meta"] = (
                _dump_request_model(meta)
                if isinstance(meta, BaseModel)
                else copy.deepcopy(dict(meta))
            )
        document = {"data": data}
    # The typed `attributes=` lets a nested model's one-value `type` tag be
    # left out, so fill it before validating, the way `body=` dicts are.
    _inject_static_type_fields(document, model)
    # Strict: a key no model has raises, even in a nested model that
    # responses share (those allow unknown keys from the API).
    with strict_request():
        validated = model.model_validate(document)
    return _serialize_request_body(validated)


def _requires_attributes(model: type[BaseModel]) -> bool:
    data_field = model.model_fields.get("data")
    data_cls = _as_model_class(data_field.annotation) if data_field else None
    attributes = data_cls.model_fields.get("attributes") if data_cls else None
    return attributes is not None and attributes.is_required()


def _to_response(
    model: type[BaseModel],
    raw: RawResponse,
    *,
    return_dict: bool,
    nullable: bool,
) -> Any:
    """The value a generated method returns for a response.

    `None` for an empty body or `{"data": null}` when the endpoint can
    return nothing (`nullable`); otherwise those raise
    `KlaviyoResponseValidationError`, as does a body that doesn't match
    `model`. The body as is with `dict_responses=True`; else `model`, with
    the status and headers on `.last_response`.
    """
    body = raw.body
    if body is not None and not isinstance(body, dict):
        raise KlaviyoResponseValidationError(
            model.__name__,
            raw.status_code,
            body,
            raw.headers,
            detail="the body isn't a JSON object",
        )
    if body is None or body.get("data") is None:
        if nullable:
            return None
        raise KlaviyoResponseValidationError(
            model.__name__,
            raw.status_code,
            body,
            raw.headers,
            detail="the body has no data",
        )
    if _is_collection(model) and not isinstance(body["data"], list):
        raise KlaviyoResponseValidationError(
            model.__name__,
            raw.status_code,
            body,
            raw.headers,
            detail="`data` isn't a list",
        )
    if return_dict:
        return body
    try:
        try:
            # Enums closed first, so a union of models that differ by an enum
            # value picks the right one; open only if the API sent a value
            # the SDK doesn't know yet (see `_compat.OpenStrEnum`), which
            # also lets `UnknownVariant` take an object of a new kind.
            result = model.model_validate(body)
        except ValidationError:
            with accept_unknown_enum_values():
                result = model.model_validate(body)
    except ValidationError as exc:
        if _SPARSE.get():
            # A sparse fieldset leaves out fields the model requires.
            result = _partial(model, body)
            result._last_response = raw.info
            return result
        first = str(exc).splitlines()
        raise KlaviyoResponseValidationError(
            model.__name__,
            raw.status_code,
            body,
            raw.headers,
            detail="; ".join(first[1:3]).strip() if len(first) > 1 else "",
        ) from exc
    if isinstance(result, KlaviyoModel):
        result._last_response = raw.info
    return result


def _is_collection(model: type[BaseModel]) -> bool:
    """Whether `model`'s `data` is a list (a collection response)."""
    field = model.model_fields.get("data")
    if field is None:
        return False
    inner = _unwrap_annotated(field.annotation)
    args = (
        [a for a in get_args(inner) if a is not type(None)]
        if get_origin(inner) in _UNION_ORIGINS
        else [inner]
    )
    return bool(args) and all(get_origin(a) is list for a in args)


def _page_items(page: Any) -> list[Any]:
    """The resources on one page of a paginated response: `page.data` for a
    model, `page["data"]` for a dict."""
    if isinstance(page, BaseModel):
        return list(getattr(page, "data", None) or [])
    if isinstance(page, dict):
        return list(page.get("data") or [])
    return []


def inline_includes_into_data(payload: Any) -> Any:
    """Denormalize a JSON:API response by moving each resource from
    `included` into the `relationships.<name>.data` slot(s) that point
    at it (matched by `(type, id)`), then drop `included`.

    Single pass: the resources we *inline* keep their own
    `relationships` blocks unchanged — we don't recurse into them. Any
    item in `included` that no relationship points at is dropped per
    JSON:API's compound-document rules ("every included resource MUST
    be referenced by another resource"); orphans here would be a
    server bug, not something to surface.

    Mutates and returns `payload` for in-place use after `response.json()`.
    """
    if not isinstance(payload, dict):
        return payload
    included = payload.get("included")
    if not isinstance(included, list) or not included:
        return payload

    index: dict[tuple[Any, Any], dict[str, Any]] = {}
    for resource in included:
        if isinstance(resource, dict):
            key = (resource.get("type"), resource.get("id"))
            if key[0] is not None and key[1] is not None:
                index[key] = resource

    def _stitch_relationships(resource: dict[str, Any]) -> None:
        rels = resource.get("relationships")
        if not isinstance(rels, dict):
            return
        for rel in rels.values():
            if not isinstance(rel, dict):
                continue
            data = rel.get("data")
            if isinstance(data, list):
                rel["data"] = [
                    index.get((d.get("type"), d.get("id")), d)
                    if isinstance(d, dict)
                    else d
                    for d in data
                ]
            elif isinstance(data, dict):
                full = index.get((data.get("type"), data.get("id")))
                if full is not None:
                    rel["data"] = full

    data = payload.get("data")
    if isinstance(data, list):
        for r in data:
            if isinstance(r, dict):
                _stitch_relationships(r)
    elif isinstance(data, dict):
        _stitch_relationships(data)

    payload.pop("included", None)
    return payload


_STRAY_PERCENT = re.compile(r"%(?![0-9A-Fa-f]{2})")


def _path_segment(value: object) -> str:
    """A path parameter, encoded for one segment of the request path.

    Characters a path segment can't hold raw (`/`, `?`, `#`, spaces,
    non-ASCII) are percent-encoded. An existing `%XX` escape is kept as is:
    IDs the API returns are already encoded that way (a catalog item made
    with `external_id="a b"` has the ID `...a%2520b`), and the API expects
    them back unchanged. Encoding their `%` again breaks updates.
    """
    return quote(_STRAY_PERCENT.sub("%25", str(value)), safe="%")


def _next_cursor(page: Any) -> str | None:
    """Extract the `page[cursor]` value from a paginated response's
    `links.next` URL, or return None if the response signals no more pages.

    Works against both shapes the SDK returns: typed pydantic models (the
    default) and raw dicts (when the client is constructed with
    `dict_responses=True`).
    """
    if isinstance(page, BaseModel):
        links = getattr(page, "links", None)
        next_url = getattr(links, "next", None) if links is not None else None
    else:
        next_url = (page.get("links") or {}).get("next")
    if not next_url:
        return None
    cursors = parse_qs(urlparse(next_url).query).get("page[cursor]")
    return cursors[0] if cursors else None


def _deprecated_alias(
    alias_name: str, primary_name: str
) -> Callable[..., Awaitable[Any]]:
    """Return a class-level method that forwards to `primary_name` and emits
    a `DeprecationWarning` on every call.

    Used by codegen to surface `x-klaviyo-operation-aliases` from the spec
    (and any future spec-side endpoint rename): the primary `operationId`
    method stays canonical; each alias is a thin deprecated wrapper. The
    warning names both methods so callers can find-and-replace without
    grepping the spec.

    Assigned at class scope:

        class Campaigns:
            async def cancel_campaign_send(self, ...): ...
            update_campaign_send_job = _deprecated_alias(
                "update_campaign_send_job", "cancel_campaign_send"
            )
    """

    async def alias(self: Any, *args: Any, **kwargs: Any) -> Any:
        _warn_deprecated_alias(self, alias_name, primary_name)
        return await getattr(self, primary_name)(*args, **kwargs)

    return _name_alias(alias, alias_name, primary_name)


def _warn_deprecated_alias(resource: Any, alias_name: str, primary_name: str) -> None:
    """The warning an alias emits, pointed at the alias's caller (shared
    with `_sync_decorators._deprecated_alias`)."""
    warnings.warn(
        f"{type(resource).__name__}.{alias_name} is a deprecated alias for "
        f"`{primary_name}`. Update callers to use `{primary_name}`.",
        DeprecationWarning,
        stacklevel=3,  # past this helper and the alias, to the caller
    )


F = TypeVar("F", bound=Callable[..., Any])


def _name_alias(alias: F, alias_name: str, primary_name: str) -> F:
    alias.__name__ = alias_name
    alias.__qualname__ = alias_name
    alias.__doc__ = f"Deprecated alias for `{primary_name}`."
    return alias


# Set while a method with a `fields_*` argument runs (see
# `requires_dict_responses_for_sparse_fields`).
_SPARSE: ContextVar[bool] = ContextVar("klaviyo_sparse_fields", default=False)


def _check_sparse_fields(resource: Any, kwargs: dict[str, Any]) -> bool:
    """Whether this call asks for a sparse fieldset (a `fields_*` argument)
    on a client that returns models (shared with `_sync_decorators`)."""
    return not getattr(resource, "_return_dict", False) and any(
        name.startswith("fields_") and value is not None
        for name, value in kwargs.items()
    )


def requires_dict_responses_for_sparse_fields(
    fn: Callable[P, Awaitable[T]],
) -> Callable[P, Awaitable[T]]:
    """Let a sparse-fieldset call return a partial model.

    A `fields_*` argument (`fields_profile=["email"]`) leaves out attributes
    the schema marks required, so the response can't validate. On a client
    that returns models, the response is then built without requiring them
    (`_partial`): the fields the API sent are typed as usual, and reading
    one it left out raises `AttributeError`. (The name is the generator's;
    calls no longer need `dict_responses=True`.)
    """

    @functools.wraps(fn)
    async def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        if not _check_sparse_fields(args[0], kwargs):
            return await fn(*args, **kwargs)
        token = _SPARSE.set(True)
        try:
            return await fn(*args, **kwargs)
        finally:
            _SPARSE.reset(token)

    return wrapper


_ADAPTERS: dict[Any, TypeAdapter[Any]] = {}


def _validates(tp: Any, value: Any) -> tuple[bool, Any]:
    """Whether `value` validates as `tp` (as a response would), and the result."""
    adapter = _ADAPTERS.get(tp)
    if adapter is None:
        adapter = _ADAPTERS[tp] = TypeAdapter(tp)
    with parsing(), accept_unknown_enum_values():
        try:
            return True, adapter.validate_python(value)
        except ValidationError:
            return False, None


def _is_model(tp: Any) -> bool:
    return isinstance(tp, type) and issubclass(tp, BaseModel)


def _tag_matches(model: type[BaseModel], value: dict[str, Any]) -> bool:
    field = model.model_fields.get("type")
    if field is None or not isinstance(value.get("type"), str):
        return False
    choices = get_args(_unwrap_annotated(field.annotation))
    return value["type"] in choices


def _partial(tp: Any, value: Any) -> Any:
    """`value` as `tp`, as far as it goes: a model is built from the fields
    `value` has, without requiring the rest, so a sparse fieldset's response
    still comes back typed. Anything that fully validates is validated."""
    tp = _unwrap_annotated(tp)
    if value is None or tp is Any:
        return value
    origin = get_origin(tp)
    if origin in _UNION_ORIGINS:
        members = [m for m in get_args(tp) if m is not type(None)]
        fallbacks = [m for m in members if _unwrap_annotated(m) is UnknownVariant]
        known = [m for m in members if m not in fallbacks]
        for member in known:
            ok, result = _validates(member, value)
            if ok:
                return result
        # A discriminated union of known kinds sits in the outer union as
        # one `Annotated[A | B, Field(discriminator=...)]` member.
        models = [
            m
            for k in known
            for m in (
                get_args(_unwrap_annotated(k))
                if get_origin(_unwrap_annotated(k)) in _UNION_ORIGINS
                else (k,)
            )
            if _is_model(m)
        ]
        tagged = [
            m for m in models if isinstance(value, dict) and _tag_matches(m, value)
        ]
        if tagged:
            # A known kind missing fields the fieldset left out: partial,
            # not the fallback, which would take any object.
            return _partial(tagged[0], value)
        for member in fallbacks:
            ok, result = _validates(member, value)
            if ok:
                return result
        if isinstance(value, dict) and models:
            return _partial(models[0], value)
        return value
    if origin is list and isinstance(value, list):
        (item,) = get_args(tp) or (Any,)
        return [_partial(item, v) for v in value]
    if origin is dict and isinstance(value, dict):
        args = get_args(tp)
        return {
            k: _partial(args[1] if len(args) == 2 else Any, v) for k, v in value.items()
        }
    if _is_model(tp) and isinstance(value, dict):
        ok, result = _validates(tp, value)
        if ok:
            return result
        if any(
            isinstance(f.annotation, (str, typing.ForwardRef))
            for f in tp.model_fields.values()
        ):
            tp.model_rebuild(force=True)  # `defer_build`: resolve its annotations
        names = {}
        for name, field in tp.model_fields.items():
            names[name] = name
            if field.alias:
                names[field.alias] = name
        values: dict[str, Any] = {}
        for key, item in value.items():
            name = names.get(key)
            if name is None:
                values[key] = item  # kept in `model_extra`
            else:
                values[name] = _partial(tp.model_fields[name].annotation, item)
        return tp.model_construct(**values)
    ok, result = _validates(tp, value)
    return result if ok else value
