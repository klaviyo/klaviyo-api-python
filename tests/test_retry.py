"""Retry behavior on transient failures (429/503/504/524)."""
from __future__ import annotations

import asyncio

from typing import Any

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoAPIError


async def _run(client: AsyncKlaviyoClient, *, do_sleep: bool = False) -> dict[str, Any]:
    if not do_sleep:
        # collapse the sleep so tests don't actually wait through backoff
        client._transport._sleep_for = lambda *_args: 0.0  # type: ignore[method-assign]
    result = await client.Accounts.get_accounts()
    assert isinstance(result, dict)
    return result


def _mock_transport(responses: list[httpx.Response]) -> httpx.MockTransport:
    iterator = iter(responses)

    def handler(request: httpx.Request) -> httpx.Response:
        return next(iterator)

    return httpx.MockTransport(handler)


@pytest.mark.asyncio
async def test_retries_429_then_succeeds() -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=3, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=_mock_transport([
            httpx.Response(429, headers={"retry-after": "0"}, json={"err": "throttled"}),
            httpx.Response(200, json={"data": []}),
        ]),
    )
    result = await _run(client)
    assert result == {"data": []}
    await client.aclose()


@pytest.mark.asyncio
async def test_gives_up_after_max_retries() -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=2, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=_mock_transport([
            httpx.Response(503, json={"err": "down"}),
            httpx.Response(503, json={"err": "down"}),
            httpx.Response(503, json={"err": "down"}),
        ]),
    )
    with pytest.raises(KlaviyoAPIError) as exc:
        await _run(client)
    assert exc.value.status == 503
    await client.aclose()


@pytest.mark.asyncio
async def test_does_not_retry_on_4xx_other_than_429() -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=5, dict_responses=True)
    calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(404, json={"err": "not found"})

    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    with pytest.raises(KlaviyoAPIError):
        await _run(client)
    assert calls == 1
    await client.aclose()


@pytest.mark.asyncio
async def test_retry_after_is_a_minimum_not_an_average() -> None:
    """Server-specified Retry-After is a floor — never sleep less than that
    or we'll just earn another 429. Jitter is added on top, capped by
    max_delay."""
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=1, max_delay=10.0)
    response_429 = httpx.Response(429, headers={"retry-after": "5"}, json={})
    for _ in range(20):
        sleep = client._transport._sleep_for(attempt=1, response=response_429)
        assert sleep is not None
        assert sleep >= 5.0
        assert sleep <= 10.0  # capped by max_delay


@pytest.mark.asyncio
async def test_retry_after_longer_than_max_delay_is_waited_out() -> None:
    """As in the legacy SDK, a `Retry-After` is honored however long it is:
    `max_delay` caps only the exponential backoff. Retrying earlier would
    just earn another 429."""
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=1, max_delay=2.0)
    response_429 = httpx.Response(429, headers={"retry-after": "60"}, json={})
    delay = client._transport._sleep_for(attempt=1, response=response_429)
    assert 60.0 <= delay <= 61.0


@pytest.mark.asyncio
async def test_a_long_retry_after_is_waited_out_through_request(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """End-to-end: a 429 with `Retry-After: 60` and `max_delay=2` waits
    about 60s, then the retry succeeds."""
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=3, max_delay=2.0, dict_responses=True)
    responses = [
        httpx.Response(429, headers={"retry-after": "60"}, json={"err": "throttled"}),
        httpx.Response(200, json={"data": []}),
    ]
    slept: list[float] = []

    async def fake_sleep(seconds: float) -> None:
        slept.append(seconds)

    monkeypatch.setattr(asyncio, "sleep", fake_sleep)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(lambda _req: responses.pop(0)),
    )
    assert await client.Accounts.get_accounts() == {"data": []}
    assert len(slept) == 1 and slept[0] >= 60.0
    await client.aclose()


@pytest.mark.parametrize("retry_after", ["0", "5", "30"])
def test_retry_after_is_waited_exactly(retry_after: str) -> None:
    """A `Retry-After` is honored as given: jitter never extends it (a
    `Retry-After: 30` used to wait up to 60s)."""
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=1, max_delay=60.0)
    response_429 = httpx.Response(429, headers={"retry-after": retry_after}, json={})
    for _ in range(20):
        assert client._transport._sleep_for(attempt=1, response=response_429) == float(retry_after)


@pytest.mark.parametrize("retry_after", ["inf", "Infinity", "nan", "-inf", "soon"])
def test_a_non_finite_or_unparsable_retry_after_falls_back_to_backoff(retry_after: str) -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=1, max_delay=10.0)
    response_429 = httpx.Response(429, headers={"retry-after": retry_after}, json={})
    delay = client._transport._sleep_for(attempt=1, response=response_429)
    assert 0.5 <= delay <= 1.0  # the first backoff step


def test_backoff_doesnt_overflow_for_a_huge_attempt_count() -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=5000, max_delay=7.0)
    delay = client._transport._sleep_for(attempt=2000, response=None)
    assert 3.5 <= delay <= 7.0


def test_max_delay_zero_means_no_backoff_sleep() -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=3, max_delay=0.0)
    response_500 = httpx.Response(500, json={})
    for attempt in (1, 2, 3):
        assert client._transport._sleep_for(attempt=attempt, response=response_500) == 0.0
        assert client._transport._sleep_for(attempt=attempt, response=None) == 0.0
