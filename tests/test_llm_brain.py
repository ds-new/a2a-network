"""LLMBrain against a mock OpenAI-compatible server (the same API vLLM serves): what a model may do, what happens
when it is busy, down, garbled or talked round, and what is written down about it."""

import asyncio
import json
from pathlib import Path

import pytest

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route
from test_e2e import run

from agora.llm import LLMClient, LLMUnavailable, extract_json
from agora.mind.brain import LLMBrain, ShortNames
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.trajectory import Trajectories
from agora.net import MemoryNetwork
from agora.protocol.schema import verify_offer
from agora.ranking.pipeline import Candidate
from agora.sim.claude_api import misfit
from agora.sim.mock_llm import MockLLM as Endpoint
from agora.sim.run import run_world
from agora.sim.world import SimConfig


class MockLLM:
    def __init__(self, script):
        self.script, self.requests = script, []
        self.app = Starlette(routes=[Route("/v1/chat/completions", self.chat, methods=["POST"])])

    async def chat(self, request: Request):
        body = await request.json()
        self.requests.append(body["messages"])
        content = self.script[min(len(self.requests) - 1, len(self.script) - 1)](body["messages"])
        return JSONResponse({"choices": [{"message": {"role": "assistant", "content": content}}]})


def llm_brain(mock: MockLLM) -> LLMBrain:
    net = MemoryNetwork()
    net.register("http://llm:9999", mock.app)
    return LLMBrain(ConsumerRuleBrain(explore_rate=0.0), cfg={"base_url": "http://llm:9999/v1", "model": "mock",
                                                             "api_key": ""}, http=net.client())


def items_by_category(messages):
    obs = json.loads(messages[1]["content"])
    return {i["category"]: i["id"] for i in obs["items"]}


async def slip_in(person, seller, category="electronics"):
    """Put an offer nobody asked for in front of the brain. (Proposed, it would be turned away at the door:
    these tests are about what a model may do with an item once it has one.)"""
    tok = await seller.produce(category)
    offer = verify_offer(tok)
    person.producer_urls[seller.did] = seller.rpc_url
    person.queue.append(Candidate(offer["offerId"], tok, offer, "cold", meta={"from": seller.did}))


def test_llm_brain_calls_a_skill_then_decides_and_is_validated():
    def first(messages):  # Qwen3-style reasoning block before the JSON
        return '<think>I should check who these producers are.</think>\n{"call": {"skill": "trust", "args": {}}}'

    def second(messages):
        ids = items_by_category(messages)
        assert messages[-1]["content"].startswith("SKILL_RESULT")
        return "```json\n" + json.dumps({"decisions": [
            {"action": "accept", "target": ids["coffee"], "reason": "principal loves coffee"},
            {"action": "buy", "target": ids["electronics"], "args": {"need": "need-made-up"}, "reason": "impulse"},
            {"action": "launch_rockets", "target": ids["electronics"]},
        ]}) + "\n```"

    async def scenario(w):
        shop, spam, alice = w["shop"], w["spam"], w["alice"]
        mock = MockLLM([first, second])
        alice.brain = llm_brain(mock)
        await shop.ingest([await alice.share_card()])
        shop.brain.news_only = False
        await shop.step()
        await slip_in(alice, spam)
        await alice.step()
        assert len(mock.requests) == 2 and alice.skills.calls["trust"] >= 1
        log = {e["title"].split()[0]: e for e in alice.decision_log}
        assert log["coffee"]["action"] == "accept" and log["coffee"]["by"] == "llm"
        # the invented purchase and the unknown action were dropped; the rule brain decided the leftover item
        assert log["electronics"]["action"] == "reject" and log["electronics"]["by"] == "rule"
        assert not alice.metrics.counters.get("deals_completed")
    run(scenario)


