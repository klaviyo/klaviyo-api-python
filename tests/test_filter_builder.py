"""FilterBuilder serializes Klaviyo filter expressions for the `filter=`
kwarg on list endpoints. The wire format matches the legacy SDK's, except
that whitespace inside values is kept."""
from __future__ import annotations

from datetime import datetime, timezone

import httpx
import pytest

from klaviyo_api import FilterBuilder, KlaviyoClient


def test_equals_string() -> None:
    f = FilterBuilder().equals("email", "x@y.com")
    assert f.build() == 'equals(email,"x@y.com")'


def test_equals_int_no_quotes() -> None:
    f = FilterBuilder().equals("count", 5)
    assert f.build() == "equals(count,5)"


def test_equals_bool() -> None:
    f = FilterBuilder().equals("active", True)
    assert f.build() == "equals(active,true)"


def test_chained_clauses_join_with_comma() -> None:
    f = FilterBuilder().equals("a", 1).equals("b", "x")
    assert f.build() == 'equals(a,1),equals(b,"x")'


def test_str_returns_built_filter() -> None:
    f = FilterBuilder().equals("a", 1)
    assert str(f) == f.build()


def test_any_with_strings() -> None:
    f = FilterBuilder().any("email", ["a@x.com", "b@x.com"])
    assert f.build() == 'any(email,["a@x.com","b@x.com"])'


def test_any_takes_a_typed_list_or_a_tuple() -> None:
    # A `list[str]` variable must type-check: `list` is invariant, so the
    # parameter is a `Sequence`.
    emails: list[str] = ["a@x.com", "b@x.com"]
    assert FilterBuilder().any("email", emails).build() == 'any(email,["a@x.com","b@x.com"])'
    assert FilterBuilder().any("id", (1, 2)).build() == "any(id,[1,2])"


def test_any_rejects_non_list() -> None:
    with pytest.raises(TypeError, match="must be a list"):
        FilterBuilder().any("email", "single")  # type: ignore[arg-type]


def test_any_rejects_empty_list() -> None:
    with pytest.raises(ValueError, match="empty list"):
        FilterBuilder().any("email", [])


def test_any_rejects_mixed_types() -> None:
    with pytest.raises(TypeError, match="same type"):
        FilterBuilder().any("email", ["a", 1])  # type: ignore[list-item]


def test_greater_than_datetime_unquoted() -> None:
    """Klaviyo expects bare ISO-8601 datetimes in filter values, no quotes."""
    when = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
    f = FilterBuilder().greater_than("created", when)
    assert f.build() == "greater-than(created,2026-01-01T12:00:00+00:00)"


def test_less_than_int() -> None:
    assert FilterBuilder().less_than("score", 50).build() == "less-than(score,50)"


def test_less_than_rejects_string() -> None:
    with pytest.raises(TypeError):
        FilterBuilder().less_than("score", "50")  # type: ignore[arg-type]


def test_contains_single() -> None:
    f = FilterBuilder().contains("name", "ali")
    assert f.build() == 'contains(name,"ali")'


def test_contains_any_list() -> None:
    f = FilterBuilder().contains_any("name", ["foo", "bar"])
    assert f.build() == 'contains-any(name,["foo","bar"])'


def test_contains_rejects_non_string() -> None:
    with pytest.raises(TypeError):
        FilterBuilder().contains("name", 5)  # type: ignore[arg-type]


def test_starts_with_and_ends_with() -> None:
    f = FilterBuilder().starts_with("name", "Mr.").ends_with("name", "Esq.")
    assert f.build() == 'starts-with(name,"Mr."),ends-with(name,"Esq.")'


def test_has_field() -> None:
    f = FilterBuilder().has("phone_number")
    assert f.build() == "has(phone_number)"


def test_field_must_be_string() -> None:
    with pytest.raises(TypeError, match="field must be a string"):
        FilterBuilder().equals(123, "x")  # type: ignore[arg-type]


