"""The enum bases the generated models use.

`StrEnum` is the standard library's (the SDK requires Python 3.11). Its
members are `str`s, and `str()` and f-strings give the value
(`"cancelled"`), not `ClassName.member_name`. `OpenStrEnum` is a `StrEnum`
that can take values it doesn't list (see below).
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from enum import StrEnum

# Whether an `OpenStrEnum` takes values it doesn't list. Off by default; see
# `accept_unknown_enum_values`.
_ACCEPT_UNKNOWN: ContextVar[bool] = ContextVar("klaviyo_accept_unknown_enum_values", default=False)


@contextmanager
def accept_unknown_enum_values() -> Iterator[None]:
    """Within this block, an `OpenStrEnum` takes any string."""
    token = _ACCEPT_UNKNOWN.set(True)
    try:
        yield
    finally:
        _ACCEPT_UNKNOWN.reset(token)


class OpenStrEnum(StrEnum):
    """A `StrEnum` that can take values it doesn't list.

    Klaviyo can add a value to an enum without a new API revision, so the
    generator makes every enum a response can carry an `OpenStrEnum`. The
    SDK parses a response twice at most: first with every enum closed, and
    again, only if that fails, inside `accept_unknown_enum_values()`. There,
    a value the SDK doesn't know yet, such as a new campaign status, becomes
    a member of the enum instead of a validation error: it compares equal to
    its string and has `.value`, but isn't in `list(TheEnum)`.

    Closed by default because pydantic picks the first member of a union
    that validates: if every enum took any string, a union of models that
    differ only by an enum value (filters by `operator`) would always pick
    its first member. Request bodies, and models you build, stay closed.
    """

    @classmethod
    def _missing_(cls, value: object) -> OpenStrEnum | None:
        if not isinstance(value, str) or not _ACCEPT_UNKNOWN.get():
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member


__all__ = ["OpenStrEnum", "StrEnum", "accept_unknown_enum_values"]
