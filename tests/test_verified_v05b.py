"""What the sixth verification (docs/reports/v0.5-verification-6.md) found about models and keys; its other findings are tested where they belong
(test_words_alone.py, test_news_at_the_door.py, test_exchange.py)."""

import asyncio
import json
import logging

import pytest
from starlette.responses import JSONResponse, Response
from test_e2e import run
from test_reading import Model, needs, offered, verdicts

from agora import clock
from agora.crypto import KeyPair
from agora.llm import LLMClient, LLMUnavailable, extract_json, llm_config, shared_client, tidy_key
from agora.mind.reading import Reader
from agora.net import MemoryNetwork
from agora.node.config import ConfigError, parse_config
from agora.protocol.schema import make_intent
from agora.skills.market import need_fit

KEY = "sk-ant-api03-Not_A_Real-Key.0123456789"
ASK = [{"role": "user", "content": "Well?"}]


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def talks(answer, *, key=KEY, provider="openai", **kw) -> LLMClient:
    """A client of a server that answers whatever ``answer(request headers)`` returns."""
    async def app(scope, receive, send):
        headers = {k.decode(): v.decode() for k, v in scope["headers"]}
        got = answer(headers)
        await (got if isinstance(got, Response) else JSONResponse(got))(scope, receive, send)
    net = MemoryNetwork()
    net.register("http://model:80", app)
    return LLMClient({"provider": provider, "base_url": "http://model:80", "model": "m", "api_key": key}, http=net.client(), backoff_s=0.001, retries=0, trip_after=10_000, **kw)


def said(content):
    return {"choices": [{"message": {"content": content}}]}


# ------------------------------------------------------------------------------------------------ the key


@pytest.mark.parametrize("key", [KEY + "\n", KEY + "\r\n", f"  {KEY}\t"])
def test_a_line_end_that_came_with_the_key_is_no_part_of_it(key, monkeypatch):
    """As when it is read out of a file. (It could not be sent like that, and the error said so, key and all.)"""
    got = []

    async def scenario():
        c = talks(lambda h: got.append(h["authorization"]) or said("yes"), key=key)
        assert await c.chat(ASK) == "yes" and got == [f"Bearer {KEY}"]
    asyncio.run(scenario())
    monkeypatch.setenv("AGORA_LLM_PROVIDER", "anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", key.replace("\x00", ""))
    assert llm_config()["api_key"] == KEY


@pytest.mark.parametrize("key", [f"{KEY[:9]}\n{KEY[9:]}", KEY + " " + KEY, "clé-" + KEY, KEY + "\x00", "“" + KEY + "”"])
def test_what_cannot_be_a_key_is_said_at_once_and_not_repeated(key, tmp_path, monkeypatch):
    for tried in (lambda: tidy_key(key), lambda: talks(lambda h: said("yes"), key=key)):
        with pytest.raises(ValueError, match="no key has") as e:
            tried()
        assert KEY[-8:] not in str(e.value) and KEY[:8] not in str(e.value)
    if "\x00" not in key:
        monkeypatch.setenv("MY_KEY", key)
        doc = {"agent": {"name": "a", "role": "consumer", "port": 1, "state_dir": "a"}, "services": {"bank": "http://127.0.0.1:2", "escrows": ["http://127.0.0.1:3"]},
               "model": {"provider": "anthropic", "api_key_env": "MY_KEY"}, "buy": {"region": "SG", "likes": {"coffee": 0.5}}}
        with pytest.raises(ConfigError, match="MY_KEY cannot be a key") as e:
            parse_config(doc, base_dir=tmp_path)
        assert KEY[-8:] not in str(e.value)


def test_a_server_that_repeats_the_key_gets_no_part_of_it_into_what_is_said_and_kept(caplog):
    """Also when the place where the message is cut off is in the middle of the key, and when it stands there as JSON has it."""
    caplog.set_level(logging.DEBUG)

    async def scenario(w):
        alice = w["alice"]
        for n in range(150, 260):
            c = talks(lambda h, n=n: Response("x" * n + h["authorization"], status_code=401))
            with pytest.raises(LLMUnavailable) as e:
                await c.chat(ASK)
            assert "sk-ant" not in str(e.value)
        alice.take_reader(Reader(talks(lambda h: JSONResponse({"error": f"bad key {h['authorization']}"}, status_code=401))))
        need, = needs(alice, "pan for induction")
        await alice.text_reader.read(alice, [offered(w["shop"], "wok")], [need])
        kept = json.dumps([alice.memory.summary(20), list(alice.memory.events), alice.decision_log], default=str)
        assert "[key]" in kept and "sk-ant" not in kept
    run(scenario)
    assert "sk-ant" not in caplog.text


