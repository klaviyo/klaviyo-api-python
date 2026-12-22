"""Auth-header construction at client init."""
from __future__ import annotations

import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoAuthError


def test_api_key_sets_klaviyo_api_key_header() -> None:
    client = AsyncKlaviyoClient(api_key="pk_test_xxx")
    headers = client._transport._headers
    assert headers["authorization"] == "Klaviyo-API-Key pk_test_xxx"


def test_access_token_sets_bearer_header() -> None:
    client = AsyncKlaviyoClient(access_token="oauth_xyz")
    headers = client._transport._headers
    assert headers["authorization"] == "Bearer oauth_xyz"


def test_no_credential_raises() -> None:
    with pytest.raises(KlaviyoAuthError, match="one of api_key or access_token"):
        AsyncKlaviyoClient()


def test_both_credentials_raises() -> None:
    with pytest.raises(KlaviyoAuthError, match="exactly one"):
        AsyncKlaviyoClient(api_key="pk", access_token="oauth")


def test_revision_override() -> None:
    overridden = AsyncKlaviyoClient(api_key="pk_x", revision="2026-07-15")
    assert overridden._transport._headers["revision"] == "2026-07-15"