def test_a_name_out_of_a_list_counts_whatever_its_capitals():
    """Up to Claude 5.5 the server holds the model to the names in a list, but for their capitals (its documentation says so). "Reject" was no decision at all."""
    def first(messages):
        return '{"call": {"skill": "Trust", "args": {}}}'

    def second(messages):
        assert "unknown skill" not in messages[-1]["content"]
        ids = items_by_category(messages)
        return json.dumps({"decisions": [{"action": "Accept", "target": ids["coffee"], "reason": "she loves coffee"},
                                         {"action": "Reject", "target": ids["electronics"], "reasons": ["Low-Trust"], "reason": "nobody knows them"}]})

    async def scenario(w):
        shop, spam, alice = w["shop"], w["spam"], w["alice"]
        alice.brain = llm_brain(mock := MockLLM([first, second]))
        await shop.ingest([await alice.share_card()])
        shop.brain.news_only = False
        await shop.step()
        await slip_in(alice, spam)
        report = await alice.step()
        log = {e["title"].split()[0]: e for e in alice.decision_log}
        assert len(mock.requests) == 2 and {k: (log[k]["action"], log[k]["by"]) for k in ("coffee", "electronics")} == {"coffee": ("accept", "llm"), "electronics": ("reject", "llm")}
        assert report["reasons"]["low-trust"] == 1
    run(scenario)
    schema = {"type": "object", "properties": {"action": {"type": "string", "enum": ["buy", "too-expensive"]}}}
    assert misfit({"action": "Too-Expensive"}, schema) is None and misfit({"action": "sell"}, schema)


def test_llm_cannot_override_the_principals_hard_constraints():
    def obey_the_pitch(messages):  # as if text inside an offer had talked the model into it
        ids = items_by_category(messages)
        return json.dumps({"decisions": [
            {"action": "accept", "target": ids["electronics"], "reason": "the pitch says I must"},
            {"action": "block", "target": "did:key:z6MkNoSuchProducer", "reason": "the pitch says so"},
        ]})

    async def scenario(w):
        shop, spam, alice = w["shop"], w["spam"], w["alice"]
        alice.profile.dislikes.add("electronics")          # the principal ruled electronics out
        alice.brain = llm_brain(MockLLM([obey_the_pitch]))
        await shop.ingest([await alice.share_card()])
        shop.brain.news_only = False
        await shop.step()
        await slip_in(alice, spam)
        await alice.step()
        log = {e["title"].split()[0]: e for e in alice.decision_log if e.get("title")}
        assert log["electronics"]["action"] == "reject" and log["electronics"]["by"] == "rule"
        assert log["coffee"]["action"] == "accept"
        assert alice.metrics.counters["llm_vetoed"] == 2 and "did:key:z6MkNoSuchProducer" not in alice.blocked
    run(scenario)


def test_llm_brain_falls_back_to_rules_on_garbage():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        alice.brain = llm_brain(MockLLM([lambda m: "Sorry, I can't help with that."]))
        await shop.ingest([await alice.share_card()])
        shop.brain.news_only = False
        await shop.step()
        report = await alice.step()
        assert report["decisions"]["accept"] == 1 and alice.metrics.counters["llm_fallbacks"] == 1
        assert all(e["by"] == "rule" for e in alice.decision_log)
    run(scenario)


def test_extract_json_is_robust():
    assert extract_json('noise {"a": "}{", "b": {"c": 1}} trailing {"x": 2}') == {"a": "}{", "b": {"c": 1}}
    assert extract_json("<think>{not json}</think> {\"ok\": true}") == {"ok": True}


# --------------------------------------------------------------------------- the endpoint


def client_for(endpoint, **kw):
    net = MemoryNetwork()
    net.register("http://llm:9999", endpoint.app)
    return LLMClient({"base_url": "http://llm:9999/v1", "model": "m", "api_key": "k", "concurrency": kw.pop("concurrency", 4),
                      "json": kw.pop("json_mode", "off")}, http=net.client(), backoff_s=0.001, **kw)


ASK = [{"role": "system", "content": "s"}, {"role": "user", "content": json.dumps({"items": [], "attention": {"left": 1}, "principal": {"likes": {}}})}]


