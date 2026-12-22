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

REASONS = {408: "the request took too long", 413: "the request is too large", 429: "too many requests"}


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
        try:
            ip = ipaddress.ip_address(addr)
        except ValueError:
            return addr or None
        if ip.version == 6 and ip.ipv4_mapped is not None:
            ip = ip.ipv4_mapped
        if ip.is_loopback:
            return None
        return str(ip) if ip.version == 4 else str(ipaddress.ip_network((ip, 64), strict=False))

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


__all__ = ["Limits"]
