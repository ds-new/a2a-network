"""Claude as an agent's mind: what is sent to Anthropic's Messages API is what its documentation says it takes, and what comes
back is dealt with whatever it is. (agora/sim/claude_api.py turns down what the real service would turn down.)"""

import asyncio
import json
import os
import sys
import threading
import time
from collections import Counter
from dataclasses import asdict, replace

import pytest
import uvicorn
from starlette.responses import JSONResponse, Response

from agora.llm import CLAUDE, LLMClient, LLMUnavailable, llm_config
from agora.net import MemoryNetwork
from agora.node.config import ConfigError, parse_config
from agora.node.localnet import free_ports
from agora.sim import words
from agora.sim.claude_api import MessagesAPI, Turned, check_schema, misfit
from agora.sim.mock_llm import MockLLM
from agora.sim.run import main as sim_main
from agora.sim.run import run_world
from agora.sim.world import SimConfig

ASK = [{"role": "system", "content": "Decide."}, {"role": "user", "content": "Well?"}]
YES_NO = {"type": "object", "properties": {"yes": {"type": "boolean"}}, "required": ["yes"], "additionalProperties": False}


def client(app, **kw) -> LLMClient:
    net = MemoryNetwork()
    net.register("http://claude:80", app)
    cfg = {"provider": "anthropic", "base_url": "http://claude:80", "model": "claude-sonnet-5-5", "api_key": "sk-ant-secret", "json": "schema", "effort": "low"}
    return LLMClient({**cfg, **kw.pop("cfg", {})}, http=net.client(), backoff_s=0.001, **kw)


def test_a_question_to_claude_is_put_the_way_its_documentation_says():
    api = MessagesAPI(lambda ask: json.dumps({"yes": True}))

    async def scenario():
        c = client(api.app)
        assert json.loads(await c.chat(ASK, schema=YES_NO)) == {"yes": True} and api.turned_down == []
        ask = api.asked[0]
        assert (ask.model, ask.system, ask.effort, ask.schema, ask.max_tokens) == ("claude-sonnet-5-5", "Decide.", "low", YES_NO, 8000)
        assert ask.messages == [{"role": "user", "content": "Well?"}]              # the instructions are not one of the messages
        assert c.stats["prompt_tokens"] == 1 + 1 and c.stats["cache_read_tokens"] == 1 and c.stats["completion_tokens"] > 0
        # a second turn, and one without a format
        assert await c.chat([*ASK, {"role": "assistant", "content": "{}"}, {"role": "user", "content": "Again."}])
        assert api.turned_down == [] and api.asked[1].schema is None and len(api.asked[1].messages) == 3
        await c.aclose()
    asyncio.run(scenario())


@pytest.mark.parametrize("stop, asked, why", [("refusal", 1, "declined"), ("max_tokens", 3, "still thinking"), ("schema_enforcement_failed", 3, "format")])
def test_an_answer_that_is_none_is_no_outage(stop, asked, why):
    """The model declines, or thinks until there is no room left for an answer: the agent goes on by its rules, and asks again next time."""
    api = MessagesAPI(lambda ask: (None if stop != "schema_enforcement_failed" else '{"maybe": 1}', "end_turn" if stop == "schema_enforcement_failed" else stop))

    async def scenario():
        c = client(api.app, trip_after=2)
        for _ in range(4):
            with pytest.raises(LLMUnavailable, match=why):
                await c.chat(ASK, schema=YES_NO)
        assert len(api.asked) == 4 * asked and not c.down and c.stats["declined"] == 4 and c.stats["failed"] == 0
    asyncio.run(scenario())


def test_errors_of_the_service_are_told_apart():
    said = []

    def error(status, kind, text, **headers):
        return JSONResponse({"type": "error", "error": {"type": kind, "message": text}}, status_code=status, headers={k.replace("_", "-"): v for k, v in headers.items()})

    async def scenario():
        api = MessagesAPI(lambda ask: said.pop(0))
        c = client(api.app, trip_after=99)
        said[:] = [error(529, "overloaded_error", "Overloaded"), error(429, "rate_limit_error", "slow down", retry_after="0"), '{"yes": false}']
        assert await c.chat(ASK, schema=YES_NO) == '{"yes": false}' and c.stats["retries"] == 2
        # the money is used up: a 400, and nothing to do with the format of the answer
        said[:] = [error(400, "invalid_request_error", "You have reached your specified API usage limits.")]
        with pytest.raises(LLMUnavailable, match="usage limits"):
            await c.chat(ASK, schema=YES_NO)
        assert c.json_mode == "schema" and not said
        # the service says itself whether it makes sense to try again
        said[:] = [error(500, "api_error", "Internal", x_should_retry="false")]
        with pytest.raises(LLMUnavailable, match="HTTP 500"):
            await c.chat(ASK, schema=YES_NO)
        # a wrong key is not tried twice, and is not repeated to anybody
        said[:] = [error(401, "authentication_error", "invalid x-api-key sk-ant-secret")]
        with pytest.raises(LLMUnavailable, match=r"invalid x-api-key \[key\]"):
            await c.chat(ASK, schema=YES_NO)
        # a schema it cannot work out: it is asked without one
        said[:] = [error(400, "invalid_request_error", "output_config.format.schema: Schema is too complex for compilation."), "yes"]
        assert await c.chat(ASK, schema=YES_NO) == "yes" and c.json_mode == "off" and not said
        assert api.asked[-1].schema is None and api.turned_down == []
    asyncio.run(scenario())