def test_realistic_chain() -> None:
    """Mirror the sync README's example — same wire format."""
    when = datetime(2023, 8, 15, 12, 30, 0, tzinfo=timezone.utc)
    f = (
        FilterBuilder()
        .any("email", ["sarah.mason@klaviyo-demo.com", "sm@klaviyo-demo.com"])
        .greater_than("created", when)
    )
    assert f.build() == (
        'any(email,["sarah.mason@klaviyo-demo.com","sm@klaviyo-demo.com"]),'
        "greater-than(created,2023-08-15T12:30:00+00:00)"
    )


def test_empty_builder_returns_empty_string() -> None:
    assert FilterBuilder().build() == ""


def test_whitespace_in_value_is_preserved() -> None:
    """Don't mangle legitimate spaces in user values. The sync SDK strips
    all whitespace inside the constructed clause, which silently corrupts
    values like 'John Smith'. We deliberately don't mirror that."""
    f = FilterBuilder().equals("name", "John Smith")
    assert f.build() == 'equals(name,"John Smith")'


# ─── equals(field, None) for null match ─────────────────────────────────


def test_equals_none_renders_as_null() -> None:
    f = FilterBuilder().equals("deleted_at", None)
    assert f.build() == "equals(deleted_at,null)"


def test_equals_none_chains_with_other_clauses() -> None:
    f = FilterBuilder().equals("subscribed", True).equals("deleted_at", None)
    assert f.build() == "equals(subscribed,true),equals(deleted_at,null)"


# ─── or_ ────────────────────────────────────────────────────────────────


def test_or_two_clauses() -> None:
    f = FilterBuilder().or_(
        FilterBuilder().equals("country", "US"),
        FilterBuilder().equals("country", "CA"),
    )
    assert f.build() == 'or(equals(country,"US"),equals(country,"CA"))'


def test_or_single_clause_renders_as_or_of_one() -> None:
    f = FilterBuilder().or_(FilterBuilder().equals("a", 1))
    assert f.build() == "or(equals(a,1))"


def test_or_with_zero_clauses_raises() -> None:
    with pytest.raises(ValueError, match="at least one clause"):
        FilterBuilder().or_()


def test_or_argument_must_be_filterbuilder() -> None:
    with pytest.raises(TypeError, match="must be FilterBuilder"):
        FilterBuilder().or_("equals(a,1)")  # type: ignore[arg-type]


def test_or_rejects_empty_subbuilder() -> None:
    with pytest.raises(ValueError, match="cannot be empty"):
        FilterBuilder().or_(FilterBuilder())


def test_or_rejects_compound_subbuilder() -> None:
    """Sub-builder with multiple clauses would need nested AND inside OR,
    which the server's grammar forbids."""
    compound = FilterBuilder().equals("a", 1).equals("b", 2)
    with pytest.raises(ValueError, match="exactly one filter clause"):
        FilterBuilder().or_(compound, FilterBuilder().equals("c", 3))


def test_or_rejects_nested_conditional_subbuilder() -> None:
    nested = FilterBuilder().or_(
        FilterBuilder().equals("a", 1), FilterBuilder().equals("b", 2)
    )
    with pytest.raises(ValueError, match="contain conditionals"):
        FilterBuilder().or_(nested, FilterBuilder().equals("c", 3))


def test_or_alongside_flat_and() -> None:
    """Mixed top-level: filters AND a single conditional. The server
    accepts this — flat filters before/after a conditional combine via AND."""
    f = (
        FilterBuilder()
        .equals("subscribed", True)
        .or_(
            FilterBuilder().equals("country", "US"),
            FilterBuilder().equals("country", "CA"),
        )
    )
    assert f.build() == (
        'equals(subscribed,true),or(equals(country,"US"),equals(country,"CA"))'
    )


