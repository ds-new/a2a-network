"""A node with several banks, escrows and carriers (v0.8): what its file can say, how it starts while one of them is away, and what its page shows of all this."""

import asyncio
import json
from dataclasses import replace

import httpx
import pytest
from test_hardening import cand, shop_of
from test_made_to_order import Reads, to_order
from test_node import IDENT, SERVICES, doc, fake_services
from test_prosumer import Net, peer
from test_what_can_be_paid import away, two_of_each

from agora import clock
from agora.agents.base import Peer
from agora.crypto import KeyPair
from agora.node import store as st
from agora.node.config import ConfigError, parse_config
from agora.node.localnet import LocalNet, format_summary, summarize, write_configs
from agora.node.runtime import Node, Services, build_agent, buy_face, resolve_services, sell_face
from agora.protocol.schema import verify_intent

DAY = 86400.0


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


# --------------------------------------------------------------------------- the file


def test_one_address_or_a_list_of_them():
    one = parse_config(doc()).services
    assert one.banks == [SERVICES["bank"]] and one.bank == SERVICES["bank"] and one.carriers == [SERVICES["logistics"]] and one.logistics == SERVICES["logistics"]
    d = doc()
    d["services"] = {"bank": ["http://a", "http://b/"], "escrows": ["http://e1", "http://e2"], "logistics": ["http://c1", "http://c2", "http://c1"], "labelers": ["http://l"]}
    got = parse_config(d)
    assert got.services.banks == ["http://a", "http://b"] and got.services.carriers == ["http://c1", "http://c2"]
    assert got.named == got.services.all() == ["http://a", "http://b", "http://c1", "http://c2", "http://e1", "http://e2", "http://l"]


@pytest.mark.parametrize("mutate, field", [
    (lambda d: d["services"].update(bank=["http://a", "http://b"]), r"services\.bank: an order is paid at the bank where its escrow"),
    (lambda d: d["services"].update(logistics=["http://a", "ftp://b"]), r"services\.logistics\[1\]"),
    (lambda d: d["services"].update(bank=[]), r"services\.bank"),
    (lambda d: d["services"].update(logistics=[3]), r"services\.logistics"),
    (lambda d: d["sell"].update(ship_days=-1), r"sell\.ship_days"),
    (lambda d: d["sell"].update(shows=1.5), r"sell\.shows"),
    (lambda d: d["sell"]["capability"][0].update(one_off=-2), r"sell\.capability\[0\]\.one_off"),
    (lambda d: d["buy"].update(waiting_costs=2), r"buy\.waiting_costs"),
    (lambda d: d["buy"].update(need=[{"text": "news", "kind": "information", "category": "ai", "max_price": 2, "within_days": 2}]), r"buy\.need\[0\]\.within_days"),
])
def test_what_does_not_make_sense_is_said_with_the_name_of_the_field(mutate, field):
    d = doc()
    mutate(d)
    with pytest.raises(ConfigError, match=field):
        parse_config(d)


def test_an_escrow_has_one_bank():
    d = {"agent": {"name": "e", "role": "escrow", "port": 9101, "state_dir": "st"}, "services": {"bank": ["http://a", "http://b"], "logistics": ["http://c", "http://d"]}}
    with pytest.raises(ConfigError, match="run a second escrow"):
        parse_config(d)
    d["services"]["bank"] = "http://a"
    cfg = parse_config(d)

    def p(name):
        return Peer(KeyPair.from_seed(name).did, name, name, ["x"], name)
    esc = build_agent(cfg, identity=IDENT, services=Services(bank=p("a"), carriers=[p("c"), p("d")]))
    assert esc.bank.did == p("a").did and esc.carriers == {p("c").did, p("d").did}


def test_what_the_file_says_reaches_the_agent(tmp_path):
    d = doc()
    d["sell"].update(ship_days=1, shows=5, shelf=True)
    d["sell"]["capability"][0].update(one_off=2.5, lead_days=6)
    d["buy"].update(waiting_costs=0.05, need=[{"text": "beans", "kind": "physical", "category": "raw:coffee", "max_price": 9, "within_days": 4}])
    node = Node(parse_config(d, base_dir=tmp_path))
    node.agent = build_agent(node.cfg, identity=IDENT, services=fake_services())
    node._first_start()
    s, b = sell_face(node.agent), buy_face(node.agent)
    assert (s.ship_days, s.shows, s.keeps_a_shelf, s.capabilities["coffee"]["one_off"], s.unit_cost("coffee", alone=True) - s.unit_cost("coffee")) == (1, 5, True, 2.5, 2.5)
    assert b.profile.waiting_costs == 0.05 and b.profile.needs[0].by == pytest.approx(clock.now() + 4 * DAY, abs=5)
    d["sell"].pop("shelf")
    assert not parse_config(d, base_dir=tmp_path).sell.shelf                    # (nothing is made that nobody has paid for, unless somebody says so)
    asyncio.run(node.close())


