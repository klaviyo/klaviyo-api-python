"""Regression: caller-provided default_headers must not override the validated
auth, revision, or accept headers."""
from __future__ import annotations

from klaviyo_api import AsyncKlaviyoClient


def test_default_headers_cannot_override_authorization() -> None:
    client = AsyncKlaviyoClient(
        api_key="pk_real",
        default_headers={"Authorization": "Bearer SHOULD_NOT_WIN"},
    )
    assert client._transport._headers["authorization"] == "Klaviyo-API-Key pk_real"


def test_default_headers_cannot_override_revision() -> None:
    client = AsyncKlaviyoClient(
        api_key="pk_x",
        revision="2026-04-15",
        default_headers={"revision": "SOME_FAKE_REVISION"},
    )
    assert client._transport._headers["revision"] == "2026-04-15"


def test_default_headers_cannot_override_accept() -> None:
    client = AsyncKlaviyoClient(
        api_key="pk_x",
        default_headers={"accept": "text/plain"},
    )
    assert client._transport._headers["accept"] == "application/vnd.api+json"


def test_default_headers_lowercase_authorization_does_not_override() -> None:
    """HTTP headers are case-insensitive; lowercased keys must not slip past
    the protection."""
    client = AsyncKlaviyoClient(
        api_key="pk_real",
        default_headers={"authorization": "Bearer SHOULD_NOT_WIN"},
    )
    auth = client._transport._headers["authorization"]
    assert auth == "Klaviyo-API-Key pk_real"
    # And only one Authorization entry — not two competing ones.
    assert sum(1 for k in client._transport._headers if k.lower() == "authorization") == 1


def test_default_headers_uppercase_revision_does_not_override() -> None:
    client = AsyncKlaviyoClient(
        api_key="pk_x",
        revision="2026-04-15",
        default_headers={"REVISION": "WRONG"},
    )
    assert client._transport._headers["revision"] == "2026-04-15"


def test_default_headers_extra_keys_pass_through() -> None:
    client = AsyncKlaviyoClient(
        api_key="pk_x",
        default_headers={"x-trace-id": "abc-123", "x-tenant": "tenant-7"},
    )
    headers = client._transport._headers
    assert headers["x-trace-id"] == "abc-123"
    assert headers["x-tenant"] == "tenant-7"
