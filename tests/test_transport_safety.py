"""Regressions for the transport's handling of TLS, credentials, redirects,
scoped clients, `raw_request` URLs, token-refresh callbacks, errors, retry
waits, logging, `request_options` and the legacy names' warning."""

from __future__ import annotations

import asyncio
import enum
import logging
import ssl
import subprocess
import sys
import threading
import warnings
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import certifi
import httpx
import pytest

from klaviyo_api import (
    AsyncKlaviyoClient,
    AuthenticationError,
    FilterBuilder,
    KlaviyoAPIError,
    KlaviyoClient,
    KlaviyoConnectionError,
    KlaviyoError,
)
from klaviyo_api._transport import _DEFAULT_SSL_CONTEXT, _REQUEST_OPTION_KEYS
from klaviyo_api._types import RequestOptions
from klaviyo_api.exceptions import KlaviyoAuthError

ROOT = Path(__file__).resolve().parent.parent
Handler = Callable[[httpx.Request], httpx.Response]


def _client(handler: Handler, **kwargs: Any) -> KlaviyoClient:
    kwargs.setdefault("max_retries", 0)
    kwargs.setdefault("api_key", "pk_test")
    client = KlaviyoClient(dict_responses=True, **kwargs)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    return client


def _async_client(handler: Handler, **kwargs: Any) -> AsyncKlaviyoClient:
    kwargs.setdefault("max_retries", 0)
    kwargs.setdefault("api_key", "pk_test")
    client = AsyncKlaviyoClient(dict_responses=True, **kwargs)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    return client


def _ok(_request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, json={"data": []})


# ─── TLS ──────────────────────────────────────────────────────────────────


def test_a_client_certificate_is_never_loaded_into_the_shared_context(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    loaded_into: list[ssl.SSLContext] = []
    monkeypatch.setattr(
        ssl.SSLContext, "load_cert_chain", lambda self, *_a, **_k: loaded_into.append(self)
    )
    with_cert = KlaviyoClient(api_key="pk_a", cert=("a.pem", "a.key"))
    without = KlaviyoClient(api_key="pk_b")
    assert len(loaded_into) == 1
    assert loaded_into[0] is not _DEFAULT_SSL_CONTEXT
    assert without._transport._http_kwargs["verify"] is _DEFAULT_SSL_CONTEXT
    assert with_cert._transport._http_kwargs["verify"] is loaded_into[0]


@pytest.mark.parametrize(
    "kwargs",
    [
        {"verify": certifi.where()},
        {"verify": Path(certifi.where()).parent.as_posix()},
        {"cert": "client.pem"},
        {"verify": False, "cert": ("client.pem", "client.key")},
    ],
)
def test_a_ca_path_or_cert_raises_no_httpx_deprecation_warning(
    monkeypatch: pytest.MonkeyPatch, kwargs: dict[str, Any]
) -> None:
    monkeypatch.setattr(ssl.SSLContext, "load_cert_chain", lambda *_a, **_k: None)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        KlaviyoClient(api_key="pk_x", **kwargs).close()
        AsyncKlaviyoClient(api_key="pk_x", **kwargs)


def test_options_on_a_shared_pool_reads_no_cert_files(monkeypatch: pytest.MonkeyPatch) -> None:
    loads: list[ssl.SSLContext] = []
    monkeypatch.setattr(ssl.SSLContext, "load_cert_chain", lambda self, *_a, **_k: loads.append(self))
    client = KlaviyoClient(api_key="pk_x", cert=("a.pem", "a.key"))
    assert len(loads) == 1
    # A scoped client on the parent's pool doesn't build a TLS context: the
    # cert file could be gone by now, and the pool never reads it.
    with client.options(max_retries=0) as scoped:
        assert scoped._transport._http is client._transport._http
    assert len(loads) == 1
    client.close()


def test_verify_takes_an_ssl_context() -> None:
    context = ssl.create_default_context()
    client = KlaviyoClient(api_key="pk_x", verify=context)
    assert client._transport._http_kwargs["verify"] is context
    with pytest.raises(ValueError, match="load_cert_chain"):
        KlaviyoClient(api_key="pk_x", verify=context, cert="client.pem")


# ─── Credentials ──────────────────────────────────────────────────────────


@pytest.mark.parametrize("key", ["pk_abc\n", " pk_abc ", "\tpk_abc\r\n"])
def test_surrounding_whitespace_is_removed_from_the_key(key: str) -> None:
    seen: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.headers["authorization"])
        return _ok(request)

    _client(handler, api_key=key).Accounts.get_accounts()
    assert seen == ["Klaviyo-API-Key pk_abc"]