def test_something_else_at_the_address_is_an_outage():
    async def portal(scope, receive, send):
        await Response("<html>Please sign in to the hotel's network</html>", media_type="text/html")(scope, receive, send)

    async def scenario():
        c = client(portal, trip_after=2)
        for _ in range(2):
            with pytest.raises(LLMUnavailable, match="no message in it"):
                await c.chat(ASK)
        assert c.down
    asyncio.run(scenario())


def test_the_rules_for_schemas_are_the_documented_ones():
    obj = {"type": "object", "properties": {"a": {"type": "string"}}, "required": ["a"], "additionalProperties": False}
    assert check_schema(obj) == (0, 0) and check_schema({**obj, "required": []}) == (1, 0)
    for bad in ({**obj, "additionalProperties": True}, {k: v for k, v in obj.items() if k != "additionalProperties"}, {"type": "array", "items": obj, "maxItems": 3},
                {"type": "number", "minimum": 0}, {"type": "array", "items": {"type": "object"}}, {"oneOf": [obj]}, {"type": "array", "minItems": 2, "items": obj},
                {**obj, "required": ["b"]}):
        with pytest.raises(Turned):
            check_schema(bad)
    assert misfit({"a": "x"}, obj) is None and "lacks a" in misfit({}, obj) and "has b" in misfit({"a": "x", "b": 1}, obj) and "should be string" in misfit({"a": 1}, obj)


def week(ep, tmp_path, name, **kw):
    kw = {"llm_decides": True, **kw}
    cfg = SimConfig.scaled(40, seed=5, rounds=6, batch_days=0, llm=1.0, trajectories=str(tmp_path / f"{name}.jsonl"), llm_client=client(ep.app, rest_s=0.05), **kw)
    return asyncio.run(run_world(cfg, tmp_path / name, verbose=False)), [json.loads(x) for x in (tmp_path / f"{name}.jsonl").read_text().splitlines()]


def test_a_market_whose_agents_read_with_claude(tmp_path):
    """What a model is for by default: is this what was asked for? One schema, short questions, and every text is asked about once."""
    ep = MockLLM(busy=0.05, seed=3)
    rep, recs = week(ep, tmp_path, "reads", llm_decides=False)
    m = rep["models"]
    assert ep.claude.turned_down == [] and m["what_for"] == "reads" and m["makers"]["model"]["makers"] == 0
    assert len({json.dumps(a.schema) for a in ep.claude.asked}) == 1 == len({a.system for a in ep.claude.asked})
    assert 5 < m["calls"] == len(recs) <= len(ep.claude.asked) and m["decisions"] == 0 and {r["drive"] for r in recs} == {"read"}
    asked = Counter((r["agent"], req["id"], req["asks"], json.dumps({k: v for k, v in o.items() if k != "id"})) for r in recs
                    for q in [json.loads(r["messages"][1]["content"])] for req in q["requests"] for o in q["offers"] if o["category"] == req["category"])
    assert asked and max(asked.values()) <= 2                          # (they may ask for the same thing twice in a week)
    assert any(d["reward"] and d["reward"] > 0 for r in recs for d in r["decisions"]) and rep["totals"]["money_conserved"]


def test_a_market_whose_agents_ask_claude(tmp_path):
    """Everything that persons and makers ask in a week, with and without X's skills, is a request the service takes; a busy and a
    hostile model do no more harm than they do through the other API."""
    ep = MockLLM(busy=0.05, garbled=0.05, hostile=0.2, seed=3)
    rep, recs = week(ep, tmp_path, "claude")
    m = rep["models"]
    assert ep.claude.turned_down == [] and len(ep.claude.asked) > 60
    schemas = {json.dumps(a.schema) for a in ep.claude.asked}
    assert 3 <= len(schemas) <= 5 and all(a.system and a.schema for a in ep.claude.asked)      # few: the service works out each of them once
    assert m["decisions"] > 60 and m["vetoed"] > 10 and rep["totals"]["money_conserved"] and rep["first_principle"]["deals"] > 30
    assert {d["action"] for r in recs for d in r["decisions"] if d["kept"]} >= {"accept", "reject", "buy", "produce", "propose", "fits"}
    assert all("instead" not in r for r in recs)


