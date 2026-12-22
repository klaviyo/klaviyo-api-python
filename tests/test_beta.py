"""Beta namespace: lazy warning, `.pre` revision header, isolation from
stable namespace."""
from __future__ import annotations

import sys
import warnings

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoBetaWarning
from klaviyo_api._transport import DEFAULT_REVISION


def _drop_beta_modules() -> None:
    """Force a clean re-import of `klaviyo_api.beta` so the warning
    fires again. Without this, Python's module cache silences the second
    test that touches beta in the same session."""
    for name in list(sys.modules):
        if name == "klaviyo_api.beta" or name.startswith("klaviyo_api.beta."):
            del sys.modules[name]


def _applications_beta_revision() -> str:
    """The revision beta Applications pins from its own spec. Beta resources
    keep the revision their endpoints declare, so this can trail
    `DEFAULT_REVISION` when the SDK is generated for a newer revision."""
    from klaviyo_api.beta.applications.api import _BETA_REVISION

    return _BETA_REVISION


def test_init_alone_does_not_warn() -> None:
    _drop_beta_modules()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        AsyncKlaviyoClient(api_key="pk_x")
    assert not [w for w in caught if issubclass(w.category, KlaviyoBetaWarning)]


def test_first_beta_access_warns_then_subsequent_does_not() -> None:
    _drop_beta_modules()
    client = AsyncKlaviyoClient(api_key="pk_x")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = client.beta.Applications
        first_count = sum(1 for w in caught if issubclass(w.category, KlaviyoBetaWarning))
        _ = client.beta.Applications
        total_count = sum(1 for w in caught if issubclass(w.category, KlaviyoBetaWarning))
    assert first_count == 1
    assert total_count == 1  # second access doesn't re-warn


def test_warning_message_names_the_resource() -> None:
    _drop_beta_modules()
    client = AsyncKlaviyoClient(api_key="pk_x")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = client.beta.Applications
    beta_warnings = [w for w in caught if issubclass(w.category, KlaviyoBetaWarning)]
    assert len(beta_warnings) == 1
    msg = str(beta_warnings[0].message)
    assert "client.beta.Applications" in msg
    assert ".pre" in msg


@pytest.mark.asyncio
async def test_beta_uses_pre_revision_header() -> None:
    _drop_beta_modules()
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(
            200,
            json={
                "data": [],
                "links": {"self": "https://a.klaviyo.com/api/applications"},
            },
        )

    client = AsyncKlaviyoClient(api_key="pk_x", revision=DEFAULT_REVISION, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", KlaviyoBetaWarning)
        await client.beta.Applications.get_applications()

    assert len(captured) == 1
    assert captured[0].headers["revision"] == _applications_beta_revision()
    assert captured[0].headers["revision"].endswith(".pre")
    await client.aclose()


@pytest.mark.asyncio
async def test_stable_keeps_default_revision_after_beta_call() -> None:
    """A beta call must not mutate the client's default revision header."""
    _drop_beta_modules()
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json={"data": []})

    client = AsyncKlaviyoClient(api_key="pk_x", revision=DEFAULT_REVISION, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", KlaviyoBetaWarning)
        await client.beta.Applications.get_applications()
    await client.Accounts.get_accounts()

    assert captured[0].headers["revision"] == _applications_beta_revision()  # beta
    assert captured[1].headers["revision"] == DEFAULT_REVISION  # stable, untouched
    await client.aclose()
