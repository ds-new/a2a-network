"""What there is to read, made to order on a real node (v0.7): the seller's agent reads what somebody asks for, picks the choices, and the text is put together from its
owner's own pieces, or written by a program of theirs. And what was made for whom is not forgotten when the node goes off."""

import asyncio
import json
import os
import sys
import time

import pytest
from test_e2e import run as run_small
from test_hardening import cand, shop_of
from test_made_to_order import Reads, to_order
from test_node import IDENT, doc
from test_prosumer import peer, run

from agora import clock
from agora.crypto import jws_decode_unverified
from agora.mind.reading import Reader
from agora.node import store as st
from agora.node import writing
from agora.node.config import ConfigError, parse_config
from agora.node.page import sellers_view
from agora.node.runtime import Services, _offer_brief, build_agent
from agora.protocol.schema import INFORMATION, verify_offer, wording

MODEL = {"base_url": "http://127.0.0.1:8000/v1", "name": "some-model"}
CHOICES = [["Kyoto", "Sapporo"], ["for December to February", "for June to August"], ["with children under ten", "bars and night life"]]


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def guide(tmp_path, **line) -> dict:
    """The settings of somebody who writes about cities, seasons and kinds of travellers, a piece on each."""
    for name in ("kyoto", "sapporo", "winter", "summer", "kids", "bars"):
        (tmp_path / f"{name}.md").write_text(f"What I know about {name}.\n", encoding="utf-8")
    d = doc("producer", model=MODEL)
    d["sell"].update(capability=[{"category": "travel", "kind": "information", "unit_cost": 0.0, "base_price": 4.0, "paid_only": True}], product=[],
                     line=[{"category": "travel", "makes": "a travel guide", "choices": CHOICES, **(line or {"parts": [["kyoto.md", "sapporo.md"], ["winter.md", "summer.md"], ["kids.md", ""]]})}])
    return d


def test_a_line_of_things_to_read_says_who_writes_them(tmp_path):
    cfg = parse_config(guide(tmp_path), base_dir=tmp_path)
    assert [[p and p.name for p in g] for g in cfg.sell.lines[0].parts] == [["kyoto.md", "sapporo.md"], ["winter.md", "summer.md"], ["kids.md", None]]
    program = parse_config(guide(tmp_path, program=["python3", "cut.py"], seconds=5, env=["PATH"]), base_dir=tmp_path).sell.lines[0]
    assert (program.program, program.seconds, program.env, program.parts) == (["python3", "cut.py"], 5, ["PATH"], [])
    for wrong, field in (({"tags": ["x"]}, r"line\[0\]\.parts: a text has to be written"),
                         ({"program": ["x"], "parts": [["kyoto.md", "sapporo.md"], ["", ""], ["", ""]]}, r"line\[0\]\.parts: .*not both"),
                         ({"parts": [["kyoto.md"], ["", ""], ["", ""]]}, r"line\[0\]\.parts: expected a file for every choice"),
                         ({"parts": ["kyoto.md"]}, r"line\[0\]\.parts: expected"), ({"parts": 7}, r"line\[0\]\.parts: expected"),
                         ({"parts": [["kyoto.md", "nowhere.md"], ["", ""], ["", ""]]}, r"no such file: .*nowhere\.md"),
                         ({"program": "cut.py"}, r"line\[0\]\.program"), ({"program": ["x"], "seconds": 0}, r"line\[0\]\.seconds"),
                         ({"parts": [["", ""], ["", ""], ["", ""]], "seconds": 9}, r"line\[0\]\.seconds: is about a program"),
                         ({"program": ["x"], "env": ["NO_SUCH_VARIABLE_ANYWHERE"]}, r"line\[0\]\.env: there is no environment variable")):
        with pytest.raises(ConfigError, match=field):
            parse_config(guide(tmp_path, **wrong), base_dir=tmp_path)
    goods = doc("producer", model=MODEL)
    goods["sell"]["line"] = [{"category": "coffee", "makes": "coffee", "choices": [["beans"]], "program": ["x"]}]
    with pytest.raises(ConfigError, match=r"line\[0\]\.program: is for what there is to read"):
        parse_config(goods, base_dir=tmp_path)


