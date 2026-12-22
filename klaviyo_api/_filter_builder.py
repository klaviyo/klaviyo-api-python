"""Fluent builder for Klaviyo API filter expressions.

Klaviyo's REST API accepts filter strings of the form
`<operator>(<field>,<value>)`, joined by commas for AND. Hand-crafting them
for typed values (especially lists and datetimes) is tedious and error-prone.

    from datetime import datetime, timezone
    from klaviyo_api import FilterBuilder

    f = (
        FilterBuilder()
        .any("email", ["a@x.com", "b@x.com"])
        .greater_than("created", datetime(2026, 1, 1, tzinfo=timezone.utc))
    )
    profiles = await client.Profiles.get_profiles(filter=str(f))

The filter strings match the legacy SDK's `FilterBuilder`, except that
whitespace inside values is kept (the legacy builder removed it).
"""

from __future__ import annotations

import datetime as _dt
import json
from typing import Any, Sequence, Union, cast

__all__ = ["FilterBuilder"]


# Module-level type aliases use `Union[...]` rather than `X | Y` because the
# pipe-syntax type expression is only evaluated lazily inside annotations
# (via `from __future__ import annotations`) — at runtime, `int | str` raises
# until Python 3.10.
_Scalar = Union[bool, int, float, str, _dt.datetime]
_Numeric = Union[int, float, _dt.datetime]


def _serialize_one(v: _Scalar) -> str:
    """Render a single value the way Klaviyo's filter grammar expects.

    - bool/int/float/str -> JSON encoding (quoted strings, raw numbers).
    - datetime -> bare ISO-8601, no surrounding quotes.
    """
    if isinstance(v, _dt.datetime):
        return v.isoformat()
    # Non-ASCII is sent as itself: the API compares the text literally, so
    # `"Zo\u00eb"` would not match "Zoë".
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


def _serialize(value: _Scalar | list[_Scalar]) -> str:
    if isinstance(value, list):
        inner = ",".join(_serialize_one(v) for v in value)
        return f"[{inner}]"
    return _serialize_one(value)


def _filter_value(value: Any) -> str:
    """The `filter` query string for a generated method's `filter=` argument.

    Accepts a string, this module's `FilterBuilder`, or the bundled legacy SDK's
    `klaviyo_api.filter_builder.FilterBuilder` (it has `build()` but no
    `__str__`, so `str()` would send its repr). Anything else raises `TypeError`.
    """
    if isinstance(value, str):
        return value
    if isinstance(value, FilterBuilder):
        return value.build()
    build = getattr(value, "build", None)
    if callable(build) and type(value).__module__ == "klaviyo_api.filter_builder":
        built = build()
        if isinstance(built, str):
            return built
    raise TypeError(f"filter must be a str or a FilterBuilder, not {type(value).__name__}")


def _check_field(field: str) -> None:
    if not isinstance(field, str):
        raise TypeError("field must be a string")


# The kinds of value the filter grammar has. Subclasses count as their base
# (a `str` enum is a string, an `IntEnum` a number); `bool` is its own kind,
# never a number, even though it subclasses `int`.
_ALL_KINDS = frozenset({"bool", "number", "string", "datetime"})
_ORDERED_KINDS = frozenset({"number", "datetime"})
_STRING_KINDS = frozenset({"string"})


def _kind(value: object) -> str | None:
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, _dt.datetime):
        return "datetime"
    return None


def _describe(kinds: frozenset[str]) -> str:
    return ", ".join(sorted(kinds))


def _check_value_types(
    value: _Scalar | list[_Scalar],
    kinds: frozenset[str],
    *,
    allow_list: bool,
) -> None:
    if isinstance(value, list):
        if not allow_list:
            raise TypeError(f"value must be a {_describe(kinds)}; lists not accepted here")
        if not value:
            raise ValueError("value cannot be an empty list")
        found = {_kind(v) for v in value}
        bad = found - kinds
        if bad:
            first = next(v for v in value if _kind(v) not in kinds)
            raise TypeError(
                f"list items must be a {_describe(kinds)}, not {type(first).__name__}"
            )
        if len(found) > 1:
            raise TypeError("all items in value must share the same type")
        return
    if _kind(value) not in kinds:
        raise TypeError(f"value must be a {_describe(kinds)}, not {type(value).__name__}")