def test_a_model_that_looks_on_changes_nothing_and_is_recorded_next_to_the_rules(tmp_path):
    ep = MockLLM(hostile=0.3, seed=4)
    rep, recs = week(ep, tmp_path, "shadow", llm_looks_on=True)
    cfg = SimConfig.scaled(40, seed=5, rounds=6, batch_days=0)
    alone = asyncio.run(run_world(cfg, tmp_path / "alone", verbose=False))
    a, b = json.loads(json.dumps(rep, default=str)), json.loads(json.dumps(alone, default=str))
    assert [k for k in a if a[k] != b.get(k)] == ["config", "models", "wall_seconds"] or [k for k in a if a[k] != b.get(k)] == ["config", "models"]
    assert rep["models"]["decisions"] == 0 and len(recs) > 60 and all(r["instead"] is not None and (r["reward"] or 0) <= 0 for r in recs)
    assert any(d["kept"] for r in recs for d in r["decisions"]) and any(d["action"] == "buy" for r in recs for d in r["instead"])


def test_settings_for_claude(tmp_path, monkeypatch):
    base = {"agent": {"name": "a", "role": "consumer", "port": 1, "state_dir": "a"}, "buy": {}, "services": {
        "bank": "http://127.0.0.1:2", "escrows": ["http://127.0.0.1:3"], "logistics": "http://127.0.0.1:4"}}
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(ConfigError, match="ANTHROPIC_API_KEY"):
        parse_config({**base, "model": {"provider": "anthropic"}}, base_dir=tmp_path)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-x")
    m = parse_config({**base, "model": {"provider": "anthropic"}}, base_dir=tmp_path).model
    assert (m.base_url, m.name, m.json, m.effort, m.timeout_s) == (CLAUDE["base_url"], "claude-sonnet-5-5", "schema", "medium", 120.0)
    m = parse_config({**base, "model": {"provider": "anthropic", "name": "claude-haiku-5-5", "effort": "low", "looks_on": True, "record": True}}, base_dir=tmp_path).model
    assert (m.name, m.effort, m.looks_on) == ("claude-haiku-5-5", "low", True)
    for wrong, says in (({"provider": "anthropic", "json": "object"}, "json"), ({"provider": "anthropic", "effort": "most"}, "effort"),
                        ({"provider": "anthropic", "looks_on": True}, "record"), ({"provider": "openai"}, "base_url"), ({"provider": "claude"}, "provider")):
        with pytest.raises(ConfigError, match=says):
            parse_config({**base, "model": wrong}, base_dir=tmp_path)
    for k in ("AGORA_LLM_BASE_URL", "AGORA_LLM_MODEL", "AGORA_LLM_API_KEY", "AGORA_LLM_JSON", "AGORA_LLM_EFFORT"):
        monkeypatch.delenv(k, raising=False)
    assert llm_config() is None
    monkeypatch.setenv("AGORA_LLM_PROVIDER", "anthropic")
    cfg = llm_config()
    assert (cfg["base_url"], cfg["model"], cfg["api_key"], cfg["json"]) == (CLAUDE["base_url"], "claude-sonnet-5-5", "sk-ant-x", "schema")
    assert asdict(replace(m, name="x"))["name"] == "x"