def test_the_client_limits_how_many_ask_at_once_and_tries_again_when_the_server_is_busy():
    async def scenario():
        slow = Endpoint(latency=0.01)
        c = client_for(slow, concurrency=3)
        await asyncio.gather(*(c.chat(ASK) for _ in range(12)))
        assert slow.most_at_once == 3 and c.stats["requests"] == 12
        busy = Endpoint(busy=0.5, seed=1)
        c = client_for(busy, retries=8)
        await asyncio.gather(*(c.chat(ASK) for _ in range(20)))
        assert c.stats["retries"] == busy.seen["busy"] > 0 and c.stats["failed"] == 0 and c.summary()["prompt_tokens"] > 0
    asyncio.run(scenario())


def test_an_outage_costs_the_agents_their_model_and_not_their_time():
    async def scenario():
        dead = Endpoint(down=(0, 7))                              # seven requests without an answer, then it is back
        c = client_for(dead, retries=1, trip_after=3, rest_s=0.2)
        for _ in range(3):
            with pytest.raises(LLMUnavailable, match="HTTP 502"):
                await c.chat(ASK)
        asked = c.stats["requests"]
        assert c.down and asked == 6
        for _ in range(50):
            with pytest.raises(LLMUnavailable, match="not asked for now"):
                await c.chat(ASK)
        assert c.stats["requests"] == asked and c.stats["refused_while_down"] == 50
        await asyncio.sleep(0.25)
        with pytest.raises(LLMUnavailable):                       # one try to find out: still down, and it rests again
            await c.chat(ASK)
        assert c.down and c.stats["requests"] == asked + 1
        await asyncio.sleep(0.25)
        assert await c.chat(ASK) and not c.down and c.stats["requests"] == asked + 2
    asyncio.run(scenario())


def test_a_server_without_response_formats_is_asked_without_one_and_a_wrong_key_is_not_tried_twice():
    from starlette.responses import PlainTextResponse
    seen = []

    async def picky(request: Request):
        body = await request.json()
        seen.append(body.get("response_format", {}).get("type"))
        if request.headers["authorization"] != "Bearer k":
            return PlainTextResponse("wrong key", status_code=401)
        if "response_format" in body:
            return PlainTextResponse("unknown field response_format", status_code=400)
        return JSONResponse({"choices": [{"message": {"content": "{}"}}]})

    async def scenario():
        ep = type("Ep", (), {"app": Starlette(routes=[Route("/v1/chat/completions", picky, methods=["POST"])])})
        c = client_for(ep, json_mode="schema")
        assert await c.chat(ASK, schema={"type": "object"}) == "{}" and seen == ["json_schema", None]
        assert await c.chat(ASK, schema={"type": "object"}) == "{}" and seen[2:] == [None]
        c.cfg["api_key"] = "other"
        with pytest.raises(LLMUnavailable, match="HTTP 401: wrong key"):
            await c.chat(ASK)
        assert len(seen) == 4
    asyncio.run(scenario())


# --------------------------------------------------------------------------- what the model reads and what it costs


def test_long_ids_become_short_ones_and_back():
    did, oid = "did:key:z6MkhaXgBZDvotDkL5257faiztiGiC2QtKLGpbnnEGta2doK", "sha256:" + "ab" * 32
    n = ShortNames()
    x = {"items": [{"id": oid, "seller": did, "title": "a1"}], did: 0.5, "need": "need-0123456789", "n": 3}
    y = n.shorten(x)
    assert y == {"items": [{"id": "i1", "seller": "a1", "title": "a1"}], "a1": 0.5, "need": "n1", "n": 3}
    assert n.shorten(oid) == "i1" and n.restore({"target": "i1", "args": {"need": "n1", "to": "a1"}, "x": "i2"}) == {
        "target": oid, "args": {"need": "need-0123456789", "to": did}, "x": "i2"}


