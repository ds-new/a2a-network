"""LLM access for agents (optional): any OpenAI-compatible endpoint, e.g. a vLLM server.

    export AGORA_LLM_BASE_URL=http://<host>:8000/v1
    export AGORA_LLM_MODEL=Qwen3-8B
    export AGORA_LLM_API_KEY=...        # if the server needs one
    export AGORA_LLM_CONCURRENCY=16     # requests at one time from this process (default 8)
    export AGORA_LLM_JSON=schema        # have the server enforce the reply format: schema, object, or off (default)

Used by LLMBrain (an agent's decision policy), by profile_from_text (turning a
principal's own words into a profile) and by parse_intent. Without these
variables every caller falls back to deterministic rules, so nothing depends on
an LLM being available.

``LLMClient`` is what a hundred agents share: it limits how many ask at once, tries again when the server is
busy, and stops asking for a while when the server is down, so that an outage costs the agents their model
and not their time.
"""

from __future__ import annotations

import asyncio
import json
import os
import random
import re
import time
import weakref
from collections import Counter
from typing import Any

try:
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpx2 as httpx  # type: ignore

DEFAULT_KEYWORDS = {
    "coffee": ["coffee", "beans", "espresso", "咖啡"], "books": ["book", "novel", "sci-fi", "科幻", "小说", "书"],
    "electronics": ["earbuds", "keyboard", "ssd", "usb", "耳机", "键盘", "电子"],
    "outdoor": ["tent", "hiking", "trail", "户外", "帐篷", "越野"], "apparel": ["shirt", "jacket", "socks", "衣", "外套"],
    "home": ["mug", "lamp", "pan", "sheets", "家居", "台灯"],
    "ai": ["llm", "gpu", "agent", "模型", "大模型", "算力", "人工智能"],
    "markets": ["rates", "fx", "earnings", "macro", "股", "汇率", "宏观", "金融"],
    "science": ["physics", "biology", "space", "科学", "物理"], "sports": ["football", "nba", "tennis", "sports", "体育", "足球"],
    "cooking": ["recipe", "noodle", "sourdough", "cooking", "菜谱", "做饭", "烹饪"],
    "travel": ["kyoto", "rail", "trek", "travel", "旅行", "旅游"],
}
INFO_CATEGORIES = {"ai", "markets", "science", "sports", "cooking", "travel"}
_PRICE = re.compile(r"(?:\$|¥|￥|usd\s*)?\s*(\d+(?:\.\d+)?)\s*(?:元|块|usd|dollars|\$)?", re.I)


def llm_config() -> dict | None:
    base = os.environ.get("AGORA_LLM_BASE_URL")
    if not base:
        return None
    return {"base_url": base.rstrip("/"), "model": os.environ.get("AGORA_LLM_MODEL", "default"),
            "api_key": os.environ.get("AGORA_LLM_API_KEY", ""), "json": os.environ.get("AGORA_LLM_JSON", "off"),
            "concurrency": int(os.environ.get("AGORA_LLM_CONCURRENCY", "8"))}


