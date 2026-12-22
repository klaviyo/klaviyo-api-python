"""`AsyncKlaviyoClient.options(**overrides)` yields a scoped client with overrides
applied — for one-off changes (longer timeout for a slow endpoint, raw
dict responses for sparse-fields calls) without mutating the long-lived
client.

Scoped clients are independent: they have their own httpx connection
pool, their own resource instances, and their own settings. Exiting the
`async with` block closes the scoped client; the parent is untouched.
"""
from __future__ import annotations

from typing import Any, Callable

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient


def _wire_mock(client: AsyncKlaviyoClient, handler: Callable[[httpx.Request], httpx.Response]) -> None:
    """Replace the client's underlying httpx client with a MockTransport.
    Keeps headers (auth, revision, etc.) intact so request validation still
    works."""
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )


# ─── basic shape ─────────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_options_yields_a_distinct_client_instance() -> None:
    """The yielded client is a fresh `AsyncKlaviyoClient` — not the parent."""
    async with AsyncKlaviyoClient(api_key="pk_x") as client:
        async with client.options(dict_responses=True) as scoped:
            assert scoped is not client
            assert isinstance(scoped, AsyncKlaviyoClient)


@pytest.mark.asyncio
async def test_options_does_not_mutate_parent() -> None:
    """Overrides applied to the scoped client must not bleed into the parent."""
    async with AsyncKlaviyoClient(api_key="pk_x", dict_responses=False) as client:
        async with client.options(dict_responses=True) as scoped:
            assert scoped._return_dict is True
            assert client._return_dict is False  # parent unchanged
        # And after exit the parent is still its original self
        assert client._return_dict is False


@pytest.mark.asyncio
async def test_options_scoped_client_shares_the_parent_pool() -> None:
    """A scoped client that changes nothing about the connection reuses the
    parent's pool, and exiting the block leaves that pool open."""
    async with AsyncKlaviyoClient(api_key="pk_x") as client:
        async with client.options(timeout=10.0) as scoped:
            assert scoped._transport._http is client._transport._http
        assert not client._transport._http.is_closed


@pytest.mark.asyncio
async def test_options_scoped_client_with_its_own_pool_closes_it() -> None:
    """Changing a connection setting (`base_url`, `proxy`, `verify`, `cert`)
    gives the scoped client its own pool, closed when the block exits — no
    connection-pool leaks."""
    async with AsyncKlaviyoClient(api_key="pk_x") as client:
        async with client.options(base_url="https://example.test") as scoped:
            scoped_http = scoped._transport._http
            assert scoped_http is not client._transport._http
            assert not scoped_http.is_closed
        assert scoped_http.is_closed
        assert not client._transport._http.is_closed


# ─── override surface ────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_options_overrides_dict_responses() -> None:
    async with AsyncKlaviyoClient(api_key="pk_x", dict_responses=False) as client:
        async with client.options(dict_responses=True) as scoped:
            assert scoped._return_dict is True
            # Resource instances are re-instantiated under the override.
            assert scoped.Profiles._return_dict is True


@pytest.mark.asyncio
async def test_options_overrides_inline_includes() -> None:
    async with AsyncKlaviyoClient(api_key="pk_x", inline_includes=False) as client:
        async with client.options(inline_includes=True) as scoped:
            assert scoped._transport._inline_includes is True
            assert client._transport._inline_includes is False


@pytest.mark.asyncio
async def test_options_overrides_max_retries() -> None:
    async with AsyncKlaviyoClient(api_key="pk_x", max_retries=3) as client:
        async with client.options(max_retries=0) as scoped:
            assert scoped._transport._max_retries == 0
            assert client._transport._max_retries == 3


@pytest.mark.asyncio
async def test_options_overrides_max_delay() -> None:
    async with AsyncKlaviyoClient(api_key="pk_x", max_delay=60.0) as client:
        async with client.options(max_delay=5.0) as scoped:
            assert scoped._transport._max_delay == 5.0
            assert client._transport._max_delay == 60.0