def template(tmp_path, code: str, **more):
    (tmp_path / "cut.py").write_text(code, encoding="utf-8")
    return parse_config(guide(tmp_path, program=[sys.executable, "cut.py"], **more), base_dir=tmp_path).sell.lines[0]


def test_a_program_is_told_the_choices_and_nothing_a_stranger_has_written(tmp_path, monkeypatch, caplog):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-this-is-nobodys-business-0123")
    monkeypatch.setenv("MY_TABLE", "prices")
    tells = "import json, os, sys\ntold = json.loads(sys.stdin.readline())\nprint(json.dumps({'told': told, 'env': sorted(os.environ), 'here': os.getcwd(), 'more': sys.stdin.read()}))\n"

    async def scenario():
        async def write(code, **more):
            return await writing.write(template(tmp_path, code, **more), [1, 0, 0], tmp_path)
        said = json.loads(await write(tells))
        assert said["told"] == {"category": "travel", "makes": "a travel guide", "choices": ["Sapporo", "for December to February", "with children under ten"], "picked": [1, 0, 0]}
        assert "ANTHROPIC_API_KEY" not in said["env"] and "MY_TABLE" not in said["env"] and "PATH" in said["env"] and said["here"] == str(tmp_path) and said["more"] == ""
        assert "MY_TABLE" in json.loads(await write(tells, env=["MY_TABLE"]))["env"]
        assert await write("print('  Schnee, 雪.  ')") == "Schnee, 雪."                   # (it need not read what it is told)
        for code, why in (("raise SystemExit('no table')", "ended with code 1: no table"), ("print('   ')", "is empty"), ("print('x' * 300_000)", "more than 60000 characters"),
                          ("print('x' * 70_000)", "longer than 60000"), ("import sys; sys.stdout.buffer.write(bytes([255, 254, 65]))", "UTF-8")):
            caplog.clear()
            assert await write(code) is None and why in caplog.text, code
        # it is stopped, and whatever it has started with it
        (tmp_path / "child.py").write_text("import pathlib, time\ntime.sleep(2.5)\npathlib.Path('late').touch()\n", encoding="utf-8")
        slow = "import subprocess, sys, time\nsubprocess.Popen([sys.executable, 'child.py'])\ntime.sleep(30)\n"
        caplog.clear()
        t0 = time.monotonic()
        assert await write(slow, seconds=1) is None and "not done after 1 s" in caplog.text and time.monotonic() - t0 < 2.4
        await asyncio.sleep(2.5)
        assert not (tmp_path / "late").exists()
        nobody = parse_config(guide(tmp_path, program=["no-such-program-here"]), base_dir=tmp_path).sell.lines[0]
        assert await writing.write(nobody, [0, 0, 0], tmp_path) is None and "could not be started" in caplog.text
    asyncio.run(scenario())


class Picks(Reader):
    """Knows which guide is asked for. (Everything else is as with a model: what it says is checked, and counted.)"""

    def __init__(self, what: dict[str, list[int] | None]):
        super().__init__(None)                     # type: ignore[arg-type]
        self.what, self.rounds = what, []

    async def read_requests(self, agent, requests, offers):
        for r in requests:                       # nothing on the shelf is what anybody asks for: what is written for one is not for another
            for o in offers:
                agent.answers[r["intentId"], wording(o)] = "no"

    async def configure(self, agent, requests, lines):
        self.rounds.append([r["text"] for r in requests])
        return {r["id"]: (0, self.what[r["text"]]) for r in requests if self.what.get(r["text"]) is not None}


SNOW, SUN, CLUB = "a travel guide: we go to Hokkaido in January, our son is six", "Sapporo in the school holidays in July, with a child", "a guide to the bars of Paris"
KNOWS = {SNOW: [1, 0, 0], SUN: [1, 1, 0], CLUB: None}


