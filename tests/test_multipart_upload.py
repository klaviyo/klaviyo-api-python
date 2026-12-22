"""`upload_image_from_file` is the SDK's only multipart endpoint. Codegen
emits each form field as a kwarg and routes through httpx's `data=` /
`files=` parameters; httpx owns the multipart boundary."""
from __future__ import annotations

from typing import Callable

import httpx
import pytest

from klaviyo_api import AsyncKlaviyoClient


_FAKE_RESPONSE = {
    "data": {
        "type": "image",
        "id": "IMG_1",
        "attributes": {
            "name": "logo.png",
            "image_url": "https://cdn.example.com/logo.png",
            "format": "png",
            "size": 1024,
            "hidden": False,
            "updated_at": "2026-04-27T12:00:00+00:00",
        },
        "links": {"self": "https://a.klaviyo.com/api/images/IMG_1"},
    },
    "links": {"self": "https://a.klaviyo.com/api/images/IMG_1"},
}


def _client(handler: Callable[[httpx.Request], httpx.Response]) -> AsyncKlaviyoClient:
    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=0)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )
    return client


@pytest.mark.asyncio
async def test_upload_image_sends_multipart_with_file_and_form_fields() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    await client.Images.upload_image_from_file(
        file=b"\x89PNG\r\n\x1a\nfake-png-bytes",
        name="logo",
        hidden=False,
    )
    req = captured[0]
    ct = req.headers.get("content-type") or ""
    assert ct.startswith("multipart/form-data")  # boundary follows
    body = req.content
    assert b'name="file"' in body
    assert b"\x89PNG" in body
    assert b'name="name"' in body and b"logo" in body
    assert b'name="hidden"' in body
    # Booleans must serialize lowercase, not Python's title-case `str(False)`.
    assert b"false" in body and b"False" not in body.split(b'name="hidden"', 1)[1].split(b"--", 1)[0]
    await client.aclose()


@pytest.mark.asyncio
async def test_upload_image_accepts_file_like_object() -> None:
    """`file=` accepts BinaryIO so callers can stream from disk without
    loading the whole file into memory. httpx reads it in chunks."""
    import io

    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    fileobj = io.BytesIO(b"\x89PNG\r\n\x1a\nstreamed-bytes")
    await client.Images.upload_image_from_file(file=fileobj, name="streamed")
    body = captured[0].content
    assert b"streamed-bytes" in body
    assert b'name="name"' in body and b"streamed" in body
    await client.aclose()


@pytest.mark.asyncio
async def test_multipart_retry_rewinds_seekable_stream() -> None:
    """If the first attempt 429s and the body is a BinaryIO, the retry must
    rewind the stream so the full file is re-uploaded — not the empty
    tail httpx left behind after the first attempt consumed it."""
    import io

    bodies: list[bytes] = []
    call = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal call
        call += 1
        bodies.append(request.content)
        if call == 1:
            return httpx.Response(429, headers={"retry-after": "0"})
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=1, max_delay=1.0)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )

    fileobj = io.BytesIO(b"\x89PNGfull-content")
    await client.Images.upload_image_from_file(file=fileobj, name="x")
    assert call == 2
    # Both attempts must contain the actual file bytes — second one is the
    # regression test: would be an empty multipart part without the rewind.
    assert b"full-content" in bodies[0]
    assert b"full-content" in bodies[1]
    await client.aclose()


@pytest.mark.asyncio
async def test_multipart_retry_bails_on_non_seekable_stream() -> None:
    """A non-seekable stream can't be safely re-uploaded; surface the
    original 429 rather than silently sending empty bytes on retry."""
    from klaviyo_api import KlaviyoAPIError

    call = 0

    def handler(_req: httpx.Request) -> httpx.Response:
        nonlocal call
        call += 1
        return httpx.Response(429, headers={"retry-after": "0"})

    client = AsyncKlaviyoClient(api_key="pk_x", max_retries=2, max_delay=1.0)
    client._transport._http = httpx.AsyncClient(
        base_url="https://a.klaviyo.com",
        transport=httpx.MockTransport(handler),
    )

    class _NonSeekable:
        def __init__(self, data: bytes) -> None:
            self._data = data
            self._pos = 0

        def read(self, n: int = -1) -> bytes:
            if n is None or n < 0:
                out = self._data[self._pos :]
                self._pos = len(self._data)
            else:
                out = self._data[self._pos : self._pos + n]
                self._pos += len(out)
            return out

        # No `seek` method — explicitly non-seekable.

    with pytest.raises(KlaviyoAPIError) as exc:
        await client.Images.upload_image_from_file(
            file=_NonSeekable(b"png-bytes"),  # type: ignore[arg-type]
            name="x",
        )
    assert exc.value.status == 429
    assert call == 1  # bailed before issuing a second attempt
    await client.aclose()


@pytest.mark.asyncio
async def test_upload_image_omits_optional_fields_when_unset() -> None:
    captured: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(request)
        return httpx.Response(200, json=_FAKE_RESPONSE)

    client = _client(handler)
    await client.Images.upload_image_from_file(file=b"raw")
    body = captured[0].content
    assert b'name="file"' in body
    # Optional fields not passed → not in the multipart payload.
    assert b'name="name"' not in body
    assert b'name="hidden"' not in body
    await client.aclose()
