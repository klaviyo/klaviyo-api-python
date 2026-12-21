"""The base class of every generated pydantic model.

Responses accept what the API adds later instead of failing:

- `extra="allow"`: a field the SDK doesn't know yet is kept and reachable
  as an attribute (`model.new_field`) and in `model_dump()`, not dropped.
- Enums are `_compat.OpenStrEnum`s (set by the generator): if a response
  has a value the SDK doesn't know yet, it becomes a member instead of a
  validation error (see `_decorators._to_response`).

Requests are strict the other way, so a misspelled field raises instead of
being silently left out of the request:

- The generator gives every model only requests use
  `model_config = ConfigDict(extra="forbid")`.
- A model you build yourself, `Model(field=...)`, refuses keyword arguments
  it doesn't have, even one responses share, and so do the models nested
  inside it. Only parsing (`Model.model_validate`) keeps unknown fields.
- A request body the SDK builds from `attributes=` is validated inside
  `strict_request()`, where every model refuses unknown keys.

`populate_by_name=True` lets a model, or a dict passed as `attributes=`,
use Python field names (`campaign_messages`) as well as the wire names
(`campaign-messages`).

`defer_build=True` builds each model's validator the first time it's used,
not when the class is defined: the SDK defines thousands of models, and
building them all would add most of a second to the first use of each
resource.
"""

from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from typing import TYPE_CHECKING, Any, Iterator
from weakref import WeakKeyDictionary

from pydantic import (
    BaseModel,
    ConfigDict,
    GetCoreSchemaHandler,
    PrivateAttr,
    ValidationError,
    model_validator,
)
from pydantic_core import core_schema

from ._compat import _ACCEPT_UNKNOWN
from ._types import ResponseInfo

_STRICT: ContextVar[bool] = ContextVar("klaviyo_strict_request", default=False)
# Set while `model_validate` parses: pydantic runs an overridden `__init__`
# for every nested model too, and parsing has to keep unknown fields.
_PARSING: ContextVar[bool] = ContextVar("klaviyo_parsing", default=False)
_KEYS: WeakKeyDictionary[type[BaseModel], frozenset[str]] = WeakKeyDictionary()


@contextmanager
def strict_request() -> Iterator[None]:
    """Within this block, every `KlaviyoModel` refuses unknown keys."""
    token = _STRICT.set(True)
    try:
        yield
    finally:
        _STRICT.reset(token)


@contextmanager
def parsing() -> Iterator[None]:
    """Within this block, models keep unknown fields, as when parsing a
    response (`model_validate` sets it too)."""
    token = _PARSING.set(True)
    try:
        yield
    finally:
        _PARSING.reset(token)


def _known_keys(cls: type[BaseModel]) -> frozenset[str]:
    keys = _KEYS.get(cls)
    if keys is None:
        keys = frozenset(
            {
                *cls.model_fields,
                *(f.alias for f in cls.model_fields.values() if f.alias),
            }
        )
        _KEYS[cls] = keys
    return keys


def _refuse_unknown(cls: type[BaseModel], data: dict[str, Any]) -> None:
    unknown = [k for k in data if k not in _known_keys(cls)]
    if unknown:
        raise ValidationError.from_exception_data(
            cls.__name__,
            [
                {"type": "extra_forbidden", "loc": (k,), "input": data[k]}
                for k in unknown
            ],
        )


class KlaviyoModel(BaseModel):
    model_config = ConfigDict(extra="allow", populate_by_name=True, defer_build=True)

    _last_response: ResponseInfo | None = PrivateAttr(default=None)

    # Only at runtime, so type checkers still read each model's fields as
    # its constructor's arguments.
    if not TYPE_CHECKING:

        def __init__(self, /, **data: Any) -> None:
            if not _PARSING.get():
                _refuse_unknown(type(self), data)
            super().__init__(**data)

        @classmethod
        def model_validate(cls, obj: Any, *args: Any, **kwargs: Any) -> Any:
            token = _PARSING.set(True)
            try:
                return super().model_validate(obj, *args, **kwargs)
            finally:
                _PARSING.reset(token)

        @classmethod
        def model_validate_json(cls, json_data: Any, *args: Any, **kwargs: Any) -> Any:
            token = _PARSING.set(True)
            try:
                return super().model_validate_json(json_data, *args, **kwargs)
            finally:
                _PARSING.reset(token)

    @model_validator(mode="before")
    @classmethod
    def _refuse_unknown_in_requests(cls, data: Any) -> Any:
        if _STRICT.get() and isinstance(data, dict):
            _refuse_unknown(cls, data)
        return data

    @property
    def last_response(self) -> ResponseInfo | None:
        """The status and headers of the response this model was parsed
        from, or `None` for a model you built yourself or a nested one."""
        return self._last_response


class UnknownVariant(KlaviyoModel):
    """An object of a kind this release doesn't know, in a response field
    that holds one of several kinds (a segment condition, a flow action, a
    form block): the API added it after this release.

    It's only a fallback. A response is parsed with the known kinds first,
    and this matches only when none of them does. Where the kinds have a
    tag (`type`, or a filter's `field`), the generator marks the fallback
    with `KnownKinds`, so an object whose tag names a known kind but doesn't
    match its model fails the response instead of becoming an
    `UnknownVariant`. Its fields are all in `model_extra`, and
    `type` names the kind when the API sends one::

        for condition in group.conditions:
            if isinstance(condition, UnknownVariant):
                print("new condition type:", condition.type)
    """

    type: str | None = None

    @model_validator(mode="before")
    @classmethod
    def _only_as_a_fallback(cls, data: Any) -> Any:
        # Closed in the first parsing pass (see `_decorators._to_response`),
        # so it can't take an object a known kind would have matched.
        if not _ACCEPT_UNKNOWN.get():
            raise ValueError("not a kind this release knows")
        return data


class KnownKinds:
    """`Annotated[UnknownVariant, KnownKinds("type", "a", "b")]`: the union's
    fallback refuses an object whose `type` is `"a"` or `"b"`. Those are
    kinds the union knows, so one that its model rejects is malformed, not
    new."""

    def __init__(self, key: str, *tags: str) -> None:
        self.key = key
        self.tags = frozenset(tags)

    def __get_pydantic_core_schema__(
        self, source: Any, handler: GetCoreSchemaHandler
    ) -> core_schema.CoreSchema:
        return core_schema.no_info_before_validator_function(
            self._check, handler(source)
        )

    def _check(self, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        tag = data.get(self.key)
        if tag is not None and not isinstance(tag, str):
            raise ValueError(f"a {self.key} of {tag!r}, which isn't a string")
        if tag in self.tags:
            raise ValueError(
                f"a {self.key} of {data[self.key]!r} that doesn't match its model"
            )
        return data

    def __repr__(self) -> str:
        return f"KnownKinds({', '.join(map(repr, (self.key, *sorted(self.tags))))})"


__all__ = ["KlaviyoModel", "KnownKinds", "UnknownVariant", "parsing", "strict_request"]