# --------------------------------------------------------------------------- starting


def config_for(w, tmp_path, bank2, carrier2, escrow2, **agent):
    d = doc("consumer")
    d["agent"].update(service_wait_s=0.4, **agent)
    d["services"] = {"bank": [w.bank.base_url, bank2.base_url], "escrows": [w.escrow.base_url, escrow2.base_url], "logistics": [w.carrier.base_url, carrier2.base_url]}
    return parse_config(d, base_dir=tmp_path)


def test_a_node_finds_out_which_escrow_is_paid_from_which_bank_and_starts_while_one_is_away(tmp_path):
    async def scenario():
        w = Net()
        clock.set_clock(clock.Clock())
        bank2, carrier2, escrow2 = two = two_of_each(w)
        await w.up()
        cfg = config_for(w, tmp_path, *two)
        first = await resolve_services(cfg, w.kw["http"])
        assert first.bank_of == {w.escrow.did: w.bank.did, escrow2.did: bank2.did} and first.away == [] and first.bank.did == w.bank.did
        known = first.known(cfg.services, {})
        assert set(known) == set(cfg.services.all())
        st.write_known(tmp_path, known)
        assert st.read_known(tmp_path) == known
        # the next time two of them are away. It is known who they are: the node starts, and does not ask them first
        away(w, w.bank, w.carrier)
        again = await resolve_services(cfg, w.kw["http"], known=st.read_known(tmp_path))
        assert [p.did for p in again.banks] == [w.bank.did, bank2.did] and set(again.away) == {w.bank.did, w.carrier.did} and again.bank_of == first.bank_of
        # nobody has ever been seen there: it is left out, as long as there is another one
        new = await resolve_services(cfg, w.kw["http"], known={})
        assert [p.did for p in new.banks] == [bank2.did] and [p.did for p in new.carriers] == [carrier2.did] and set(new.away) == {w.bank.base_url, w.carrier.base_url}
        away(w, w.bank, bank2)
        with pytest.raises(RuntimeError, match="not reachable"):
            await resolve_services(cfg, w.kw["http"], known={})
    asyncio.run(scenario())


def test_a_node_buys_through_what_is_there_and_goes_back_when_the_other_is(tmp_path):
    async def scenario():
        w = Net()
        clock.set_clock(clock.Clock())
        two = two_of_each(w)
        bank2, _, escrow2 = two
        shop = shop_of(w)
        shop.escrows, shop.carriers = {e.did: peer(e) for e in (w.escrow, escrow2)}, {c.did: peer(c) for c in (w.carrier, two[1])}
        await w.up()
        cfg = config_for(w, tmp_path, *two)
        st.write_known(st.ensure_dir(cfg.state_dir), (await resolve_services(cfg, w.kw["http"])).known(cfg.services, {}))
        away(w, w.escrow)
        node = Node(cfg, http=w.kw["http"])
        node.open(IDENT, await resolve_services(cfg, w.kw["http"], known=st.read_known(cfg.state_dir)))
        alice = buy_face(node.agent)
        for b in (w.bank, bank2):
            b.open_account(alice.principal_did, 100.0)
        assert set(alice.silent) == {w.escrow.did} and set(alice.open_payments) == {w.bank.did, bank2.did} and await node.balance() == 200.0
        alice.profile.needs[0].text = "coffee"
        await alice.ingest([await shop.produce("coffee")])
        await alice.step()
        assert alice.profile.needs[0].status == "satisfied" and len(escrow2.contracts) == 1 and not w.escrow.contracts
        away(w)
        await alice.step()
        assert not alice.silent
        await node.close()
    asyncio.run(scenario())


# --------------------------------------------------------------------------- the page


