"""A2A v1.0 JSON-RPC client with Agent Card discovery and signature checks."""

from __future__ import annotations

import asyncio
import contextlib
import itertools
import json
import time
from contextvars import ContextVar
from typing import Any, AsyncIterator, Iterable
from urllib.parse import urlsplit

try:  # httpx, or its API-compatible successor httpx2
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpx2 as httpx  # type: ignore

from ..crypto import loads
from .card import jsonrpc_url, verify_agent_card
from .types import A2A_VERSION, AGENT_CARD_PATH, A2AError, InvalidAgentResponseError, checked_answer


def at(url: str) -> tuple[str, int]:
    """Where a URL leads: host and port."""
    u = urlsplit(url)
    return (u.hostname or "").lower(), u.port or (443 if u.scheme == "https" else 80)


class Patience:
    """How long one round of an agent has been waiting for strangers (for several of them at a time: once), and how long it
    waits for the next one. A round asks dozens of them, and any number of names and ports cost nothing: if each took all the time
    an answer may take, the round would last for hours. So once it has waited as long as ten answers may take, the others get a
    sixth of it each. Nobody is marked as slow: whose address it is, only the one who is there can say.

    A purchase has a patience of its own (``patience_of_its_own``): what has been waited for while looking around must not be missing
    where there is something to buy. And whoever has been paid has all the time an answer may take (``ALL_THE_TIME``)."""

    def __init__(self) -> None:
        self.waited, self._asked, self._since = 0.0, 0, 0.0

    def __enter__(self) -> None:
        if self._asked == 0:
            self._since = time.monotonic()
        self._asked += 1

    def __exit__(self, *_) -> None:
        self._asked -= 1
        if self._asked == 0:
            self.waited += time.monotonic() - self._since

    def within(self, deadline_s: float) -> float:
        return deadline_s if self.waited < 10 * deadline_s else deadline_s / 6


ROUND: ContextVar["Patience | None"] = ContextVar("round", default=None)       # (of the task that goes round, and those it starts)
ALL_THE_TIME = None


@contextlib.contextmanager
def patience_of_its_own(patience: "Patience | None | type" = Patience):
    """Within a round: what is done now is not cut short by what has been waited for before. Outside of one, nothing changes."""
    if ROUND.get() is None:
        yield
        return
    before = ROUND.set(patience() if isinstance(patience, type) else patience)
    try:
        yield
    finally:
        ROUND.reset(before)