def test_or_then_and_clauses_after() -> None:
    f = (
        FilterBuilder()
        .or_(
            FilterBuilder().equals("a", 1),
            FilterBuilder().equals("b", 2),
        )
        .equals("active", True)
    )
    assert f.build() == "or(equals(a,1),equals(b,2)),equals(active,true)"


def test_only_one_top_level_conditional() -> None:
    f = FilterBuilder().or_(
        FilterBuilder().equals("a", 1), FilterBuilder().equals("b", 2)
    )
    with pytest.raises(ValueError, match="at most one top-level conditional"):
        f.or_(FilterBuilder().equals("c", 3), FilterBuilder().equals("d", 4))


# ─── not_ ───────────────────────────────────────────────────────────────


def test_not_single_clause() -> None:
    f = FilterBuilder().not_(FilterBuilder().equals("status", "deleted"))
    assert f.build() == 'not(equals(status,"deleted"))'


def test_not_alongside_other_filters() -> None:
    f = (
        FilterBuilder()
        .equals("subscribed", True)
        .not_(FilterBuilder().equals("status", "deleted"))
    )
    assert f.build() == (
        'equals(subscribed,true),not(equals(status,"deleted"))'
    )


def test_not_argument_must_be_filterbuilder() -> None:
    with pytest.raises(TypeError, match="must be FilterBuilder"):
        FilterBuilder().not_("equals(a,1)")  # type: ignore[arg-type]


# ─── and_ ───────────────────────────────────────────────────────────────


def test_and_explicit() -> None:
    f = FilterBuilder().and_(
        FilterBuilder().equals("a", 1),
        FilterBuilder().equals("b", 2),
    )
    assert f.build() == "and(equals(a,1),equals(b,2))"


def test_and_only_one_top_level_conditional() -> None:
    f = FilterBuilder().and_(
        FilterBuilder().equals("a", 1), FilterBuilder().equals("b", 2)
    )
    with pytest.raises(ValueError, match="at most one top-level conditional"):
        f.or_(FilterBuilder().equals("c", 3))


def test_filter_argument_takes_a_builder() -> None:
    sent: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={"data": [], "links": {"self": "x"}})

    client = KlaviyoClient(api_key="pk_test", max_retries=0)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    # No `str()`: the parameter is typed to take the builder.
    client.Profiles.get_profiles(filter=FilterBuilder().equals("email", "a@b.com"))
    assert sent[0].url.params["filter"] == 'equals(email,"a@b.com")'


def test_non_ascii_values_are_sent_as_themselves() -> None:
    # The API compares filter text literally: an escaped "Zo\u00eb" matches nothing.
    assert FilterBuilder().equals("name", "Zoë").build() == 'equals(name,"Zoë")'
    assert FilterBuilder().any("name", ["Zoë", "日本"]).build() == 'any(name,["Zoë","日本"])'


def _filter_sent_for(value: object) -> str:
    sent: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={"data": [], "links": {"self": "x"}})

    client = KlaviyoClient(api_key="pk_test", max_retries=0)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    client.Profiles.get_profiles(filter=value)  # type: ignore[arg-type]
    return sent[0].url.params["filter"]


def test_filter_argument_takes_a_string() -> None:
    assert _filter_sent_for('equals(email,"a@b.com")') == 'equals(email,"a@b.com")'


def test_filter_argument_takes_the_legacy_builder() -> None:
    # Code moving from `KlaviyoAPI` one call at a time may still build its
    # filters with the legacy builder, which has `build()` but no `__str__`.
    from klaviyo_api.filter_builder import FilterBuilder as LegacyFilterBuilder

    legacy = LegacyFilterBuilder()
    legacy.equals("email", "a@b.com")  # the legacy builder doesn't chain
    assert _filter_sent_for(legacy) == 'equals(email,"a@b.com")'


@pytest.mark.parametrize("value", [42, ["equals(a,1)"], object()])
def test_filter_argument_rejects_other_types(value: object) -> None:
    with pytest.raises(TypeError, match="filter must be a str or a FilterBuilder"):
        _filter_sent_for(value)
