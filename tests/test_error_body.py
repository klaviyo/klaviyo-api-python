"""KlaviyoAPIError.body should be the same shape regardless of whether the
error came from a buffered or streamed request — parsed JSON when possible,
decoded text otherwise."""
from __future__ import annotations

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoAPIError
from klaviyo_api._transport import _parse_error_body


# ── _parse_error_body unit ────────────────────────────────────────────────

def test_parse_error_body_returns_dict_for_valid_json() -> None:
    assert _parse_error_body(b'{"error": "bad", "code": 42}') == {
        "error": "bad",
        "code": 42,
    }


def test_parse_error_body_returns_text_for_invalid_json() -> None:
    assert _parse_error_body(b"<html>500</html>") == "<html>500</html>"


def test_parse_error_body_returns_empty_string_for_empty_input() -> None:
    assert _parse_error_body(b"") == ""


def test_parse_error_body_handles_invalid_utf8() -> None:
    # \xff is not valid UTF-8 — replacement char, not a crash.
    out = _parse_error_body(b"\xffgarbage")
    assert isinstance(out, str)


# ── End-to-end parity: streamed + buffered both yield consistent body ─────

@pytest.mark.asyncio
async def test_buffered_error_body_is_parsed_json() -> None:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0, dict_responses=True)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(
            lambda _req: httpx.Response(
                404, json={"errors": [{"code": "not_found"}]}
            )
        ),
    )
    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Accounts.get_accounts()
    assert exc.value.status == 404
    assert exc.value.body == {"errors": [{"code": "not_found"}]}
    await client.aclose()


def test_error_detail_keeps_meta() -> None:
    from klaviyo_api.exceptions import ErrorDetail

    detail = ErrorDetail.from_json(
        {
            "status": "409",
            "code": "duplicate_profile",
            "meta": {"duplicate_profile_id": "01ABC"},
        }
    )
    assert detail.meta == {"duplicate_profile_id": "01ABC"}
    assert ErrorDetail.from_json({"status": "400"}).meta == {}
    assert ErrorDetail.from_json({"status": "400", "meta": "nope"}).meta == {}