class A2AClient:
    def __init__(self, http: "httpx.AsyncClient | None" = None, *, timeout: float = 30.0,
                 extensions: list[str] | tuple[str, ...] = ()):
        self.http = http or httpx.AsyncClient(timeout=timeout, trust_env=False)
        self.extensions = list(extensions)
        self.bytes_sent = self.bytes_received = 0
        self._ids = itertools.count(1)
        # whom an agent asks may be anyone, so a node sets limits: how many bytes an answer can have ...
        self.max_response: int | None = None
        # ... and by when it has to be there, all of it. (The timeouts of the HTTP client are about the time between two bytes: an
        # answer that comes a byte at a time would hold up whoever waits for it for as long as the other side likes)
        self.deadline_s: float | None = None
        self._kept: tuple[frozenset[tuple[str, int]], httpx.AsyncClient] | None = None

    async def aclose(self) -> None:
        await self.http.aclose()

    def keep_for(self, urls: Iterable[str], http: "httpx.AsyncClient") -> None:
        """Connections of their own for a few addresses (its bank, its escrow, its carrier): strangers that are slow to answer
        can take up all the others, and money still gets where it has to."""
        self._kept = frozenset(at(u) for u in urls), http

    def _headers(self, extensions: list[str] | None) -> dict[str, str]:
        headers = {"A2A-Version": A2A_VERSION, "Content-Type": "application/json"}
        exts = self.extensions if extensions is None else extensions
        if exts:
            headers["A2A-Extensions"] = ",".join(exts)
        return headers

    async def fetch_card(self, base_url: str, *, verify: bool = True, expected_did: str | None = None) -> dict:
        return (await self.fetch_card_from(base_url, verify=verify, expected_did=expected_did))[0]

    async def fetch_card_from(self, base_url: str, *, verify: bool = True, expected_did: str | None = None) -> tuple[dict, str | None]:
        """The card, and the address of the machine that gave it to us (None where there is no network in between). It is that of
        the connection the card came through: whom a name leads to at another time is for its owner to say, and can be anybody."""
        came_from: list[str] = []
        card = loads(await self._request("GET", base_url.rstrip("/") + AGENT_CARD_PATH, came_from=came_from))
        if verify:
            verify_agent_card(card, expected_did)
        return card, (came_from or [None])[0]

    async def call(self, rpc_url: str, method: str, params: dict, *, extensions: list[str] | None = None,
                   auth: str | None = None) -> Any:
        """``auth``: the Authorization header, for agents that show a task only to the one it belongs to."""
        payload = {"jsonrpc": "2.0", "id": next(self._ids), "method": method, "params": params}
        headers = self._headers(extensions)
        if auth:
            headers["Authorization"] = auth
        content = json.dumps(payload).encode()
        self.bytes_sent += len(content)
        got = await self._request("POST", rpc_url, content=content, headers=headers)
        self.bytes_received += len(got)
        body = loads(got)
        if not isinstance(body, dict):
            raise InvalidAgentResponseError("not a JSON-RPC response")
        if "error" in body:
            raise A2AError.from_json(body["error"])
        if "result" not in body:
            raise InvalidAgentResponseError("JSON-RPC response without result")
        return body["result"]

    async def _request(self, method: str, url: str, **kw) -> bytes:
        """The body of a successful response, whole and in time."""
        if self.deadline_s is None:
            return await self._read(method, url, **kw)
        stranger = self._kept is None or at(url) not in self._kept[0]
        patience = ROUND.get() if stranger else None
        within = self.deadline_s if patience is None else patience.within(self.deadline_s)
        try:
            with patience or contextlib.nullcontext():
                async with asyncio.timeout(within):
                    return await self._read(method, url, **kw)
        except TimeoutError as exc:
            raise httpx.ReadTimeout(f"no complete answer within {within:g} seconds") from exc

    async def _read(self, method: str, url: str, came_from: list[str] | None = None, **kw) -> bytes:
        """With ``max_response`` set, a response that is larger is not read to its end."""
        http = self._kept[1] if self._kept is not None and at(url) in self._kept[0] else self.http
        async with http.stream(method, url, **kw) as resp:
            if came_from is not None and (line := resp.extensions.get("network_stream")) is not None and (there := line.get_extra_info("server_addr")):
                came_from.append(str(there[0]))
            resp.raise_for_status()
            if self.max_response is None:
                return await resp.aread()
            chunks, size = [], 0
            async for chunk in resp.aiter_bytes():
                size += len(chunk)
                if size > self.max_response:
                    raise InvalidAgentResponseError(f"the response is larger than {self.max_response} bytes")
                chunks.append(chunk)
        return b"".join(chunks)

    async def send_message(self, rpc_url: str, message: dict, *, configuration: dict | None = None,
                           metadata: dict | None = None, extensions: list[str] | None = None) -> dict:
        params: dict = {"message": message}
        if configuration:
            params["configuration"] = configuration
        if metadata:
            params["metadata"] = metadata
        return checked_answer(await self.call(rpc_url, "SendMessage", params, extensions=extensions))

    async def get_task(self, rpc_url: str, task_id: str, history_length: int | None = None, *,
                       auth: str | None = None) -> dict:
        params: dict = {"id": task_id}
        if history_length is not None:
            params["historyLength"] = history_length
        return await self.call(rpc_url, "GetTask", params, auth=auth)

    async def list_tasks(self, rpc_url: str, *, auth: str | None = None, **filters: Any) -> dict:
        return await self.call(rpc_url, "ListTasks", filters, auth=auth)

    async def cancel_task(self, rpc_url: str, task_id: str, *, auth: str | None = None) -> dict:
        return await self.call(rpc_url, "CancelTask", {"id": task_id}, auth=auth)

    async def _sse(self, rpc_url: str, method: str, params: dict, extensions: list[str] | None,
                   auth: str | None = None) -> AsyncIterator[dict]:
        payload = {"jsonrpc": "2.0", "id": next(self._ids), "method": method, "params": params}
        headers = {**self._headers(extensions), "Accept": "text/event-stream"}
        if auth:
            headers["Authorization"] = auth
        async with self.http.stream("POST", rpc_url, content=json.dumps(payload), headers=headers) as resp:
            resp.raise_for_status()
            if not resp.headers.get("content-type", "").startswith("text/event-stream"):
                body = loads(await resp.aread())
                raise A2AError.from_json(body.get("error", {"code": -32603, "message": "not a stream"}))
            resp.encoding = "utf-8"          # (as every stream of events is: not what the other side says that it is)
            async for line in resp.aiter_lines():
                if not line.startswith("data:"):
                    continue
                body = loads(line[5:].strip())
                if "error" in body:
                    raise A2AError.from_json(body["error"])
                yield body["result"]

    def stream_message(self, rpc_url: str, message: dict, *, extensions: list[str] | None = None) -> AsyncIterator[dict]:
        return self._sse(rpc_url, "SendStreamingMessage", {"message": message}, extensions)

    def subscribe_task(self, rpc_url: str, task_id: str, *, auth: str | None = None) -> AsyncIterator[dict]:
        return self._sse(rpc_url, "SubscribeToTask", {"id": task_id}, None, auth)

    @staticmethod
    def rpc_url_of(card: dict) -> str:
        return jsonrpc_url(card)