def test_the_page_says_what_is_being_made_what_is_left_and_who_is_away(tmp_path):
    async def scenario():
        w = Net()
        clock.set_clock(clock.Clock())
        shop = shop_of(w)
        to_order(shop)
        shop.ship_days, shop.keeps_a_shelf, shop.text_reader = 0, False, Reads()
        await w.up()
        await shop.dress_the_window()
        jacket = next(x for x in shop.listings.values() if x.to_order)
        d = doc("consumer")
        d["buy"].pop("need")
        d["buy"].update(budget=60.0, max_item_price=60.0)
        node = Node(parse_config(d, base_dir=tmp_path), http=w.kw["http"])
        node.token = "t" * 40
        node.open(IDENT, Services(bank=peer(w.bank), escrows=[peer(w.escrow)], logistics=peer(w.carrier)))
        b = buy_face(node.agent)
        w.bank.open_account(b.principal_did, 500.0)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=node.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {node.token}"}) as c:
            r = await c.post("/local/need", json={"text": "a jacket", "kind": "physical", "category": "apparel", "max_price": 60, "within_days": 9})
            assert r.status_code == 201 and r.json()["need"]["daysLeft"] == 9.0
            (need,) = b.profile.needs
            assert verify_intent(await b.publish_intent(need))["neededBy"] == pytest.approx(clock.now() + 9 * DAY, abs=30)
            p = (await c.get("/local/state")).json()["principal"]
            assert p["mandates"]["left"] == 60.0 and p["mandates"]["moreAt"] is None and p["beingMade"] == [] and p["away"] == []
            out = await b.buy(cand(shop.offer_of_sku[jacket.sku][0]), reservation=55.0, need=need)
            assert out["status"] == "being_made"
            b.silent[w.escrow.did] = clock.now()
            s = (await c.get("/local/state")).json()
            (made,) = s["principal"]["beingMade"]
            assert made["title"] == jacket.title and made["dueAt"] == pytest.approx(clock.now() + 3 * DAY, abs=30) and s["principal"]["away"] == ["escrow"]
            left = s["principal"]["mandates"]["left"]
            assert left == round(60.0 - out["amount"], 2) and s["principal"]["mandates"]["moreAt"] == pytest.approx(clock.now() + 30 * DAY, abs=60)
            await c.post("/local/need", json={"text": "another jacket", "kind": "physical", "category": "apparel", "max_price": 60})
            # there is something left, so it is looked for (up to what is left); what is found and costs more waits. With nothing left, everything does
            assert 20 < left < 60 and [n.get("waitsForMoney") for n in (await c.get("/local/state")).json()["needs"]] == [None, None]
            other = b.profile.needs[1]
            b.queue.append(cand(await shop.publish(replace(jacket, sku="dear", list_price=58.0, to_order=False, inventory=1, title="another jacket"))))
            assert (await c.get("/local/state")).json()["needs"][1]["waitsForMoney"] == "found" and b.within_means(other)
            b.paid.append((clock.now(), left - 0.2, w.bank.did))
            assert [n.get("waitsForMoney") for n in (await c.get("/local/state")).json()["needs"]] == [None, "nothing"]
        await node.close()
        assert json.loads((node.state_dir / st.STATE).read_text())["buy"]["needed_by"] == {need.need_id: need.by}
    asyncio.run(scenario())


def test_whoever_makes_the_thing_says_on_the_page_that_it_is_ready(tmp_path):
    async def scenario():
        w = Net()
        clock.set_clock(clock.Clock())
        alice = w.person("alice", ["apparel"], funds=300.0)
        await w.up()
        d = doc()
        d["sell"]["capability"].append({"category": "apparel", "kind": "physical", "unit_cost": 20.0, "base_price": 45.0, "lead_days": 5})
        d["sell"]["product"].append({"category": "apparel", "title": "a jacket", "inventory": 3})
        node = Node(parse_config(d, base_dir=tmp_path), http=w.kw["http"])
        node.token = "t" * 40
        node.open(IDENT, Services(bank=peer(w.bank), escrows=[peer(w.escrow)], logistics=peer(w.carrier)))
        w.net.register(node.agent.base_url, node.agent.app)
        s = sell_face(node.agent)
        to_order(s)
        s.capabilities["apparel"]["lead_days"], s.text_reader, s.shows = 5, Reads(), 1
        await s.dress_the_window()
        jacket = next(x for x in s.listings.values() if x.to_order)
        out = await alice.buy(cand(s.offer_of_sku[jacket.sku][0]), reservation=60.0)
        assert out["status"] == "being_made"
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=node.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {node.token}"}) as c:
            (sold,) = (await c.get("/local/state")).json()["sold"]
            assert sold["readyAt"] == pytest.approx(clock.now() + 5 * DAY, abs=30) and sold["escrowId"] == out["escrowId"] and sold["status"] == "notSent"
            assert (await c.post("/local/ready", json={"escrowId": "x"})).status_code == 409
            r = await c.post("/local/ready", json={"escrowId": out["escrowId"]})
            assert r.status_code == 200 and r.json()["sent"] is True and w.carrier.shipped
            (sold,) = (await c.get("/local/state")).json()["sold"]
            assert "readyAt" not in sold and sold["status"] == "inEscrow"
            assert (await c.post("/local/ready", json={"escrowId": out["escrowId"]})).status_code == 409           # (once)
        assert (await alice.follow_up_orders())[0][1]["status"] == "completed"
        await node.close()
    asyncio.run(scenario())