class FilterBuilder:
    """Build a Klaviyo filter expression by chaining clauses.

    Chained calls combine with AND. For cross-field OR, NOT, or explicit
    AND, use the `or_`, `not_`, `and_` conditionals. The server permits at
    most one top-level conditional per query, and conditionals cannot
    themselves contain conditionals — `FilterBuilder` enforces both at
    `build()`-call time.

    Pass the result via `filter=str(builder)` (or just `filter=builder` —
    `__str__` is wired to `build()`).

    Usage::

        from datetime import datetime, timezone
        from klaviyo_api import FilterBuilder

        # Single equality
        f = FilterBuilder().equals("email", "x@y.com")
        await client.Profiles.get_profiles(filter=str(f))

        # AND across fields (chain calls)
        f = (
            FilterBuilder()
            .equals("subscribed", True)
            .greater_than("created", datetime(2026, 1, 1, tzinfo=timezone.utc))
        )

        # OR across fields
        f = FilterBuilder().or_(
            FilterBuilder().equals("country", "US"),
            FilterBuilder().equals("country", "CA"),
        )

        # OR across one field (cheaper than or_(...) for the same-field case)
        f = FilterBuilder().any("email", ["a@x.com", "b@x.com"])

        # NOT
        f = FilterBuilder().not_(FilterBuilder().equals("status", "deleted"))

        # AND alongside an OR conditional (mixed top-level)
        f = (
            FilterBuilder()
            .equals("subscribed", True)
            .or_(
                FilterBuilder().equals("country", "US"),
                FilterBuilder().equals("country", "CA"),
            )
        )

        # Substring / prefix / existence
        f = FilterBuilder().contains("name", "smith").has("email")

        # Null match
        f = FilterBuilder().equals("deleted_at", None)

    Operators:
      `equals` (accepts `None` for null match), `any`,
      `less_than`, `less_or_equal`, `greater_than`, `greater_or_equal`,
      `contains`, `contains_any`, `contains_all`,
      `starts_with`, `ends_with`,
      `has`.

    Conditionals: `or_`, `and_`, `not_`.
    """

    def __init__(self) -> None:
        self._clauses: list[str] = []
        self._has_conditional: bool = False

    def __str__(self) -> str:
        return self.build()

    def build(self) -> str:
        return ",".join(self._clauses)

    def _push(self, operator: str, field: str, value: _Scalar | list[_Scalar]) -> None:
        self._clauses.append(f"{operator}({field},{_serialize(value)})")

    # ─── Equality / set membership ──────────────────────────────────────────

    def equals(self, field: str, value: _Scalar | None) -> FilterBuilder:
        """`equals(field, value)` — match if `field` exactly equals `value`.
        Accepts `bool`, `int`, `float`, `str`, `datetime`, or `None`. Pass
        `None` to emit `equals(field,null)` for the "field is null" check
        (the inverse of `has(field)`)."""
        _check_field(field)
        if value is None:
            self._clauses.append(f"equals({field},null)")
            return self
        _check_value_types(value, _ALL_KINDS, allow_list=False)
        self._push("equals", field, value)
        return self

    def any(self, field: str, value: Sequence[_Scalar]) -> FilterBuilder:
        """`any(field, [v1, v2, …])` — match if `field` equals any value in
        the list (or tuple). Equivalent to OR across one field. The values
        must be one kind: all strings (`str` enums included), all numbers
        (ints and floats may mix), all booleans or all datetimes."""
        _check_field(field)
        if isinstance(value, (str, bytes)) or not isinstance(value, Sequence):
            raise TypeError("value must be a list")
        items = list(value)
        _check_value_types(items, _ALL_KINDS, allow_list=True)
        self._push("any", field, items)
        return self

    # ─── Numeric / temporal comparison ──────────────────────────────────────

    def less_than(self, field: str, value: _Numeric) -> FilterBuilder:
        """`less-than(field, value)` — match if `field` < `value`.
        Numbers and datetimes only (not booleans)."""
        return self._cmp("less-than", field, value)

    def less_or_equal(self, field: str, value: _Numeric) -> FilterBuilder:
        """`less-or-equal(field, value)` — match if `field` <= `value`.
        Numbers and datetimes only."""
        return self._cmp("less-or-equal", field, value)

    def greater_than(self, field: str, value: _Numeric) -> FilterBuilder:
        """`greater-than(field, value)` — match if `field` > `value`.
        Numbers and datetimes only."""
        return self._cmp("greater-than", field, value)

    def greater_or_equal(self, field: str, value: _Numeric) -> FilterBuilder:
        """`greater-or-equal(field, value)` — match if `field` >= `value`.
        Numbers and datetimes only."""
        return self._cmp("greater-or-equal", field, value)

    def _cmp(self, operator: str, field: str, value: _Numeric) -> FilterBuilder:
        _check_field(field)
        _check_value_types(value, _ORDERED_KINDS, allow_list=False)
        self._push(operator, field, value)
        return self

    # ─── String shape ───────────────────────────────────────────────────────

    def contains(self, field: str, value: str) -> FilterBuilder:
        """`contains(field, value)` — match if `field` contains substring `value`.
        Strings only."""
        return self._str_op("contains", field, value, allow_list=False)

    def contains_any(self, field: str, value: list[str]) -> FilterBuilder:
        """`contains-any(field, [v1, v2, …])` — match if `field` contains
        any of the given substrings. Strings only."""
        return self._str_op("contains-any", field, value, allow_list=True)

    def contains_all(self, field: str, value: list[str]) -> FilterBuilder:
        """`contains-all(field, [v1, v2, …])` — match if `field` contains
        every one of the given substrings. Strings only."""
        return self._str_op("contains-all", field, value, allow_list=True)

    def starts_with(self, field: str, value: str) -> FilterBuilder:
        """`starts-with(field, value)` — match if `field` begins with `value`.
        Strings only."""
        return self._str_op("starts-with", field, value, allow_list=False)

    def ends_with(self, field: str, value: str) -> FilterBuilder:
        """`ends-with(field, value)` — match if `field` ends with `value`.
        Strings only."""
        return self._str_op("ends-with", field, value, allow_list=False)

    def _str_op(
        self,
        operator: str,
        field: str,
        value: str | list[str],
        *,
        allow_list: bool,
    ) -> FilterBuilder:
        _check_field(field)
        # `str | list[str]` is a value-level subset of `_Scalar | list[_Scalar]`,
        # but `list` is invariant in mypy: `list[str]` is not assignable to
        # `list[_Scalar]` even though `str` is a subtype. Widen with `cast`.
        widened = cast("_Scalar | list[_Scalar]", value)
        _check_value_types(widened, _STRING_KINDS, allow_list=allow_list)
        self._push(operator, field, widened)
        return self

    # ─── Existence ──────────────────────────────────────────────────────────

    def has(self, field: str) -> FilterBuilder:
        """`has(field)` — match if `field` is present (non-null)."""
        _check_field(field)
        self._clauses.append(f"has({field})")
        return self

    # ─── Boolean conditionals ──────────────────────────────────────────────
    #
    # The server's grammar permits at most one top-level conditional per
    # query, and conditionals may not themselves contain conditionals
    # (single-level nesting only — `or(equals(...), or(...))` would fail
    # to parse). Both constraints are validated here.

    def or_(self, *clauses: FilterBuilder) -> FilterBuilder:
        """`or(c1, c2, …)` — match if any of the sub-clauses match.

        Each `clause` is a `FilterBuilder` carrying one filter clause.
        Cross-field OR has no equivalent flat form, so this is the only
        way to express it. For OR over a single field, prefer `any(...)`.
        """
        return self._add_conditional("or", clauses)

    def and_(self, *clauses: FilterBuilder) -> FilterBuilder:
        """`and(c1, c2, …)` — explicit AND of the sub-clauses.

        The server unwraps top-level `and(...)` into a flat filter list,
        so for top-level AND, simple chaining (`.equals(...).equals(...)`)
        produces the same wire result with less ceremony. Use `and_` when
        you want explicit parity with the grammar (e.g. for tests, or for
        readability when sitting beside an `or_`/`not_`).
        """
        return self._add_conditional("and", clauses)

    def not_(self, clause: FilterBuilder) -> FilterBuilder:
        """`not(c)` — negate the sub-clause. Takes exactly one clause."""
        return self._add_conditional("not", (clause,))

    def _add_conditional(
        self, keyword: str, clauses: tuple[FilterBuilder, ...]
    ) -> FilterBuilder:
        if not clauses:
            raise ValueError(f"{keyword}_() requires at least one clause")
        if keyword == "not" and len(clauses) != 1:
            raise ValueError("not_() takes exactly one clause")
        if self._has_conditional:
            raise ValueError(
                "FilterBuilder accepts at most one top-level conditional "
                "(or_/and_/not_); the server's grammar rejects multiple."
            )
        rendered: list[str] = []
        for c in clauses:
            if not isinstance(c, FilterBuilder):
                raise TypeError(
                    f"{keyword}_() arguments must be FilterBuilder instances, "
                    f"not {type(c).__name__}"
                )
            if c._has_conditional:
                raise ValueError(
                    f"{keyword}_() arguments cannot themselves contain "
                    "conditionals — the server permits only single-level "
                    "nesting."
                )
            if len(c._clauses) == 0:
                raise ValueError(
                    f"{keyword}_() arguments cannot be empty FilterBuilders"
                )
            if len(c._clauses) > 1:
                raise ValueError(
                    f"{keyword}_() arguments must each carry exactly one "
                    "filter clause — the server's grammar permits only flat "
                    "filters inside a conditional, not compound AND-chains. "
                    f"Got a FilterBuilder with {len(c._clauses)} clauses."
                )
            rendered.append(c._clauses[0])
        self._clauses.append(f"{keyword}({','.join(rendered)})")
        self._has_conditional = True
        return self