def writer(w, tmp_path, d, what):
    """A node's agent, in a market."""
    a = build_agent(parse_config(d, base_dir=tmp_path), identity=IDENT, services=Services(bank=peer(w.bank), escrows=[peer(w.escrow)], logistics=peer(w.carrier)), **w.kw)
    a.text_reader = Picks(what)
    return a


def asks(who, text, **kw):
    return who.profile.add_need(text=text, kind=INFORMATION, category="travel", max_price=kw.get("max_price", 5.0))


def test_a_text_is_put_together_for_whoever_asked_and_once_for_two_who_ask_for_the_same(tmp_path):
    async def scenario(w):
        alice, bob, carol = (w.person(n, ["travel"]) for n in ("alice", "bob", "carol"))
        a = writer(w, tmp_path, guide(tmp_path), {**KNOWS, "the same for us": [1, 0, 0]})
        w.agents.append(a)
        await w.up()
        await a.ingest([await alice.publish_intent(asks(alice, SNOW)), await bob.publish_intent(asks(bob, "the same for us")), await carol.publish_intent(asks(carol, CLUB))])
        assert await a.make_to_order() == 1 and sorted(a.text_reader.rounds[0]) == sorted([SNOW, "the same for us", CLUB]) and len(a.text_reader.rounds) == 1
        (tok, offer), = a.active_offer_tokens()
        assert (offer["title"], offer["description"], offer["price"]["amount"]) == ("a travel guide, Sapporo",
                                                                                   "a travel guide: Sapporo; for December to February; with children under ten", 4.0)
        assert verify_offer(tok) and "What I know" not in json.dumps(offer)            # (it is paid for: nobody reads it before)
        text = a.listings[a.sku_of_offer[offer["offerId"]]].content
        assert text == "What I know about sapporo.\n\nWhat I know about winter.\n\nWhat I know about kids."
        both = [r for r in a.open_requests() if r["text"] != CLUB]
        assert [a.answer_to(r)[1]["offerId"] for r in both] == [offer["offerId"]] * 2 and [a.done_about(r) for r in both] == ["made to order for it"] * 2
        assert sum(a._made_batches.values()) == 1 and a.metrics.counters["made_as_asked"] == 1
        # the owner has seen to it that the piece on the season is up to date: what is made from now on says so. A piece that is gone: nothing is made
        (tmp_path / "summer.md").write_text("Rewritten.\n", encoding="utf-8")
        await a.ingest([await bob.publish_intent(asks(bob, SUN))])
        assert await a.make_to_order() == 1 and "Rewritten." in a.listings[a.made_for[next(r for r in a.open_requests() if r["text"] == SUN)["intentId"]]].content
        (tmp_path / "kyoto.md").unlink()
        a.text_reader.what["Kyoto in winter"] = [0, 0, 1]
        await a.ingest([await carol.publish_intent(asks(carol, "Kyoto in winter"))])
        assert await a.make_to_order() == 0 and a.metrics.counters["could_not_be_written"] == 1 and await a.make_to_order() == 0 and len(a.text_reader.rounds) == 3
        # who asked is told, buys it, and reads it; and its owner sees for whom it was
        await a.step()
        assert any(c.offer_id == offer["offerId"] and c.source == "intent" for c in alice.queue)
        read = []
        alice.on_content = lambda eid, o, content: read.append(content)
        done = await alice.buy(cand(tok), reservation=5.0)
        words = a.asked_words[a.sku_of_offer[offer["offerId"]]]
        assert done["status"] == "completed" and read == [text] and words in (SNOW, "the same for us")
        assert [(x["title"], x["status"], x["madeFor"], x["amount"]) for x in sellers_view(a)["sold"]] == [("a travel guide, Sapporo", "inEscrow", words, 4.0)]
        assert _offer_brief(a, offer)["madeFor"] == words
    run(scenario)