def test_what_cannot_be_made_after_all_is_called_off_and_paid_back(tmp_path):
    """On the page of whoever makes it. The escrow is away when they say so, and the node is started anew before it is back."""
    async def scenario():
        w = Net()
        clock.set_clock(clock.VirtualClock(1_790_000_000.0))
        alice = w.person("alice", ["apparel"], funds=300.0)
        await w.up()
        d = doc()
        d["sell"]["capability"].append({"category": "apparel", "kind": "physical", "unit_cost": 20.0, "base_price": 45.0, "lead_days": 5})
        d["sell"]["product"].append({"category": "apparel", "title": "a jacket", "inventory": 3})

        def start():
            node = Node(parse_config(d, base_dir=tmp_path), http=w.kw["http"])
            node.token = "t" * 40
            node.open(IDENT, Services(bank=peer(w.bank), escrows=[peer(w.escrow)], logistics=peer(w.carrier)))
            w.net.register(node.agent.base_url, node.agent.app)
            s = sell_face(node.agent)
            to_order(s)
            s.capabilities["apparel"]["lead_days"], s.text_reader, s.shows, s.keeps_a_shelf = 5, Reads(), 1, False
            return node, s
        node, s = start()
        await s.dress_the_window()
        jacket = next(x for x in s.listings.values() if x.to_order)
        inputs = dict(s.stock)
        need = alice.profile.add_need(text=jacket.title, kind="physical", category="apparel", max_price=60.0)
        out = await alice.buy(cand(s.offer_of_sku[jacket.sku][0]), reservation=60.0, need=need)
        assert out["status"] == "being_made"
        need.status = "pending"
        away(w, w.escrow)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=node.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {node.token}"}) as c:
            assert (await c.post("/local/cannot", json={"escrowId": "x"})).status_code == 409
            r = await c.post("/local/cannot", json={"escrowId": out["escrowId"]})
            assert r.status_code == 200 and r.json()["moneyIsBack"] is False
            (sold,) = (await c.get("/local/state")).json()["sold"]
            assert sold["off"] is True and "readyAt" not in sold
        node.ahead.close()                            # (killed: no snapshot is written)
        node, s = start()
        assert s._orders[out["escrowId"]]["off"] is True and jacket.sku not in s.recipes
        clock.get_clock().advance(6 * DAY)            # ... and the day it was promised for goes by
        await s.follow_up_orders()
        assert not any(x["receipt"] for x in w.carrier.shipped.values()) and out["escrowId"] in s._orders
        away(w, w.carrier)                            # the escrow is back, and will not say that nothing was sent before the carrier has said so
        await s.follow_up_orders()
        assert out["escrowId"] in s._orders and w.escrow.contracts[out["escrowId"]]["status"] == "funded"
        away(w)
        await s.follow_up_orders()
        assert out["escrowId"] not in s._orders and w.escrow.contracts[out["escrowId"]]["status"] == "cancelled" and not any(x["receipt"] for x in w.carrier.shipped.values())
        assert w.bank.balances[alice.principal_did] == 300.0 and dict(s.stock) == inputs
        await s.keep_offers_true(jacket.sku)
        assert s.offer_of_sku[jacket.sku][1]["inventory"] == 0 and jacket.sku not in {s.sku_of_offer[p["offerId"]] for _, p in s.active_offer_tokens()}
        # its buyer hears of it by itself, and looks for another one
        await alice.follow_up_orders()
        assert not alice.open_orders and need.is_open() and alice.can_pay() == alice.left_at(w.bank.did) > 0 and not alice.paid
        await node.close()
    asyncio.run(scenario())


# --------------------------------------------------------------------------- real processes


def test_a_network_with_two_of_each_goes_on_trading_while_the_escrow_is_away(tmp_path):
    """The demo network with ``--spare``: the escrow everybody would rather use is killed before anything has been bought, and is back when all is done."""
    nodes = write_configs(tmp_path, small=True, tick_seconds=0.3, spare=True)
    assert [n["name"] for n in nodes if n["role"] in ("bank", "escrow", "logistics")] == ["bank", "carrier", "escrow", "bank-2", "carrier-2", "escrow-2"]
    net = LocalNet(tmp_path, nodes, ticks=10**6, timeout=90, down=("escrow", 0.0, 12.0))

    def traded(states):
        return all(n["status"] == "satisfied" for n in states["alice"]["needs"]) and any(d["status"] == "completed" for d in states["roaster"]["purchases"])
    try:
        states = net.run(until=traded)
    finally:
        codes = net.stop()
    assert net.killed == ["escrow"] and all(c == 0 for c in codes.values()), (net.killed, codes)
    s = summarize(nodes, states)
    assert len(s["retail"]) == 1 and len(s["supply"]) == 1 and s["escrows"]["escrow-2"].get("released", 0) >= 1, s["escrows"]
    books = net.audit()
    assert books["problems"] == [] and books["orders"].get("released") == 2, books
    assert all(line in format_summary(s) for line in ("\nescrow: no contracts", "\nescrow-2: 2 released", "\nbank-2: 4 accounts, total 1250.00, 4 payments"))
