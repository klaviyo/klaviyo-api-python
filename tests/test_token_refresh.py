"""`refresh_access_token` callback: on a 401 (expired/invalid/revoked token),
fetch a fresh token, swap the Authorization header, and retry the request
once. A 403 (valid token, missing scope) must NOT trigger it."""

from __future__ import annotations

import asyncio

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoAPIError


def _install_handler(client: AsyncKlaviyoClient, handler) -> None:
    """Point the client's transport at a mock httpx transport, preserving the
    already-built auth/revision headers (the mock still sees them per call)."""
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )


@pytest.mark.asyncio
async def test_401_triggers_refresh_and_retries() -> None:
    seen_auth: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen_auth.append(request.headers.get("authorization"))
        if len(seen_auth) == 1:
            return httpx.Response(401, json={"err": "expired"})
        return httpx.Response(200, json={"data": []})

    def refresh() -> str:
        return "fresh_token"

    client = AsyncKlaviyoClient(
        access_token="stale_token",
        dict_responses=True,
        refresh_access_token=refresh,
    )
    _install_handler(client, handler)

    result = await client.Accounts.get_accounts()
    assert result == {"data": []}
    # First attempt used the stale token, second the refreshed one.
    assert seen_auth == ["Bearer stale_token", "Bearer fresh_token"]
    # The header is updated in place so subsequent calls use the new token.
    assert client._transport._headers["authorization"] == "Bearer fresh_token"
    await client.aclose()


@pytest.mark.asyncio
async def test_async_callback_is_awaited() -> None:
    async def refresh() -> str:
        await asyncio.sleep(0)
        return "async_token"

    calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        if calls == 1:
            return httpx.Response(401, json={"err": "expired"})
        return httpx.Response(200, json={"data": []})

    client = AsyncKlaviyoClient(
        access_token="stale", dict_responses=True, refresh_access_token=refresh
    )
    _install_handler(client, handler)

    assert await client.Accounts.get_accounts() == {"data": []}
    assert client._transport._headers["authorization"] == "Bearer async_token"
    await client.aclose()


@pytest.mark.asyncio
async def test_refresh_only_fires_once_per_request() -> None:
    """If the refreshed token still 401s, we surface the error rather than
    loop refreshing forever."""
    refresh_calls = 0
    request_calls = 0

    def refresh() -> str:
        nonlocal refresh_calls
        refresh_calls += 1
        return f"token_{refresh_calls}"

    def handler(_req: httpx.Request) -> httpx.Response:
        nonlocal request_calls
        request_calls += 1
        return httpx.Response(401, json={"err": "expired"})

    client = AsyncKlaviyoClient(
        access_token="stale", dict_responses=True, refresh_access_token=refresh
    )
    _install_handler(client, handler)

    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Accounts.get_accounts()
    assert exc.value.status == 401
    assert refresh_calls == 1  # exactly one refresh
    assert request_calls == 2  # original + one retry
    await client.aclose()


@pytest.mark.asyncio
async def test_403_does_not_trigger_refresh() -> None:
    """A 403 means the token is valid but lacks scope/permission — refreshing
    can't fix it, so the callback must not fire and there's no retry."""
    refresh_calls = 0
    request_calls = 0

    def refresh() -> str:
        nonlocal refresh_calls
        refresh_calls += 1
        return "new_token"

    def handler(_req: httpx.Request) -> httpx.Response:
        nonlocal request_calls
        request_calls += 1
        return httpx.Response(403, json={"err": "forbidden"})

    client = AsyncKlaviyoClient(
        access_token="stale", dict_responses=True, refresh_access_token=refresh
    )
    _install_handler(client, handler)

    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Accounts.get_accounts()
    assert exc.value.status == 403
    assert refresh_calls == 0  # callback never invoked on a 403
    assert request_calls == 1  # no retry
    await client.aclose()


@pytest.mark.asyncio
async def test_falsy_return_surfaces_original_401() -> None:
    def refresh() -> str:
        return ""  # couldn't get a token

    calls = 0

    def handler(_req: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(401, json={"err": "expired"})

    client = AsyncKlaviyoClient(
        access_token="stale", dict_responses=True, refresh_access_token=refresh
    )
    _install_handler(client, handler)

    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Accounts.get_accounts()
    assert exc.value.status == 401
    assert calls == 1  # no retry when refresh declines
    await client.aclose()


@pytest.mark.asyncio
async def test_no_callback_leaves_401_untouched() -> None:
    calls = 0

    def handler(_req: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(401, json={"err": "expired"})

    client = AsyncKlaviyoClient(access_token="stale", dict_responses=True)
    _install_handler(client, handler)

    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Accounts.get_accounts()
    assert exc.value.status == 401
    assert calls == 1
    await client.aclose()


@pytest.mark.asyncio
async def test_concurrent_401s_refresh_once() -> None:
    """A burst of concurrent requests that all 401 should invoke the callback
    a single time — the losers on the lock reuse the token it installed."""
    refresh_calls = 0

    async def refresh() -> str:
        nonlocal refresh_calls
        refresh_calls += 1
        await asyncio.sleep(0)  # yield so all coroutines pile onto the lock
        return "shared_token"

    def handler(request: httpx.Request) -> httpx.Response:
        if request.headers.get("authorization") == "Bearer shared_token":
            return httpx.Response(200, json={"data": []})
        return httpx.Response(401, json={"err": "expired"})

    client = AsyncKlaviyoClient(
        access_token="stale", dict_responses=True, refresh_access_token=refresh
    )
    _install_handler(client, handler)

    results = await asyncio.gather(*(client.Accounts.get_accounts() for _ in range(10)))
    assert all(r == {"data": []} for r in results)
    assert refresh_calls == 1
    await client.aclose()


def test_refresh_callback_round_trips_through_options() -> None:
    def refresh() -> str:
        return "x"

    client = AsyncKlaviyoClient(access_token="stale", refresh_access_token=refresh)
    assert client._init_kwargs["refresh_access_token"] is refresh
