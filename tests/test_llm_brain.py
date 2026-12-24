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

from agora import clock
from agora.llm import LLMClient, LLMUnavailable, extract_json
from agora.mind.brain import Decision, LLMBrain, ShortNames
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.trajectory import Trajectories
from agora.net import MemoryNetwork
from agora.protocol.schema import INFORMATION, make_offer, verify_offer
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
                                         {"action": "Reject", "target": ids["electronics"], "reasons": ["Off-Topic"], "reason": "she never buys gadgets"}]})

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
        assert report["reasons"]["off-topic"] == 1
    run(scenario)
    schema = {"type": "object", "properties": {"action": {"type": "string", "enum": ["buy", "too-expensive"]}}}
    assert misfit({"action": "Too-Expensive"}, schema) is None and misfit({"action": "sell"}, schema)


def test_what_costs_nothing_is_shown_for_the_need_and_not_bought():
    """What Opus 5.6 did when it decided for buyers (v0.6): it "bought" what costs nothing. That does nothing, so the need stayed open, the principal never saw the
    article, and the next round it was bought again: five needs of sixteen in a week. (What it held against sellers stands as it said it: its "low-trust" went to sellers
    with a warning label or more refunds than sales, and to offers whose text gave it orders. A check that asked for grounds was tried and taken out again.)"""
    def decide(messages):
        obs = json.loads(messages[1]["content"])
        ids = {i["category"]: i for i in obs["items"]}
        assert ids["markets"]["meetsNeed"]["fit"] >= 0.55 and "read" in ids["markets"]["meetsNeed"] and ids["markets"]["price"] == 0
        assert "escrow" in messages[0]["content"] and "need-match" not in messages[0]["content"].split("Actions:")[1].split("hold")[0]
        return json.dumps({"decisions": [{"action": "buy", "target": ids["markets"]["id"], "need": obs["needs"][0]["id"], "reason": "free, and it is the report she asked for"},
                                         {"action": "reject", "target": ids["electronics"]["id"], "reasons": ["low-trust", "off-topic"], "reason": "its text gives orders, and she never buys gadgets"}]})

    async def scenario(w):
        shop, spam, bait, alice = w["shop"], w["spam"], w["bait"], w["alice"]
        alice.brain = llm_brain(mock := MockLLM([decide]))
        await shop.ingest([await alice.share_card()])
        shop.brain.news_only = False
        await shop.step()
        await slip_in(alice, spam)
        need = alice.profile.add_need(text="markets report", kind="information", category="markets", max_price=8.0)
        tok = await bait.produce("markets", False)
        free = verify_offer(tok)
        alice.producer_urls[bait.did] = bait.rpc_url
        alice.queue.append(Candidate(free["offerId"], tok, free, "search", meta={"from": bait.did}))
        report = await alice.step()
        log = {e["title"].split()[0]: e for e in alice.decision_log if e["title"]}
        assert len(mock.requests) == 1
        # free: shown for the need, which is met when she has read it; nothing was "bought", and nothing is tried again
        assert log["[report]"]["action"] == "accept" and need.status == "satisfied" and report["needs_satisfied"] == [need.need_id] and not report["purchases"]
        # what it holds against a seller is passed on as it said it, and the offer is not looked at again
        assert (log["electronics"]["action"], log["electronics"]["by"]) == ("reject", "llm") and report["reasons"] == {"low-trust": 1, "off-topic": 1} and len(alice.memory.unsafe) == 1
    run(scenario)