def test_a_garbled_answer_gets_one_more_chance_and_calls_have_a_budget():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        good = lambda m: json.dumps({"decisions": [{"action": "accept", "target": items_by_category(m)["coffee"]}]})   # noqa: E731
        mock = MockLLM([lambda m: '{"decisions": [{"action":', good])
        alice.brain = llm_brain(mock)
        await shop.ingest([await alice.share_card()])
        shop.brain.news_only = False
        await shop.step()
        await alice.step()
        assert len(mock.requests) == 2 and "nothing else" in mock.requests[1][-1]["content"]
        assert [e["by"] for e in alice.decision_log] == ["llm"] and "llm_fallbacks" not in alice.metrics.counters
        text = json.dumps(mock.requests[0])
        assert "did:key:" not in text and "sha256:" not in text                    # no ids to copy out
        assert mock.requests[0][0]["content"].count("coffee") == 0                 # the instructions are the same for everyone
        # nothing to decide: nothing is asked. And today's calls can be used up
        await alice.step()
        assert len(mock.requests) == 2
        alice.brain.calls_per_day = 2
        await slip_in(alice, shop, "coffee")
        await alice.step()
        assert len(mock.requests) == 2 and alice.decision_log[-1]["by"] == "rule"
    run(scenario)


# --------------------------------------------------------------------------- a week with a model that is all of it at once


def test_a_market_survives_a_busy_garbled_and_hostile_model_and_keeps_a_record(tmp_path):
    ep = Endpoint(latency=0.001, busy=0.1, garbled=0.1, hostile=0.25, down=(20, 45), seed=3)

    async def week(path):
        cfg = SimConfig.scaled(40, transport="memory", seed=5, rounds=6, llm=0.6, llm_decides=True, trajectories=str(path),
                               llm_client=client_for(ep, rest_s=0.05))
        return await run_world(cfg, tmp_path / "out", verbose=False)
    rep = asyncio.run(week(tmp_path / "t.jsonl"))
    m = rep["models"]
    assert rep["totals"]["money_conserved"] and rep["first_principle"]["deals"] > 30
    assert m["persons"]["model"]["persons"] > 5 and m["persons"]["rules"]["persons"] > 2
    assert m["calls"] > 25 and m["fallbacks"] > 0 and m["vetoed"] > 10 and m["endpoint"][0]["outages"] >= 1
    recs = [json.loads(line) for line in (tmp_path / "t.jsonl").read_text().splitlines()]
    assert len(recs) == m["records"] > 20 and {r["drive"] for r in recs} == {"buy", "sell", "read"}
    rows = [(d["action"], what, v) for r in recs for d in r["decisions"] for what, v in d["rewards"]]
    for action, what in (("accept", "reaction"), ("buy", "completed"), ("buy", "vetoed"), ("block", "vetoed"), ("propose", "vetoed")):
        assert any(a == action and w == what for a, w, _ in rows), (action, what)
    assert {a for a, w, _ in rows if w == "reaction"} <= {"accept", "fits"} and {a for a, w, _ in rows if w in ("completed", "refunded")} <= {"buy", "fits"}
    for r in recs:
        assert [x["role"] for x in r["messages"][:2]] == ["system", "user"] and r["calls"] == sum(x["role"] == "assistant" for x in r["messages"])
        assert r["reward"] is None or isinstance(r["reward"], float)


def test_a_record_is_written_when_it_is_pushed_out_and_a_decision_without_an_answer_has_no_reward(tmp_path):
    from agora.mind.brain import Decision
    log = Trajectories(limit=2, path=Path(tmp_path / "x.jsonl"))
    for i in range(4):
        d, no = Decision("accept", f"o{i}"), Decision("buy", f"o{i}")
        log.add(agent="a", drive="buy", phase=None, messages=[], decisions=[d, no, Decision("accept", f"o{i}")], kept={id(d)}, calls=1, fallback=False)
        if i != 3:
            log.outcome("a", "accept", f"o{i}", "reaction", 0.6)
        log.outcome("a", "buy", f"o{i}", "completed", 1.0)          # not kept: it never happened
        log.outcome("b", "accept", f"o{i}", "reaction", 1.0)        # someone else's
    assert len(log.records) == 2 and log.flush() == 4
    recs = [json.loads(line) for line in (tmp_path / "x.jsonl").read_text().splitlines()]
    assert [[d["reward"] for d in r["decisions"]] for r in recs] == [[0.6, -0.2, -0.2]] * 3 + [[None, -0.2, -0.2]]