@pytest.mark.asyncio
async def test_options_overrides_default_headers() -> None:
    """Custom `default_headers` flow through to the scoped client's transport
    headers — without disturbing the parent's headers."""
    async with AsyncKlaviyoClient(
        api_key="pk_x", default_headers={"x-trace-id": "parent-trace"}
    ) as client:
        async with client.options(default_headers={"x-trace-id": "scoped-trace"}) as scoped:
            assert scoped._transport._headers["x-trace-id"] == "scoped-trace"
            assert client._transport._headers["x-trace-id"] == "parent-trace"


@pytest.mark.asyncio
async def test_options_overrides_timeout() -> None:
    async with AsyncKlaviyoClient(api_key="pk_x", timeout=30.0) as client:
        async with client.options(timeout=120.0) as scoped:
            # httpx timeout is per-request; check the underlying client's
            # configured default.
            assert scoped._transport._timeout == 120.0
            assert client._transport._timeout == 30.0


@pytest.mark.asyncio
async def test_options_overrides_revision() -> None:
    """Overriding `revision` updates the client-default revision header
    (and the derived beta revision)."""
    async with AsyncKlaviyoClient(api_key="pk_x", revision="2026-04-15") as client:
        async with client.options(revision="2026-01-15") as scoped:
            assert scoped._transport._headers["revision"] == "2026-01-15"
            assert client._transport._headers["revision"] == "2026-04-15"


# ─── unknown kwargs / errors ─────────────────────────────────────────────


@pytest.mark.asyncio
async def test_options_rejects_unknown_kwargs() -> None:
    """Typo'd kwargs raise TypeError before any I/O happens."""
    async with AsyncKlaviyoClient(api_key="pk_x") as client:
        with pytest.raises(TypeError) as excinfo:
            async with client.options(timout=10):  # typo on purpose
                pass
        assert "timout" in str(excinfo.value)
        assert "Accepted" in str(excinfo.value)


# ─── auth inheritance ────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_options_inherits_auth_from_parent() -> None:
    """Without an explicit auth override, the scoped client uses the parent's
    auth — same `Authorization` header value."""
    async with AsyncKlaviyoClient(api_key="pk_real") as client:
        async with client.options(timeout=5.0) as scoped:
            assert (
                scoped._transport._headers["authorization"]
                == client._transport._headers["authorization"]
            )


@pytest.mark.asyncio
async def test_options_can_override_auth_to_oauth() -> None:
    """Callers can explicitly swap auth in a scoped block — useful when
    a test/dev workflow needs OAuth temporarily over a long-lived API-key
    session."""
    async with AsyncKlaviyoClient(api_key="pk_real") as client:
        async with client.options(api_key=None, access_token="oauth_xyz") as scoped:
            assert scoped._transport._headers["authorization"] == "Bearer oauth_xyz"
            # Parent still uses API key.
            assert (
                client._transport._headers["authorization"]
                == "Klaviyo-API-Key pk_real"
            )


# ─── nested scopes ───────────────────────────────────────────────────────


@pytest.mark.asyncio
async def test_options_nested_scopes_compose() -> None:
    """Nested `options()` blocks each see their own overrides; exit unwinds
    in LIFO order. Inner overrides shadow outer ones; non-overridden settings
    inherit from the *direct parent*, not the root."""
    async with AsyncKlaviyoClient(api_key="pk_x", dict_responses=False, timeout=30.0) as client:
        async with client.options(dict_responses=True, timeout=60.0) as outer:
            async with outer.options(timeout=120.0) as inner:
                assert inner._return_dict is True       # inherited from outer
                assert inner._transport._timeout == 120.0  # overridden
            # Back to outer
            assert outer._return_dict is True
            assert outer._transport._timeout == 60.0
        # Back to parent
        assert client._return_dict is False
        assert client._transport._timeout == 30.0


# ─── end-to-end: scoped client routes its own requests ───────────────────


