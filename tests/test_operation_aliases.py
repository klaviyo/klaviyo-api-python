"""Spec ops with `x-klaviyo-operation-aliases` get class-level deprecated
alias methods that forward to the canonical operationId. Same mechanism
will absorb any future spec rename without breaking existing callers.
"""
from __future__ import annotations

import warnings

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient


_FAKE_LIST_RESPONSE = {"data": [], "links": {"self": "https://a.klaviyo.com/api/campaigns/cancel-job"}}


def _client(handler):  # type: ignore[no-untyped-def]
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    return client


def test_alias_method_exists_on_resource() -> None:
    """Spec carries `update_campaign_send_job` as alias for
    `cancel_campaign_send` — both attrs must resolve."""
    client = AsyncKlaviyoClient(api_key="pk_x")
    assert hasattr(client.Campaigns, "cancel_campaign_send")
    assert hasattr(client.Campaigns, "update_campaign_send_job")
    # The alias must NOT be the same function object as the primary —
    # it's a wrapper that emits the deprecation warning.
    assert client.Campaigns.update_campaign_send_job.__func__ is not (
        client.Campaigns.cancel_campaign_send.__func__
    )


@pytest.mark.asyncio
async def test_alias_call_warns_and_forwards() -> None:
    """Calling the alias emits DeprecationWarning naming both methods,
    then dispatches to the primary — same wire request either way."""
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json={
            "data": {
                "type": "campaign-send-job",
                "id": "JOB1",
                "attributes": {"status": "cancelled"},
                "links": {"self": "https://a.klaviyo.com/api/campaign-send-jobs/JOB1"},
            }
        })

    client = _client(handler)
    body = {
        "data": {
            "type": "campaign-send-job",
            "id": "JOB1",
            "attributes": {"action": "cancel"},
        }
    }

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        # Call the deprecated alias.
        await client.Campaigns.update_campaign_send_job("JOB1", body=body)

    deprecations = [w for w in caught if issubclass(w.category, DeprecationWarning)]
    assert len(deprecations) == 1
    msg = str(deprecations[0].message)
    assert "update_campaign_send_job" in msg
    assert "cancel_campaign_send" in msg

    # Same request shape as calling the primary.
    assert len(captured) == 1
    assert captured[0].method == "PATCH"
    await client.aclose()


@pytest.mark.asyncio
async def test_primary_call_does_not_warn() -> None:
    """The canonical `operationId` method is unchanged — no deprecation."""
    def handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={
            "data": {
                "type": "campaign-send-job",
                "id": "JOB1",
                "attributes": {"status": "cancelled"},
                "links": {"self": "https://a.klaviyo.com/api/campaign-send-jobs/JOB1"},
            }
        })

    client = _client(handler)
    body = {"data": {"type": "campaign-send-job", "id": "JOB1", "attributes": {"action": "cancel"}}}

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        await client.Campaigns.cancel_campaign_send("JOB1", body=body)

    assert not [w for w in caught if issubclass(w.category, DeprecationWarning)]
    await client.aclose()