def test_two_keys_for_one_model_are_two_clients():
    """One of them would pay for the other."""
    async def scenario():
        a, b = ({"provider": "anthropic", "base_url": "https://api.example", "model": "m", "api_key": k} for k in ("key-1", "key-2"))
        assert shared_client(a) is shared_client(dict(a)) is not shared_client(b) and shared_client(b).cfg["api_key"] == "key-2"
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ answers that are none


DEEP = '{"a":' * 50_000
BODIES = {"deep": Response('{"choices":' + "[" * 100_000, media_type="application/json"), "deep and whole": Response("[" * 100_000 + "]" * 100_000, media_type="application/json"), "number": JSONResponse(said(7)),
          "list": JSONResponse(said([1, 2])), "object": JSONResponse(said({"text": "x"})), "no choices": JSONResponse({"choices": []}), "null": JSONResponse(None), "html": Response("<html>", media_type="text/html")}


@pytest.mark.parametrize("body", BODIES)
@pytest.mark.parametrize("provider", ["openai", "anthropic"])
def test_whatever_a_server_sends_there_is_an_answer_or_there_is_none(body, provider):
    async def scenario():
        with pytest.raises(LLMUnavailable):
            await talks(lambda h: BODIES[body], provider=provider).chat(ASK)
    asyncio.run(scenario())


def test_a_count_of_tokens_that_is_none_does_no_harm():
    async def scenario():
        for usage in ({"prompt_tokens": "many"}, {"prompt_tokens": [1]}, {"prompt_tokens": 1e300}, {"prompt_tokens": -5}, {"prompt_tokens": None}, 5):
            c = talks(lambda h, usage=usage: {**said("yes"), "usage": usage})
            assert await c.chat(ASK) == "yes" and c.stats["prompt_tokens"] == 0
    asyncio.run(scenario())


@pytest.mark.parametrize("junk", [DEEP, "[" * 50_000, "{" * 50_000, '{"requests": 5}', '{"requests": [5]}', '{"requests": [{"id": "n1", "fits": 5}]}', '{"requests": [{"fits": [[1], {"a": 2}, null, 7]}]}',
                                  '{"requests": [{"id": {"a": 1}, "fits": [], "open": 3, "why": [1]}], "steers": {"a": 1}}', '{"requests": [{"id": "n1", "fits": [' + DEEP, "", "\x00", '["a"]', "null", "7"])
def test_an_answer_that_makes_no_sense_leaves_a_round_as_it_is(junk):
    """The buyer goes on by its rules, the seller too, and neither step is lost."""
    async def scenario(w):
        alice, shop = w["alice"], w["shop"]
        need, = needs(alice, "pan for induction")
        it = offered(shop, "wok")
        alice.take_reader(Reader(Model(lambda obs, n: junk)))
        await alice.text_reader.read(alice, [it], [need])
        assert alice.memory.reading(need.need_id, it.offer) is None or need_fit(alice, it, need) == 0.0
        rep = await alice.step()
        assert rep["purchases"] == []
        shop.store.add(make_intent(KeyPair.from_seed("them"), consumer_url="http://127.0.0.1:9/a2a", text="washed beans", kind="physical", category="coffee", max_price=60.0, region="SG"))
        await shop.produce("coffee")
        shop.text_reader = Reader(Model(lambda obs, n: junk))
        await shop.read_requests()
        await shop.step()
        assert shop.text_reader.client.asked and shop.count("texts_read") == 0
    run(scenario)


def test_an_answer_that_follows_long_thoughts_is_found():
    answer = {"requests": [{"id": "n1", "why": "x", "fits": [], "open": []}], "steers": []}
    for before in ("<think>" + "hm " * 200_000 + "</think>", "<think>{no}</think>```json\n", "Let me see {this}: "):
        assert extract_json(before + json.dumps(answer) + "\n```") == answer
    for none in ("", "{", None, 5, ["{}"], "no object here", "}{"):
        with pytest.raises(ValueError):
            extract_json(none)


def test_the_verdicts_of_a_sensible_answer_still_count():
    async def scenario(w):
        alice = w["alice"]
        need, = needs(alice, "pan for induction")
        it = offered(w["shop"], "wok")
        alice.take_reader(Reader(Model(verdicts(wok="fits"))))
        await alice.text_reader.read(alice, [it], [need])
        assert need_fit(alice, it, need) == 1.0
    run(scenario)