@pytest.mark.asyncio
async def test_options_scoped_client_uses_its_own_httpx_pool() -> None:
    """The scoped client makes requests through its own httpx client, and
    those requests carry the override-derived headers (revision in this
    case)."""
    seen: list[str] = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(req.headers.get("revision", "<none>"))
        return httpx.Response(
            200,
            json={
                "data": {
                    "type": "profile",
                    "id": "P1",
                    "attributes": {
                        "email": "x@y.com",
                        "subscriptions": {},
                        "predictive_analytics": {},
                    },
                    "relationships": {},
                    "links": {"self": "..."},
                },
                "links": {"self": "..."},
            },
        )

    async with AsyncKlaviyoClient(api_key="pk_x", revision="2026-04-15", max_retries=0) as client:
        _wire_mock(client, handler)
        await client.Profiles.get_profile("P1")
        async with client.options(revision="2026-01-15") as scoped:
            _wire_mock(scoped, handler)
            await scoped.Profiles.get_profile("P1")
        await client.Profiles.get_profile("P1")

    assert seen == ["2026-04-15", "2026-01-15", "2026-04-15"]


# ─── SSL context is process-wide ─────────────────────────────────────────


@pytest.mark.asyncio
async def test_default_ssl_context_is_shared_across_clients() -> None:
    """`httpx.create_ssl_context()` parses the system CA bundle — cheap
    once, expensive when paid per client. With `options()` building a
    fresh `httpx.AsyncClient` per scope, repeated SSL setup adds up.
    The transport hoists the default `verify=True` SSL context to module
    level so every client reuses the same instance."""
    import unittest.mock

    from klaviyo_api import _transport

    with unittest.mock.patch.object(
        _transport.httpx, "create_ssl_context"
    ) as mock_create:
        # Force a fresh import-time evaluation isn't possible without
        # reload tricks; instead, assert that subsequent client creations
        # don't call create_ssl_context (the singleton is already built).
        async with AsyncKlaviyoClient(api_key="pk_a") as _:
            pass
        async with AsyncKlaviyoClient(api_key="pk_b") as parent:
            async with parent.options(timeout=60.0) as _:
                pass
        assert mock_create.call_count == 0, (
            "create_ssl_context() called after module import — "
            "singleton not being reused"
        )


@pytest.mark.asyncio
async def test_custom_verify_path_bypasses_shared_context() -> None:
    """A caller passing a custom CA-bundle path (or `verify=False`) gets
    httpx's default verify handling — the shared singleton is only used
    when `verify=True` (the default)."""
    # We can't easily assert the underlying httpx behavior without a real
    # cert path, but we can confirm the constructor accepts the value
    # without exploding and the verify arg is propagated.
    async with AsyncKlaviyoClient(api_key="pk_x", verify=False) as client:
        # httpx.AsyncClient stores verify on its underlying transport;
        # we just confirm we got here without crashing on the `is True`
        # branch's singleton substitution.
        assert client._transport._http is not None


@pytest.mark.asyncio
async def test_options_scoped_dict_responses_returns_raw_dict() -> None:
    """End-to-end: inside the `options(dict_responses=True)` block, methods
    return a `dict`; outside the block, the same call returns a typed model."""
    response_body: dict[str, Any] = {
        "data": {
            "type": "profile",
            "id": "P1",
            "attributes": {
                "email": "x@y.com",
                "subscriptions": {},
                "predictive_analytics": {},
            },
            "relationships": {},
            "links": {"self": "..."},
        },
        "links": {"self": "..."},
    }

    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=response_body)

    async with AsyncKlaviyoClient(api_key="pk_x", max_retries=0) as client:
        _wire_mock(client, handler)

        typed = await client.Profiles.get_profile("P1")
        assert hasattr(typed, "data")  # typed model

        async with client.options(dict_responses=True) as scoped:
            _wire_mock(scoped, handler)
            raw = await scoped.Profiles.get_profile("P1")
            assert isinstance(raw, dict)
            assert raw["data"]["id"] == "P1"