@pytest.mark.parametrize("token", ["pk_SECRET 123", "pk_SECRET\n123", "pk_SECRÉT"])
def test_an_unusable_key_raises_without_the_secret(token: str) -> None:
    with pytest.raises(KlaviyoAuthError) as exc:
        KlaviyoClient(api_key=token)
    assert "SECR" not in str(exc.value)
    with pytest.raises(KlaviyoAuthError):
        AsyncKlaviyoClient(access_token=token)


def test_klaviyo_auth_error_is_a_klaviyo_error_and_a_value_error() -> None:
    assert issubclass(KlaviyoAuthError, KlaviyoError)
    assert issubclass(KlaviyoAuthError, ValueError)


def _expiring(valid: set[str]) -> Handler:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.headers["authorization"] in valid:
            return _ok(request)
        return httpx.Response(401, json={"errors": [{"code": "not_authenticated"}]})

    return handler


def test_a_refreshed_token_has_its_whitespace_removed() -> None:
    client = _client(
        _expiring({"Bearer fresh"}),
        api_key=None,
        access_token="stale",
        refresh_access_token=lambda: "fresh\n",
    )
    client.Accounts.get_accounts()
    assert client._transport._headers["authorization"] == "Bearer fresh"


def test_an_unusable_refreshed_token_raises_without_the_secret() -> None:
    client = _client(
        _expiring(set()),
        api_key=None,
        access_token="stale",
        refresh_access_token=lambda: "SECRET token",
    )
    with pytest.raises(KlaviyoAuthError) as exc:
        client.Accounts.get_accounts()
    assert "SECRET" not in str(exc.value)


def test_a_rejected_header_never_reaches_the_error_message() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        raise httpx.LocalProtocolError("Illegal header value b'Klaviyo-API-Key SECRET'")

    client = _client(handler)
    with pytest.raises(KlaviyoConnectionError) as exc:
        client.Accounts.get_accounts()
    assert "SECRET" not in str(exc.value)
    # Not chained either, so error trackers don't record the httpx message.
    assert exc.value.__cause__ is None and exc.value.__suppress_context__


# ─── Redirects and http:// ────────────────────────────────────────────────


def _redirect(_request: httpx.Request) -> httpx.Response:
    return httpx.Response(301, headers={"location": "https://a.klaviyo.com/api/lists/L1"})


def test_a_redirect_raises_instead_of_succeeding() -> None:
    client = _client(_redirect)
    for call in (
        lambda: client.Lists.delete_list("L1"),
        lambda: client.raw_request("POST", "/api/lists", json={"data": {}}),
        lambda: client.Accounts.get_accounts(),
    ):
        with pytest.raises(KlaviyoAPIError) as exc:
            call()
        assert type(exc.value) is KlaviyoAPIError
        assert exc.value.status == 301
        assert "redirected to https://a.klaviyo.com/api/lists/L1" in str(exc.value)


@pytest.mark.asyncio
async def test_a_redirect_raises_on_the_async_client() -> None:
    client = _async_client(_redirect)
    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Lists.delete_list("L1")
    assert exc.value.status == 301


@pytest.mark.parametrize("client_class", [KlaviyoClient, AsyncKlaviyoClient])
def test_an_http_base_url_is_refused_except_for_localhost(client_class: type) -> None:
    with pytest.raises(ValueError, match="https://"):
        client_class(api_key="pk_x", base_url="http://a.klaviyo.com")
    for local in ("http://localhost:8000", "http://127.0.0.1", "http://[::1]:8080", "http://app.localhost"):
        client_class(api_key="pk_x", base_url=local)


# ─── options() and the token ──────────────────────────────────────────────


def test_scoped_clients_share_the_parents_token_and_refreshes() -> None:
    valid = {"Bearer t1"}
    sent: list[str] = []
    issued: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request.headers["authorization"])
        return _expiring(valid)(request)

    def refresh() -> str:
        issued.append(f"t{len(issued) + 1}")
        return issued[-1]

    client = _client(handler, api_key=None, access_token="t0", refresh_access_token=refresh)
    client.Accounts.get_accounts()  # t0 401s, refreshes to t1
    for _ in range(3):
        with client.options(timeout=30) as scoped:
            scoped.Accounts.get_accounts()
    assert issued == ["t1"]
    assert sent[2:] == ["Bearer t1"] * 3

    # A refresh in a scoped client is the parent's too.
    valid.clear()
    valid.add("Bearer t2")
    with client.options(timeout=30) as scoped:
        scoped.Accounts.get_accounts()
    client.Accounts.get_accounts()
    assert issued == ["t1", "t2"]
    assert sent[-1] == "Bearer t2"


