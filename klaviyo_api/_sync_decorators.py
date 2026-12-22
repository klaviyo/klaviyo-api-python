"""The decorators the sync client's generated resources use.

`requires_dict_responses_for_sparse_fields` and `_deprecated_alias` wrap
plain methods here instead of coroutines; their checks and warnings come
from `_decorators`. The helpers that don't care about sync or async are
re-exported, so a generated `sync_api.py` imports from this one module just
as `api.py` imports from `_decorators`.
"""

from __future__ import annotations

import functools
from typing import Any, Callable, TypeVar

from typing_extensions import ParamSpec

from ._decorators import (
    _build_body,
    _SPARSE,
    _check_sparse_fields,
    _name_alias,
    _next_cursor,
    _page_items,
    _path_segment,
    _serialize_request_body,
    _to_response,
    _warn_deprecated_alias,
)

T = TypeVar("T")
P = ParamSpec("P")


def _deprecated_alias(alias_name: str, primary_name: str) -> Callable[..., Any]:
    """A class-level method that forwards to `primary_name` and emits a
    `DeprecationWarning` on every call. See `_decorators._deprecated_alias`."""

    def alias(self: Any, *args: Any, **kwargs: Any) -> Any:
        _warn_deprecated_alias(self, alias_name, primary_name)
        return getattr(self, primary_name)(*args, **kwargs)

    return _name_alias(alias, alias_name, primary_name)


def requires_dict_responses_for_sparse_fields(fn: Callable[P, T]) -> Callable[P, T]:
    """Let a sparse-fieldset call return a partial model. See
    `_decorators.requires_dict_responses_for_sparse_fields`."""

    @functools.wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        if not _check_sparse_fields(args[0], kwargs):
            return fn(*args, **kwargs)
        token = _SPARSE.set(True)
        try:
            return fn(*args, **kwargs)
        finally:
            _SPARSE.reset(token)

    return wrapper


__all__ = [
    "_build_body",
    "_deprecated_alias",
    "_next_cursor",
    "_page_items",
    "_path_segment",
    "_serialize_request_body",
    "_to_response",
    "requires_dict_responses_for_sparse_fields",
]
