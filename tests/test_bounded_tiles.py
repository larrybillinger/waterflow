"""Offline regression tests for fixed-provider and bounded stream behavior."""
import asyncio
import urllib.request

import httpx
import pytest
from fastapi import HTTPException

from server import terrain
from server import tile_proxy as proxy


class TrackedStream(httpx.AsyncByteStream):
    def __init__(self, chunks):
        self.chunks = chunks
        self.read_count = 0
        self.closed = False

    async def __aiter__(self):
        for chunk in self.chunks:
            self.read_count += 1
            yield chunk

    async def aclose(self):
        self.closed = True


def test_classic_redirect_refused():
    handler = terrain.NoTileRedirect()
    assert handler.redirect_request(
        urllib.request.Request(terrain.PROVIDER + "/1/0/0.png"),
        None, 302, "redirect", {}, "https://example.test/tile.png"
    ) is None


@pytest.mark.parametrize("headers,chunks,expected_reads", [
    ({"content-type": "image/png", "content-length": "9"}, [b"1234"], 0),
    ({"content-type": "image/png"}, [b"1234", b"56789", b"unused"], 2),
    ({"content-type": "image/png", "content-encoding": "gzip"}, [b"1234"], 0),
    ({"content-type": "image/png", "content-length": "4"}, [b"123"], 1),
])
def test_bad_stream_is_closed_and_not_cached(monkeypatch, headers, chunks, expected_reads):
    stream = TrackedStream(chunks)
    client_class = httpx.AsyncClient
    transport = httpx.MockTransport(lambda request: httpx.Response(200, headers=headers, stream=stream))
    monkeypatch.setattr(proxy.httpx, "AsyncClient", lambda **kwargs: client_class(transport=transport, **kwargs))
    monkeypatch.setattr(proxy, "MAX_TILE_BYTES", 8)
    monkeypatch.setattr(proxy, "_get_cached", lambda _: None)
    def unexpected_store(*args):
        pytest.fail("invalid tile was cached")
    monkeypatch.setattr(proxy, "_store", unexpected_store)
    with pytest.raises(HTTPException) as exc:
        asyncio.run(proxy.tile_proxy("https://tile.openstreetmap.org/1/0/0.png"))
    assert exc.value.status_code == 502
    assert stream.read_count == expected_reads
    assert stream.closed


def test_bounded_stream_is_cached(monkeypatch):
    stream = TrackedStream([b"1234", b"5678"])
    client_class = httpx.AsyncClient
    transport = httpx.MockTransport(lambda request: httpx.Response(
        200, headers={"content-type": "image/png", "content-length": "8"}, stream=stream))
    monkeypatch.setattr(proxy.httpx, "AsyncClient", lambda **kwargs: client_class(transport=transport, **kwargs))
    monkeypatch.setattr(proxy, "MAX_TILE_BYTES", 8)
    monkeypatch.setattr(proxy, "_get_cached", lambda _: None)
    stored = []
    monkeypatch.setattr(proxy, "_store", lambda *args: stored.append(args))
    result = asyncio.run(proxy.tile_proxy("https://tile.openstreetmap.org/1/0/0.png"))
    assert result.body == b"12345678"
    assert stored[0][1] == result.body
    assert stream.closed