@pytest.mark.asyncio
async def test_async_scoped_clients_share_the_parents_token() -> None:
    issued: list[str] = []

    def refresh() -> str:
        issued.append("t1")
        return "t1"

    client = _async_client(
        _expiring({"Bearer t1"}), api_key=None, access_token="t0", refresh_access_token=refresh
    )
    await client.Accounts.get_accounts()
    for _ in range(3):
        async with client.options(timeout=30) as scoped:
            await scoped.Accounts.get_accounts()
    assert issued == ["t1"]


def test_scoped_clients_with_other_credentials_have_their_own() -> None:
    sent: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request.headers["authorization"])
        return _ok(request)

    client = _client(handler)
    with client.options(api_key="pk_other") as scoped:
        scoped.Accounts.get_accounts()
    client.Accounts.get_accounts()
    assert sent == ["Klaviyo-API-Key pk_other", "Klaviyo-API-Key pk_test"]


# ─── raw_request URLs ─────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "url",
    [
        "https://attacker.example/collect",
        "//attacker.example/collect",
        "http://a.klaviyo.com/api/accounts",
        "https://a.klaviyo.com:8443/api/accounts",
    ],
)
def test_raw_request_refuses_another_host(url: str) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return _ok(request)

    with pytest.raises(ValueError, match="another host"):
        _client(handler).raw_request("GET", url)
    assert seen == []


@pytest.mark.asyncio
async def test_async_raw_request_refuses_another_host() -> None:
    with pytest.raises(ValueError, match="another host"):
        await _async_client(_ok).raw_request("GET", "https://attacker.example/x")


@pytest.mark.parametrize("url", ["/api/accounts", "api/accounts", "https://a.klaviyo.com/api/accounts?page[size]=1"])
def test_raw_request_takes_a_path_or_a_url_on_the_base_url(url: str) -> None:
    assert _client(_ok).raw_request("GET", url).status_code == 200


# ─── A refresh callback that calls the client ─────────────────────────────


def test_a_refresh_callback_that_calls_the_same_client_doesnt_hang() -> None:
    client: KlaviyoClient

    def refresh() -> str:
        # Its own 401 is raised, not refreshed again (which would wait for
        # the lock this refresh holds).
        with pytest.raises(AuthenticationError):
            client.raw_request("POST", "/oauth/token")
        return "fresh"

    client = _client(
        _expiring({"Bearer fresh"}), api_key=None, access_token="stale", refresh_access_token=refresh
    )
    result: list[Any] = []
    thread = threading.Thread(target=lambda: result.append(client.Accounts.get_accounts()))
    thread.start()
    thread.join(timeout=5)
    assert not thread.is_alive(), "hung"
    assert result == [{"data": []}]


@pytest.mark.asyncio
async def test_an_async_refresh_callback_that_calls_the_same_client_doesnt_hang() -> None:
    client: AsyncKlaviyoClient

    async def refresh() -> str:
        with pytest.raises(AuthenticationError):
            await client.raw_request("POST", "/oauth/token")
        return "fresh"

    client = _async_client(
        _expiring({"Bearer fresh"}), api_key=None, access_token="stale", refresh_access_token=refresh
    )
    assert await asyncio.wait_for(client.Accounts.get_accounts(), timeout=5) == {"data": []}


# ─── Every request error is a KlaviyoError ────────────────────────────────


def _corrupt_gzip(_request: httpx.Request) -> httpx.Response:
    return httpx.Response(200, headers={"content-encoding": "gzip"}, content=b"not gzip")


def test_an_undecodable_body_raises_a_connection_error() -> None:
    with pytest.raises(KlaviyoConnectionError, match="DecodingError") as exc:
        _client(_corrupt_gzip).Accounts.get_accounts()
    assert isinstance(exc.value.__cause__, httpx.DecodingError)


@pytest.mark.asyncio
async def test_an_undecodable_body_raises_a_connection_error_on_the_async_client() -> None:
    with pytest.raises(KlaviyoConnectionError, match="DecodingError"):
        await _async_client(_corrupt_gzip).Accounts.get_accounts()


def test_a_call_on_a_closed_client_raises_a_klaviyo_error() -> None:
    client = _client(_ok)
    client.close()
    with pytest.raises(KlaviyoConnectionError, match="closed"):
        client.Accounts.get_accounts()


@pytest.mark.asyncio
async def test_a_call_on_a_closed_async_client_raises_a_klaviyo_error() -> None:
    client = _async_client(_ok)
    await client.aclose()
    with pytest.raises(KlaviyoConnectionError, match="closed"):
        await client.Accounts.get_accounts()


# ─── Logging ──────────────────────────────────────────────────────────────


