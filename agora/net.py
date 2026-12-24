"""Transports: real HTTP via uvicorn, or an in-memory ASGI network for fast tests.

Both carry the same A2A JSON-RPC bytes; only the socket layer differs.
"""

from __future__ import annotations

import asyncio
import contextlib
import importlib.util
import socket
import sys
from functools import lru_cache
from urllib.parse import urlsplit

try:
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpx2 as httpx  # type: ignore

import uvicorn

if "sniffio" not in sys.modules and importlib.util.find_spec("sniffio") is None:
    # httpx tries to import it with every request to an ASGI app, and each time the whole path is searched for it in
    # vain, which took a twentieth of a simulation. This says "not there" without looking
    sys.modules["sniffio"] = None  # type: ignore[assignment]


@lru_cache(maxsize=4096)
def _where(url: str) -> tuple[str, str, str]:
    u = urlsplit(url)
    return f"{u.hostname}:{u.port}", u.path or "/", u.query


class _Answer:
    """As much of a response as whoever asked in memory looks at."""

    def __init__(self, url: str) -> None:
        self.url, self.status, self.raw, self.parts, self.extensions = url, 500, [], [], {}

    async def take(self, message: dict) -> None:
        if message["type"] == "http.response.start":
            self.status, self.raw = message["status"], message.get("headers", [])
        elif message["type"] == "http.response.body":
            self.parts.append(message.get("body", b""))

    def raise_for_status(self) -> "_Answer":
        if self.status >= 300:
            httpx.Response(self.status, headers=self.raw, content=b"".join(self.parts), request=httpx.Request("POST", self.url)).raise_for_status()
        return self

    async def aread(self) -> bytes:
        return b"".join(self.parts)

    async def aiter_bytes(self):
        yield b"".join(self.parts)


class _InMemory(httpx.AsyncClient):
    """What one agent in memory asks another goes to the other's application at once: the same request and the same answer, to the byte. (Taking every address apart and
    putting every set of headers together anew was a sixth of the time that a simulation took.) Anything but such a question goes the usual way."""

    def __init__(self, net: "MemoryNetwork", **kw):
        super().__init__(transport=net, trust_env=False, **kw)
        self._net = net

    def stream(self, method, url, *, content=None, headers=None, **kw):
        if method == "POST" and isinstance(url, str) and isinstance(content, bytes) and not kw and "text/event-stream" not in (headers or {}).get("Accept", "") \
                and getattr(self._net.handle_async_request, "__func__", None) is MemoryNetwork.handle_async_request:       # (a test may have put something in the way)
            return self._net.post(url, content, headers or {})
        return super().stream(method, url, content=content, headers=headers, **kw)


class MemoryNetwork(httpx.AsyncBaseTransport):
    """Routes requests to ASGI apps by host:port without opening sockets."""

    def __init__(self) -> None:
        self._apps: dict[str, httpx.ASGITransport] = {}
        self.away: set[str] = set()              # host:port of agents that are down for the time being

    def register(self, base_url: str, app) -> None:
        url = httpx.URL(base_url)
        self._apps[f"{url.host}:{url.port}"] = httpx.ASGITransport(app=app)

    @contextlib.asynccontextmanager
    async def post(self, url: str, content: bytes, headers: dict[str, str]):
        at, path, query = _where(url)
        transport = self._apps.get(at)
        if transport is None or at in self.away:
            raise httpx.ConnectError(f"no agent listening at {at}", request=httpx.Request("POST", url))
        said = False

        async def receive() -> dict:
            nonlocal said
            if said:
                return {"type": "http.disconnect"}
            said = True
            return {"type": "http.request", "body": content, "more_body": False}
        scope = {"type": "http", "asgi": {"version": "3.0"}, "http_version": "1.1", "method": "POST", "scheme": "http", "path": path, "raw_path": path.encode("ascii"),
                 "query_string": query.encode("ascii"), "root_path": "", "server": tuple(at.rsplit(":", 1)), "client": ("127.0.0.1", 123),
                 "headers": [(b"host", at.encode("ascii")), (b"content-length", str(len(content)).encode()), *((k.lower().encode("ascii"), v.encode("ascii")) for k, v in headers.items())]}
        answer = _Answer(url)
        await transport.app(scope, receive, answer.take)
        yield answer

    async def handle_async_request(self, request):  # type: ignore[override]
        key = f"{request.url.host}:{request.url.port}"
        transport = self._apps.get(key)
        if transport is None or key in self.away:
            raise httpx.ConnectError(f"no agent listening at {key}", request=request)
        return await transport.handle_async_request(request)

    def client(self, timeout: float = 30.0):
        return _InMemory(self, timeout=timeout)


_RESERVED: dict[int, socket.socket] = {}


def free_port() -> int:
    """Pick a free local port and keep it bound until ``HttpServerGroup.start`` serves on it.

    Closing the probe socket and binding again later would leave a window in which
    another process can take the port (seen as "address already in use" on busy hosts)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    _RESERVED[port] = s
    return port


class HttpServerGroup:
    """Runs many uvicorn servers (one per agent) inside one asyncio loop."""

    def __init__(self) -> None:
        self._servers: list[tuple[uvicorn.Server, asyncio.Task]] = []

    async def start(self, app, port: int) -> None:
        config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning", lifespan="off",
                                access_log=False)
        server = uvicorn.Server(config)
        # many servers share one loop: none of them may take over SIGINT/SIGTERM. Older uvicorn installs
        # handlers (install_signal_handlers); newer uvicorn captures signals for the duration of serve().
        server.install_signal_handlers = lambda: None  # type: ignore[method-assign]
        if hasattr(server, "capture_signals"):
            server.capture_signals = contextlib.nullcontext  # type: ignore[method-assign]
        sock = _RESERVED.pop(port, None)  # reserved by free_port: serve on it, no rebinding race
        task = asyncio.create_task(server.serve(sockets=[sock] if sock is not None else None))
        self._servers.append((server, task))
        for _ in range(400):
            if server.started:
                return
            if task.done():
                task.result()
            await asyncio.sleep(0.01)
        raise RuntimeError(f"agent server on port {port} did not start")

    async def stop(self) -> None:
        for server, _ in self._servers:
            server.should_exit = True
        await asyncio.gather(*(t for _, t in self._servers), return_exceptions=True)
        self._servers.clear()