@pytest.fixture
def served(monkeypatch):
    """The model of the environment is a server on this machine, and answers with whatever is set here."""
    say = {"answer": lambda ask: Response(status_code=500)}
    api, (port,) = MessagesAPI(lambda ask: say["answer"](ask)), free_ports(1)
    server = uvicorn.Server(uvicorn.Config(api.app, host="127.0.0.1", port=port, log_level="warning"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        time.sleep(0.02)
    for k, v in (("AGORA_LLM_PROVIDER", "anthropic"), ("AGORA_LLM_BASE_URL", f"http://127.0.0.1:{port}"), ("ANTHROPIC_API_KEY", "sk-ant-only-a-test-0123456789")):
        monkeypatch.setenv(k, v)
    yield say
    server.should_exit = True
    thread.join(10)


def test_the_way_to_the_model_can_lead_through_a_socks_proxy(served, monkeypatch):
    """Proxy programs on somebody's own machine set ALL_PROXY=socks5://... for the whole shell. Without the package for it the client could not even be made."""
    here, asked_for = int(os.environ["AGORA_LLM_BASE_URL"].rsplit(":", 1)[1]), []

    async def pipe(r, w):
        while (some := await r.read(65536)):
            w.write(some)
            await w.drain()
        w.close()

    async def socks(r, w):              # RFC 1928, as much of it as it takes
        _, n = await r.readexactly(2)
        await r.readexactly(n)
        w.write(b"\x05\x00")
        assert (await r.readexactly(4)) == b"\x05\x01\x00\x03"        # a connection, please, to a host by its name
        name = await r.readexactly((await r.readexactly(1))[0])
        asked_for.append((name.decode(), int.from_bytes(await r.readexactly(2), "big")))
        r2, w2 = await asyncio.open_connection("127.0.0.1", here)
        w.write(b"\x05\x00\x00\x01" + bytes(6))
        await asyncio.gather(pipe(r, w2), pipe(r2, w))

    async def go():
        server = await asyncio.start_server(socks, "127.0.0.1", 0)
        for v in ("HTTP_PROXY", "HTTPS_PROXY", "NO_PROXY", "ALL_PROXY"):
            monkeypatch.delenv(v, raising=False)
            monkeypatch.delenv(v.lower(), raising=False)
        monkeypatch.setenv("ALL_PROXY", f"socks5://127.0.0.1:{server.sockets[0].getsockname()[1]}")
        c = LLMClient({**llm_config(), "base_url": "http://model.example:8080"}, retries=0)
        try:
            return await c.chat(ASK, schema=YES_NO)
        finally:
            await c.aclose()
            server.close()
    served["answer"] = lambda ask: '{"yes": true}'
    assert asyncio.run(go()) == '{"yes": true}' and asked_for == [("model.example", 8080)]


def test_what_the_rules_do_is_not_taken_for_what_a_model_does_that_does_not_answer(served, monkeypatch, capsys, tmp_path):
    """With a wrong key the test of reading said "claude-sonnet-5-5 reads: 8%", and a whole week was run: nobody had been asked anything."""
    refuses = lambda ask: Response(json.dumps({"type": "error", "error": {"type": "authentication_error", "message": "invalid x-api-key"}}), status_code=401)  # noqa: E731
    week = ["agora-sim", "--words", "--llm", "--consumers", "4", "--rounds", "1", "--transport", "memory", "--out", str(tmp_path / "week")]
    for served["answer"], why in ((lambda ask: json.dumps({"requests": [], "steers": "none"}), "the answer does not have the format asked for"), (refuses, "does not answer: HTTP 401")):
        assert words.main(["--cases", "3", "--llm"]) == 2
        got = capsys.readouterr()
        assert "claude-sonnet-5-5 does not answer: " in got.err and why in got.err and got.out == ""
    assert "invalid x-api-key" in got.err
    monkeypatch.setattr(sys, "argv", week)
    assert sim_main() == 2 and "does not answer: HTTP 401" in capsys.readouterr().err and not (tmp_path / "week").exists()
    # it is there, and what it does not answer is said: the second request never, the third the second time it is asked
    second, third = (words.make_case(1, n).need["text"] for n in (1, 2))
    asked = Counter()

    def reads(ask):
        (r, *others), = [json.loads(ask.messages[-1]["content"])["requests"]]
        asked[r["asks"]] += 1
        if not others and (r["asks"] == second or r["asks"] == third and asked[third] == 1):
            return refuses(ask)
        return json.dumps({"requests": [{"id": x["id"], "why": "none of them", "fits": [], "open": []} for x in (r, *others)], "steers": []})
    served["answer"] = reads
    assert words.main(["--cases", "3", "--llm"]) == 0
    got = capsys.readouterr()
    assert "| claude-sonnet-5-5 reads " in got.out and "claude-sonnet-5-5 reads: for 1 of these 3 there was no answer, and the rules decided alone. Why: HTTP 401: " in got.out
    assert got.err == "" and asked[second] == asked[third] == 2
    assert sim_main() == 0 and "== models and rules" in (said := capsys.readouterr().out) and "were not answered" not in said
    asked.clear()
    served["answer"] = lambda ask: reads(ask) if sum(asked.values()) < 2 else refuses(ask)
    assert sim_main() == 0 and " questions to the model were not answered. Until one is, an agent goes by its rules." in capsys.readouterr().out
    # no key at all, for the service that wants one; and one that something else was copied along with
    monkeypatch.delenv("AGORA_LLM_BASE_URL")
    for key, said in (("", "ANTHROPIC_API_KEY"), ("sk-ant-a key", "characters in it that no key has")):
        monkeypatch.setenv("ANTHROPIC_API_KEY", key)
        for program in (lambda: words.main(["--cases", "3", "--llm"]), sim_main):
            with pytest.raises(SystemExit):
                program()
            assert said in capsys.readouterr().err