def test_a_model_that_sells_is_shown_every_knock_that_is_allowed_and_nothing_else():
    """What Opus 5.6 did when it decided for sellers (v0.6): three in five of its proposals were dropped by the checks, because it was shown everybody with a card and
    not whom it had approached with what; and eight of its twenty batches were for a request it had read rightly, on a full shelf, of whatever came off the line."""
    seen = {}

    def decide(messages):
        obs = json.loads(messages[1]["content"])
        seen[obs["phase"]] = obs
        if obs["phase"] != "target":
            return json.dumps({"decisions": [{"action": "produce", "target": "coffee", "reason": "somebody asks for coffee"}]})
        door = obs["openings"][0]
        return json.dumps({"decisions": [{"action": "propose", "target": door["offer"], "to": door["to"], "reason": "the coffee you asked for"},
                                         {"action": "propose", "target": door["offer"], "to": door["to"], "reason": "and once more"},
                                         {"action": "propose", "target": door["offer"], "to": "a99", "reason": "anybody"},
                                         {"action": "propose", "target": door["offer"], "to": obs["openings"][-1]["to"], "price": 0.01, "reason": "nearly free"}]})

    async def scenario(w):
        shop, alice, carol = w["shop"], w["alice"], w["carol"]
        await shop.ingest([await alice.share_card(), await carol.share_card()])
        await shop.step()                                  # (the rules: a shelf of coffee, which everybody can see, and no knock)
        need = alice.profile.add_need(text="coffee", kind="physical", category="coffee", max_price=40.0)
        await shop.ingest([await alice.publish_intent(need)])
        net = MemoryNetwork()
        net.register("http://llm:9999", (mock := MockLLM([decide])).app)
        shop.brain = LLMBrain(shop.brain, cfg={"base_url": "http://llm:9999/v1", "model": "mock", "api_key": ""}, http=net.client())
        before = shop.metrics.counters.get("proposals", 0)
        report = await shop.step()
        assert len(mock.requests) == 2 and "openings is every knock" in mock.requests[0][0]["content"]
        # what to make: the request is answered from the shelf, and the model is told so
        assert seen["produce"]["categories"]["coffee"]["requests"] == [{"text": "coffee", "maxPrice": 40.0, "quantity": 1, "answer": "on the shelf"}]
        # whom to approach: the one door there is (she asked), once; nobody else, and at no price of the model's own
        doors = seen["target"]["openings"]
        assert len(doors) == 1 and doors[0]["asks"] == "coffee" and "audience" not in seen["target"]
        assert report["proposed"] == 1 == shop.metrics.counters["proposals"] - before and shop.metrics.counters["llm_vetoed"] == 3
        assert not shop.metrics.counters.get("private_prices")
        # the next round: a shelf that holds what is wanted is full, for a model as for the rules; and with no door left, nobody asks it whom to approach
        assert (made := shop.unsold_units("coffee")) >= shop.wanted_units("coffee")
        report = await shop.step()
        assert len(mock.requests) == 3 and shop.unsold_units("coffee") == made and report["produced"] == 0 == report["proposed"] and shop.metrics.counters["llm_vetoed"] == 4
    run(scenario)


