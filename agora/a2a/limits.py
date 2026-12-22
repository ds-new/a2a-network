"""What a server on the open internet decides before it looks at a request: is it small enough, does it arrive in
time, and how many came from the same place lately?

This sits in front of an agent (an ASGI wrapper) and knows nothing about it. What the kernel limits by identity
(open negotiations per buyer, goods made to order per day, strikes for groundless proposals) costs a stranger
nothing to get around, because identities are free. Addresses are not, so the last line is drawn here.
"""

from __future__ import annotations

import asyncio
import ipaddress
import json
import math
import time
from collections import Counter

import h11
from uvicorn.protocols.http.h11_impl import H11Protocol

REASONS = {408: "the request took too long", 413: "the request is too large", 429: "too many requests"}


def network_of(addr: str, *, local: bool = False) -> str | None:
    """What an address counts as: an IPv6 network of /64 is one party, and an IPv4 address in IPv6 clothes is itself.
    None for this machine (unless ``local``)."""
    try:
        ip = ipaddress.ip_address(addr)
    except ValueError:
        return addr or None
    if ip.version == 6 and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    if ip.is_loopback and not local:
        return None
    return str(ip) if ip.version == 4 else str(ipaddress.ip_network((ip, 64), strict=False))


def doorman(*, per_address: int | None = 24, headers_within_s: float = 10.0, local: bool = False) -> type[asyncio.Protocol]:
    """The HTTP protocol of a server on the open internet (for uvicorn's ``http``).

    A server has room for so many connections, and uvicorn waits for ever for the first request on one. Someone who
    opens them all and says nothing keeps everybody else out, and ``Limits`` below never hears of it: there is no
    request. So here a connection is closed when the headers of a request are not complete in time, and one
    address has only so many open at once."""
    here: Counter[str] = Counter()

    class Doorman(H11Protocol):
        def connection_made(self, transport) -> None:
            super().connection_made(transport)
            self._waiting, self._whose = None, network_of((self.client or ("", 0))[0], local=local)
            if self._whose is not None:
                here[self._whose] += 1
                if per_address is not None and here[self._whose] > per_address:
                    transport.close()
                    return
            self._wait_for_headers()

        def data_received(self, data: bytes) -> None:
            super().data_received(data)
            self._wait_for_headers()

        def _wait_for_headers(self) -> None:
            """The clock runs while a request has begun to arrive, or the first one is still to come. (Between two
            requests on one connection it is uvicorn's own that runs.)"""
            if self.conn.their_state is h11.IDLE and self.timeout_keep_alive_task is None:
                if self._waiting is None:
                    self._waiting = self.loop.call_later(headers_within_s, self.transport.close)
            elif self._waiting is not None:
                self._waiting.cancel()
                self._waiting = None

        def connection_lost(self, exc) -> None:
            if self._waiting is not None:
                self._waiting.cancel()
            if self._whose is not None:
                here[self._whose] -= 1
                if here[self._whose] <= 0:
                    del here[self._whose]
            super().connection_lost(exc)

    return Doorman


class Limits:
    def __init__(self, app, *, max_body: int = 1_048_576, per_minute: float = 600.0, burst: int = 120,
                 body_timeout_s: float = 20.0, trust_forwarded_for: bool = False, max_clients: int = 50_000):
        """``per_minute`` requests from one address on average, ``burst`` at once. An IPv6 network of /64 counts as
        one address. Requests from this machine are not counted. ``trust_forwarded_for``: the server is behind a
        proxy that appends the real address to X-Forwarded-For (the last entry is used; never turn this on
        without such a proxy, or everyone can claim to be someone new every time)."""
        self.app = app
        self.max_body, self.rate, self.burst = max_body, per_minute / 60.0, float(burst)
        self.body_timeout_s, self.trust_forwarded_for, self.max_clients = body_timeout_s, trust_forwarded_for, max_clients
        self.buckets: dict[str, tuple[float, float]] = {}   # address -> (tokens left, when)
        self.refused = {408: 0, 413: 0, 429: 0}

    def who(self, scope) -> str | None:
        """The address a request counts against; None for this machine itself."""
        addr = (scope.get("client") or ("", 0))[0]
        if self.trust_forwarded_for:
            seen = [v for k, v in scope.get("headers", []) if k == b"x-forwarded-for"]
            if seen:
                addr = seen[-1].decode("latin-1").split(",")[-1].strip()
        return network_of(addr)

    def take(self, who: str) -> float:
        """Count one request. 0 if it may pass, else how many seconds until the next one may."""
        now = time.monotonic()
        tokens, at = self.buckets.pop(who, (self.burst, now))
        tokens = min(self.burst, tokens + (now - at) * self.rate)
        wait = 0.0 if tokens >= 1.0 else (1.0 - tokens) / self.rate
        self.buckets[who] = (tokens - 1.0 if tokens >= 1.0 else tokens, now)   # at the end: the first is the longest idle
        while len(self.buckets) > self.max_clients:
            del self.buckets[next(iter(self.buckets))]
        return wait

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        who = self.who(scope)
        wait = self.take(who) if who is not None else 0.0
        if wait > 0:
            await self._refuse(send, 429, [(b"retry-after", str(math.ceil(wait)).encode())])
            return
        length = next((v for k, v in scope.get("headers", []) if k == b"content-length"), b"0")
        if not length.isdigit() or int(length) > self.max_body:
            await self._refuse(send, 413)
            return
        # the body is read here, whole, within a size and a time: a request that trickles in ties up nothing else
        chunks, size = [], 0
        try:
            async with asyncio.timeout(self.body_timeout_s):
                while True:
                    msg = await receive()
                    if msg["type"] != "http.request":
                        return   # the client went away
                    size += len(msg.get("body", b""))
                    if size > self.max_body:
                        await self._refuse(send, 413)
                        return
                    chunks.append(msg.get("body", b""))
                    if not msg.get("more_body"):
                        break
        except TimeoutError:
            await self._refuse(send, 408)
            return
        body, given = b"".join(chunks), False

        async def replay():
            nonlocal given
            if not given:
                given = True
                return {"type": "http.request", "body": body, "more_body": False}
            return await receive()
        await self.app(scope, replay, send)

    async def _refuse(self, send, status: int, headers: list | None = None) -> None:
        self.refused[status] += 1
        body = json.dumps({"error": REASONS[status]}).encode()
        await send({"type": "http.response.start", "status": status, "headers": [
            (b"content-type", b"application/json"), (b"content-length", str(len(body)).encode()),
            (b"connection", b"close"), *(headers or [])]})
        await send({"type": "http.response.body", "body": body})


__all__ = ["Limits", "doorman", "network_of"]