def test_a_handled_4xx_logs_at_info_and_exhausted_retries_at_error(
    caplog: pytest.LogCaptureFixture,
) -> None:
    caplog.set_level(logging.DEBUG, logger="klaviyo_api")
    client = _client(lambda _r: httpx.Response(404, json={"errors": []}))
    with pytest.raises(KlaviyoAPIError):
        client.Accounts.get_accounts()
    assert [r.levelno for r in caplog.records if r.levelno > logging.DEBUG] == [logging.INFO]

    caplog.clear()
    client = _client(lambda _r: httpx.Response(429, json={}), max_retries=1)
    client._transport._sleep_for = lambda *_a: 0.0  # type: ignore[method-assign]
    with pytest.raises(KlaviyoAPIError):
        client.Accounts.get_accounts()
    levels = [r.levelno for r in caplog.records if r.levelno > logging.DEBUG]
    assert levels == [logging.WARNING, logging.ERROR]
    assert "giving up" in caplog.records[-1].getMessage()


# ─── request_options ──────────────────────────────────────────────────────


def test_request_option_keys_match_the_typed_dict() -> None:
    assert _REQUEST_OPTION_KEYS == RequestOptions.__optional_keys__ | RequestOptions.__required_keys__


def test_an_unknown_request_options_key_raises() -> None:
    with pytest.raises(TypeError, match="timout"):
        _client(_ok).Accounts.get_accounts(request_options={"timout": 5})  # type: ignore[typeddict-unknown-key]


@pytest.mark.asyncio
async def test_an_unknown_request_options_key_raises_on_the_async_client() -> None:
    with pytest.raises(TypeError, match="timout"):
        await _async_client(_ok).Accounts.get_accounts(request_options={"timout": 5})  # type: ignore[typeddict-unknown-key]


def test_a_none_timeout_turns_the_clients_timeout_off_for_the_call() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return _ok(request)

    client = _client(handler, timeout=5.0)
    client.Accounts.get_accounts(request_options={"timeout": None})
    client.Accounts.get_accounts()
    assert seen[0].extensions["timeout"]["read"] is None
    assert seen[1].extensions["timeout"]["read"] == 5.0


# ─── FilterBuilder values ─────────────────────────────────────────────────


class _Status(str, enum.Enum):
    DRAFT = "draft"
    SENT = "sent"


class _Level(enum.IntEnum):
    LOW = 1


def test_filter_lists_take_enums_and_other_subclasses() -> None:
    from klaviyo_api._compat import OpenStrEnum

    class Channel(OpenStrEnum):
        EMAIL = "email"

    assert FilterBuilder().any("status", [_Status.DRAFT]).build() == 'any(status,["draft"])'
    assert FilterBuilder().any("status", ["draft", _Status.SENT]).build() == 'any(status,["draft","sent"])'
    assert FilterBuilder().any("channel", [Channel.EMAIL]).build() == 'any(channel,["email"])'
    assert FilterBuilder().contains_any("name", [_Status.DRAFT, "x"]).build() == 'contains-any(name,["draft","x"])'
    assert FilterBuilder().contains_all("name", [_Status.DRAFT]).build() == 'contains-all(name,["draft"])'
    assert FilterBuilder().any("score", [1, 2.5, _Level.LOW]).build() == "any(score,[1,2.5,1])"
    when = datetime(2026, 1, 1, tzinfo=UTC)
    assert FilterBuilder().any("at", [when]).build() == "any(at,[2026-01-01T00:00:00+00:00])"


def test_filter_bools_are_never_numbers() -> None:
    with pytest.raises(TypeError):
        FilterBuilder().less_than("score", True)
    with pytest.raises(TypeError, match="same type"):
        FilterBuilder().any("score", [1, True])
    assert FilterBuilder().any("flag", [True, False]).build() == "any(flag,[true,false])"


# ─── The legacy names ─────────────────────────────────────────────────────


def test_importing_the_legacy_client_warns_once() -> None:
    code = (
        "import warnings\n"
        "warnings.simplefilter('always')\n"
        "with warnings.catch_warnings(record=True) as caught:\n"
        "    warnings.simplefilter('always')\n"
        "    from klaviyo_api import KlaviyoAPI\n"
        "print(len(caught))\n"
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=ROOT)
    assert out.stdout.strip() == "1"


def test_reloading_the_legacy_user_agent_hook_keeps_one_finder() -> None:
    code = (
        "import importlib, sys, warnings\n"
        "warnings.simplefilter('ignore')\n"
        "import klaviyo_api, klaviyo_api._legacy_user_agent as hook\n"
        "importlib.reload(hook)\n"
        "hook.install()\n"
        "print(sum(1 for f in sys.meta_path if getattr(f, '_klaviyo_legacy_user_agent', False)))\n"
        "from klaviyo_api import KlaviyoAPI\n"
        "print(KlaviyoAPI(api_key='pk_x').api_client.user_agent.split(' ')[1])\n"
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=ROOT)
    assert out.stdout.split() == ["1", "(legacy)"]