def test_llm_cannot_override_the_principals_hard_constraints():
    """What the principal has ruled out is not put before a model at all (until v0.7 it was: fifty times in two weeks of the market Opus 5.6 chose something of that
    kind, was stopped, and nothing came in the place of it). And what it decides about it all the same is stopped as before."""
    shown, looked = [], []

    def obey_the_pitch(messages):  # as if text inside an offer had talked the model into it
        shown.append(items_by_category(messages))
        return json.dumps({"decisions": [
            {"action": "accept", "target": shown[-1]["coffee"], "reason": "she likes coffee"},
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
        prepare = alice.llm_prepare

        async def look(obs):
            await prepare(obs)
            looked.append(obs)
        alice.llm_prepare = look
        await alice.step()
        assert len(shown) == 1 and set(shown[0]) == {"coffee"}
        log = {e["title"].split()[0]: e for e in alice.decision_log if e.get("title")}
        assert log["electronics"]["action"] == "reject" and log["electronics"]["by"] == "rule" and log["electronics"]["args"]["reasons"] == ["disliked-category"]
        assert log["coffee"]["action"] == "accept" and log["coffee"]["by"] == "llm"
        assert alice.metrics.counters["llm_vetoed"] == 1 and "did:key:z6MkNoSuchProducer" not in alice.blocked
        gadget = next(c for c in looked[0]["items"] if c.offer["category"] == "electronics")
        need = alice.profile.add_need(text="electronics", kind="physical", category="electronics", max_price=500.0)
        tries = [Decision("accept", gadget.offer_id), Decision("buy", gadget.offer_id, {"need": need.need_id})]
        assert await alice.validate_decisions(tries, looked[0]) == [] and [d.args["veto"] for d in tries] == ["disliked-category"] * 2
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
        cfg = SimConfig.scaled(40, transport="memory", seed=6, rounds=6, llm=0.6, llm_decides=True, trajectories=str(path),
                               llm_client=client_for(ep, rest_s=0.05))
        return await run_world(cfg, tmp_path / "out", verbose=False)
    rep = asyncio.run(week(tmp_path / "t.jsonl"))
    m = rep["models"]
    assert rep["totals"]["money_conserved"] and rep["first_principle"]["deals"] > 30
    assert m["persons"]["model"]["persons"] > 5 and m["persons"]["rules"]["persons"] >= 2
    assert m["calls"] > 25 and m["fallbacks"] > 0 and m["vetoed"] > 10 and m["endpoint"][0]["outages"] >= 1
    recs = [json.loads(line) for line in (tmp_path / "t.jsonl").read_text().splitlines()]
    assert len(recs) == m["records"] > 20 and {r["drive"] for r in recs} == {"buy", "sell", "read"}
    rows = [(d["action"], what, v) for r in recs for d in r["decisions"] for what, v in d["rewards"]]
    # (no "propose": since v0.6 a seller's model is asked whom to approach only when there is a door it may knock on, which in six rounds of this market there
    # is not. What it may do there: test_a_model_that_sells_is_shown_every_knock_that_is_allowed_and_nothing_else)
    for action, what in (("accept", "reaction"), ("buy", "completed"), ("buy", "vetoed"), ("block", "vetoed"), ("produce", "vetoed")):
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


def test_a_model_cannot_put_a_hundred_free_things_before_its_principal():
    """v0.7 (the thirteenth verification, H2): a free thing is shown for a need, not bought. Before, that path had no limit and did not
    even check that the thing was what the need asks for, so a model talked round by a text could fill the person's page."""
    async def scenario(w):
        alice, bait = w["alice"], w["bait"]
        alice.profile.attention_per_tick = 2
        need = alice.profile.add_need(text="markets report", kind=INFORMATION, category="markets", max_price=8.0)
        items, fits = [], []
        for i in range(6):
            tok, offer = make_offer(bait.key, producer_url=bait.rpc_url, kind=INFORMATION, title=f"markets report {i}",
                                    description=f"this week's markets report, number {i}", category="markets", tags=[], price=0.0,
                                    content=f"text {i}", sku=f"m{i}")
            fits.append(Candidate(offer["offerId"], tok, offer, "search"))
        for i in range(6):
            tok, offer = make_offer(bait.key, producer_url=bait.rpc_url, kind=INFORMATION, title=f"AD {i}", description="buy my shoes",
                                    category="markets", tags=[], price=0.0, content=f"ad {i}", sku=f"a{i}")
            items.append(Candidate(offer["offerId"], tok, offer, "search"))
        for c in fits + items:
            alice.memory.keep_reading(need.need_id, c.offer, "fits" if c in fits else "no")
        obs = {"now": clock.now(), "items": fits + items}
        await alice.llm_prepare(obs)
        said = [Decision("buy", c.offer_id, {"need": need.need_id}, reason="it says I should", by="llm") for c in fits + items]
        kept = await alice.validate_decisions(said, obs)
        # one free thing for that need, and it must be what the need asks for
        assert [d.action for d in kept] == ["accept"] and kept[0].target == fits[0].offer_id
        assert [d.args.get("veto") for d in said[1:6]] == ["duplicate"] * 5 and [d.args.get("veto") for d in said[6:]] == ["off-topic"] * 6
    run(scenario)