def extract_json(text: str) -> Any:
    """Pull the first JSON object out of a model reply (tolerates <think> blocks and code fences)."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    text = re.sub(r"```(?:json)?", "", text)
    start = text.find("{")
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            ch = text[i]
            if in_str:
                esc = (ch == "\\") and not esc
                if ch == '"' and not esc:
                    in_str = False
                continue
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i + 1])
                    except json.JSONDecodeError:
                        break
        start = text.find("{", start + 1)
    raise ValueError("no JSON object in model output")


class LLMUnavailable(RuntimeError):
    """The model did not answer (or is not asked for now, because it has not been answering)."""


class LLMClient:
    """One endpoint, shared by all agents of a process."""

    def __init__(self, cfg: dict, *, http=None, timeout: float = 60.0, retries: int = 2, max_tokens: int = 1500,
                 trip_after: int = 5, rest_s: float = 60.0, backoff_s: float = 0.5):
        """``trip_after`` failed requests in a row, and nobody asks for ``rest_s`` seconds; then one request finds
        out whether it is back."""
        self.cfg, self.http, self.timeout, self.retries, self.max_tokens = cfg, http, timeout, retries, max_tokens
        self.trip_after, self.rest_s, self.backoff_s = trip_after, rest_s, backoff_s
        self.json_mode = cfg.get("json") or "off"
        self._slots = asyncio.Semaphore(max(1, int(cfg.get("concurrency") or 8)))
        self._own = None
        self.failures, self.resting_until = 0, 0.0
        self.stats: Counter = Counter()      # requests, retries, failed, refused_while_down, prompt_tokens, completion_tokens
        self.seconds: list[float] = []       # how long the last answers took

    @property
    def down(self) -> bool:
        return time.monotonic() < self.resting_until

    async def chat(self, messages: list[dict], *, temperature: float = 0.2, schema: dict | None = None,
                   timeout: float | None = None) -> str:
        """The text of the model's answer. Raises LLMUnavailable when there is none to be had."""
        if self.down:
            self.stats["refused_while_down"] += 1
            raise LLMUnavailable("the model has not been answering; not asked for now")
        async with self._slots:
            if self.down:   # the others in the queue found out
                self.stats["refused_while_down"] += 1
                raise LLMUnavailable("the model has not been answering; not asked for now")
            why = ""
            for attempt in range(self.retries + 1):
                if attempt:
                    self.stats["retries"] += 1
                wait = self.backoff_s * 2 ** attempt * (0.5 + random.random())
                t0 = time.monotonic()
                try:
                    resp = await self._post(messages, temperature, schema, timeout or self.timeout)
                except (httpx.HTTPError, OSError) as exc:
                    why = f"{type(exc).__name__}: {exc}"
                else:
                    if resp.status_code < 300:
                        text = self._read(resp)
                        if text is not None:
                            self.failures = 0
                            self.seconds = [*self.seconds[-999:], time.monotonic() - t0]
                            return text
                        why = "the answer has no message in it"
                    elif resp.status_code == 400 and schema is not None and self.json_mode != "off":
                        self.json_mode, why = "off", "the server does not take a response format"
                        self.stats["json_mode_switched_off"] += 1
                        wait = 0.0
                    elif resp.status_code in (408, 409, 425, 429) or resp.status_code >= 500:
                        why = f"HTTP {resp.status_code}"
                        after = resp.headers.get("retry-after", "")
                        wait = min(15.0, float(after)) if after.replace(".", "", 1).isdigit() else wait
                    else:   # wrong key, wrong model, a prompt that is too long: asking again does not help
                        why = f"HTTP {resp.status_code}: {resp.text[:2000]}"
                        break
                if attempt < self.retries and wait:
                    await asyncio.sleep(wait)
            if self.cfg.get("api_key"):       # some servers quote it, and what is said here is kept and shown to the model
                why = why.replace(self.cfg["api_key"], "[key]")
            self.failures += 1
            self.stats["failed"] += 1
            if self.failures >= self.trip_after:
                self.resting_until = time.monotonic() + self.rest_s
                self.failures = self.trip_after - 1     # after the rest, one more failure is enough
                self.stats["outages"] += 1
            raise LLMUnavailable(why[:250])

    async def _post(self, messages: list[dict], temperature: float, schema: dict | None, timeout: float):
        cfg = self.cfg
        body: dict[str, Any] = {"model": cfg["model"], "temperature": temperature, "messages": messages,
                                "max_tokens": self.max_tokens}
        if schema is not None and self.json_mode == "schema":
            body["response_format"] = {"type": "json_schema", "json_schema": {"name": "reply", "schema": schema}}
        elif schema is not None and self.json_mode == "object":
            body["response_format"] = {"type": "json_object"}
        headers = {"Authorization": f"Bearer {cfg['api_key']}"} if cfg.get("api_key") else {}
        self.stats["requests"] += 1
        if self.http is None and self._own is None:
            self._own = httpx.AsyncClient(trust_env=False, limits=httpx.Limits(max_connections=int(cfg.get("concurrency") or 8) + 4))
        return await (self.http or self._own).post(f"{cfg['base_url']}/chat/completions", json=body, headers=headers,
                                                   timeout=timeout)

    async def aclose(self) -> None:
        if self._own is not None:
            await self._own.aclose()
            self._own = None

    def _read(self, resp) -> str | None:
        try:
            d = resp.json()
            text = d["choices"][0]["message"]["content"]
        except (ValueError, KeyError, IndexError, TypeError):
            return None
        usage = d.get("usage") if isinstance(d.get("usage"), dict) else {}
        for k in ("prompt_tokens", "completion_tokens"):
            self.stats[k] += int(usage.get(k) or 0)
        return text or ""

    def summary(self) -> dict:
        s = sorted(self.seconds)
        return {**{k: int(v) for k, v in self.stats.items()}, "seconds_median": round(s[len(s) // 2], 3) if s else None,
                "seconds_p95": round(s[int(0.95 * (len(s) - 1))], 3) if s else None}


_CLIENTS: "weakref.WeakKeyDictionary[Any, dict]" = weakref.WeakKeyDictionary()   # event loop -> endpoint -> client


def shared_client(cfg: dict) -> LLMClient:
    """The one client this process has for an endpoint (per event loop: that is where its queue lives)."""
    mine = _CLIENTS.setdefault(asyncio.get_running_loop(), {})
    key = (cfg["base_url"], cfg["model"])
    if key not in mine:
        mine[key] = LLMClient(cfg)
    return mine[key]


async def chat(messages: list[dict], *, cfg: dict | None = None, http=None, timeout: float = 60.0,
               temperature: float = 0.2) -> str:
    cfg = cfg or llm_config()
    if cfg is None:
        raise RuntimeError("no LLM configured")
    client = shared_client(cfg) if http is None else LLMClient(cfg, http=http)
    return await client.chat(messages, temperature=temperature, timeout=timeout)


# ------------------------------------------------------------------ intents


def parse_intent_rules(text: str, keywords: dict[str, list[str]] | None = None) -> dict:
    kw = keywords or DEFAULT_KEYWORDS
    low = text.lower()
    scores = {cat: sum(low.count(w.lower()) for w in words) for cat, words in kw.items()}
    category = max(scores, key=scores.get) if any(scores.values()) else "other"
    prices = [float(m.group(1)) for m in _PRICE.finditer(text) if m.group(1)]
    kind = "information" if category in INFO_CATEGORIES or any(w in low for w in ("report", "报告", "分析", "资讯")) \
        else "physical"
    return {"text": text, "kind": kind, "category": category, "max_price": max(prices) if prices else 50.0}


async def parse_intent(text: str, categories: list[str] | None = None, timeout: float = 20.0) -> dict:
    """LLM-backed parsing with a strict JSON contract; falls back to rules on any failure."""
    cfg = llm_config()
    if cfg is None:
        return parse_intent_rules(text)
    cats = categories or list(DEFAULT_KEYWORDS)
    prompt = ("Extract a purchase or reading intent. Reply with JSON only: "
              '{"kind": "physical"|"information", "category": one of ' + json.dumps(cats) +
              ', "max_price": number in USD}. Request: ' + text)
    try:
        data = extract_json(await chat([{"role": "user", "content": prompt}], cfg=cfg, timeout=timeout,
                                       temperature=0.0))
        if data.get("kind") in ("physical", "information") and data.get("category") in cats:
            return {"text": text, "kind": data["kind"], "category": data["category"],
                    "max_price": float(data.get("max_price") or 50.0)}
    except Exception:  # noqa: BLE001  any failure -> deterministic fallback
        pass
    return parse_intent_rules(text)


# ------------------------------------------------------------------ profiles


async def profile_from_text(text: str, categories: list[str] | None = None, timeout: float = 30.0, **kw):
    """The principal's own words -> UserProfile, via the LLM when configured, else rules."""
    from .mind.profile import UserProfile  # noqa: PLC0415

    cfg = llm_config()
    if cfg is None:
        return UserProfile.from_text(text, **kw)
    cats = categories or list(DEFAULT_KEYWORDS)
    prompt = ("Read what a user says about their tastes and needs. Reply with JSON only: "
              '{"likes": [categories], "dislikes": [categories], "price_max": {category: USD}, '
              '"needs": [{"text": str, "kind": "physical"|"information", "category": str, "max_price": number}]}. '
              f"Categories: {json.dumps(cats)}. Information categories: {json.dumps(sorted(INFO_CATEGORIES))}. "
              f"User: {text}")
    try:
        data = extract_json(await chat([{"role": "user", "content": prompt}], cfg=cfg, timeout=timeout,
                                       temperature=0.0))
        prof = UserProfile(**kw)
        for c in data.get("likes", []):
            if c in cats:
                prof.likes[c] = 0.8
                prof.stated_likes.add(c)
        prof.dislikes = {c for c in data.get("dislikes", []) if c in cats}
        prof.price_max = {c: float(p) for c, p in (data.get("price_max") or {}).items() if c in cats}
        for n in data.get("needs", []):
            if n.get("category") in cats and n.get("kind") in ("physical", "information"):
                prof.add_need(text=n.get("text", text), kind=n["kind"], category=n["category"],
                              max_price=float(n.get("max_price") or prof.price_ceiling(n["kind"], n["category"])))
        return prof
    except Exception:  # noqa: BLE001
        return UserProfile.from_text(text, **kw)