def test_a_node_that_goes_off_does_not_forget_for_whom_it_made_what(tmp_path):
    async def scenario(w):
        alice, bob = w.person("alice", ["travel"]), w.person("bob", ["travel"])
        d = guide(tmp_path)
        a = writer(w, tmp_path, d, KNOWS)
        log = []
        a.note = lambda op, data: log.append(json.loads(json.dumps({"op": op, "t": clock.now(), **data})))
        wants = [await alice.publish_intent(asks(alice, SNOW)), await bob.publish_intent(asks(bob, CLUB))]
        await a.ingest(wants)
        before = json.loads(json.dumps(st.snapshot_seller(a)))                       # the last snapshot, and then it is made, and the power goes
        assert await a.make_to_order() == 1
        (sku,), day = a.made_for.values(), int(clock.now() // 86400)
        after = json.loads(json.dumps(st.snapshot_seller(a)))
        for saved, since in ((before, log), (after, [])):
            b = writer(w, tmp_path, d, KNOWS)
            st.restore_seller(b, saved)
            for e in since:
                st.seller_catches_up(b, e)
            await b.ingest(wants)
            assert b.made_for == a.made_for and b.asked_words == {sku: SNOW} and b._made_batches["travel", day] == 1
            assert b.answer_to(next(r for r in b.open_requests() if r["text"] == SNOW))[1]["title"] == "a travel guide, Sapporo"
            assert await b.make_to_order() == 0 and len(b.listings) == 1             # not a second time
            assert b.text_reader.rounds == ([[CLUB]] if since else [])               # (what could not be made is asked about again only if nobody has written down that it was)
        old = {k: v for k, v in after.items() if k not in ("made_for", "asked_words", "asked_how", "made_batches")}      # a state that v0.6 has written
        c = writer(w, tmp_path, d, KNOWS)
        st.restore_seller(c, old)
        assert c.made_for == {} and list(c.listings) == [sku]
    run(scenario)


def test_what_is_over_the_days_limit_is_made_the_next_day():
    async def scenario(w):
        shop, alice, bob, carol = w["shop"], w["alice"], w["bob"], w["carol"]
        made = to_order(shop)
        shop.text_reader, shop.max_made_to_order_per_day = Reads(), 2
        for i, who in enumerate((alice, bob, carol)):
            await shop.ingest([await who.publish_intent(who.profile.add_need(text=f"a winter jacket: with a hood, in L, number {i}", kind="physical", category="apparel", max_price=60.0, ttl_s=3 * 86400))])
        assert await shop.make_to_order() == 2 and await shop.make_to_order() == 0 and len(made) == 2 and len(shop.text_reader.asked) == 1      # (no more questions today)
        clock.get_clock().advance(86400)
        assert await shop.make_to_order() == 1 and len(made) == 3 and [len(x) for x in shop.text_reader.asked] == [3, 1]
        clock.get_clock().advance(86400)
        assert await shop.make_to_order() == 0 and len(shop.text_reader.asked) == 2
    run_small(scenario)


def test_sold_says_what_has_to_be_sent_and_what_came_of_it():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        assert sellers_view(shop)["sold"] == []
        done = await alice.buy(cand(tok), reservation=40.0)
        (sale,) = sellers_view(shop)["sold"]
        assert done["status"] == "completed" and (sale["title"], sale["quantity"], sale["amount"], sale["status"]) == (done["offer"]["title"], 1, done["amount"], "inEscrow") and "madeFor" not in sale
        await shop.follow_up_orders()
        assert sellers_view(shop)["sold"][0]["status"] == "paidOut"
        (eid,) = shop._orders
        shop._orders[eid]["fulfil"] = None
        assert sellers_view(shop)["sold"][0]["status"] == "notSent"
        shop._orders[eid].update(fulfil={}, back=True)
        assert sellers_view(shop)["sold"][0]["status"] == "cameBack" and jws_decode_unverified(tok)[1]["title"] == sale["title"]
    run(scenario)


assert os.name == "posix", "programs are stopped as a group: that is how it is done on Unix"
