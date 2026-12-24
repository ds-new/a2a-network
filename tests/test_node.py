"""agora.node: one agent as one process.

  * config parsing and validation (errors name the field);
  * build_agent assembles the right class and drives for every role;
  * identity, object store and runtime state survive a restart;
  * the local control API refuses requests without the bearer token and leaks no secrets;
  * a few Nodes in one process, over real HTTP, trade;
  * a localnet of subprocesses trades (smoke test, kept small for a 2-core machine).
"""

import asyncio
import json
import os
import stat
import threading
import time
from itertools import takewhile
from pathlib import Path

import httpx
import pytest
import uvicorn
from starlette.responses import Response

from agora import clock
from agora.agents.base import Peer
from agora.agents.consumer import ConsumerAgent
from agora.agents.infra import BankAgent, EscrowAgent, LabelerAgent, LogisticsAgent
from agora.agents.merchant import MerchantAgent
from agora.agents.prosumer import ProsumerAgent
from agora.crypto import KeyPair
from agora.llm import llm_config
from agora.node import store as st
from agora.node.config import ConfigError, load_config, parse_config
from agora.node.localnet import LocalNet, cast_scaled, format_totals, free_ports, summarize, write_configs
from agora.node.localnet import main as localnet_main
from agora.node.principal import AutoPrincipal
from agora.node.runtime import Node, Services, build_agent, buy_face, sell_face
from agora.protocol.store import ObjectStore
from agora.sim.claude_api import MessagesAPI

EXAMPLES = Path(__file__).resolve().parents[1] / "examples" / "localnet"
SERVICES = {"bank": "http://127.0.0.1:9001", "escrows": ["http://127.0.0.1:9003"], "logistics": "http://127.0.0.1:9002"}


def doc(role="prosumer", **extra):
    d = {"agent": {"name": "x", "role": role, "port": 9101, "state_dir": "st"}, "services": dict(SERVICES)}
    if role in ("prosumer", "producer"):
        d["sell"] = {"regions": ["SG"],
                     "capability": [{"category": "coffee", "kind": "physical", "unit_cost": 7.0, "base_price": 30.0,
                                     "inputs": {"raw:coffee": 1}, "input_price": {"raw:coffee": 8.0}}],
                     "product": [{"category": "coffee", "title": "beans", "inventory": 10}]}
    if role in ("prosumer", "consumer"):
        d["buy"] = {"region": "SG", "likes": {"coffee": 0.8},
                    "need": [{"text": "beans", "kind": "physical", "category": "coffee", "max_price": 35.0}]}
    if role == "prosumer":
        d["buy"].pop("need")
        d["input"] = [{"category": "raw:coffee", "lot": 40, "reorder_point": 10, "opening_stock": 5}]
    d.update(extra)
    return d


def fake_services():
    def p(name, role):
        k = KeyPair.from_seed(f"svc:{name}")
        return Peer(k.did, f"http://127.0.0.1:1/{name}", f"http://127.0.0.1:1/{name}/a2a", [role], f"{role}:{name}")
    return Services(bank=p("bank", "bank"), escrows=[p("escrow", "escrow")], logistics=p("carrier", "logistics"))


IDENT = {"agent_seed": "a" * 64, "principal_seed": "b" * 64}


# --------------------------------------------------------------------------- config


def test_example_configs_parse():
    roaster = load_config(EXAMPLES / "roaster.toml")
    assert roaster.role == "prosumer" and roaster.sell and roaster.buy and roaster.inputs[0].lot == 40
    assert roaster.state_dir == (EXAMPLES / "state" / "roaster").resolve()
    alice = load_config(EXAMPLES / "alice.toml")
    assert alice.role == "consumer" and alice.buy.needs[0].max_price == 35.0 and alice.sell is None
    assert alice.buy.likes == {"coffee": 0.8, "coffee-news": 0.6}
    mei = load_config(EXAMPLES / "mei.toml")
    assert mei.principal.mode == "human" and mei.buy.attention_per_day == 12 and mei.buy.social.contact == {"email": "mei@example.org"}
    # what is commented out there is right, too
    text = (EXAMPLES / "mei.toml").read_text(encoding="utf-8")
    import tomllib  # noqa: PLC0415
    claude, other = (tomllib.loads("[model]\n" + "\n".join(x.removeprefix("# ") for x in takewhile(lambda x: " = " in x, block.splitlines()[1:])))["model"]
                     for block in text.split("# [model]")[1:])
    assert claude == {"provider": "anthropic"} and set(other) == {"base_url", "name", "api_key_env", "json", "calls_per_day", "record"}


def test_the_example_for_a_public_node(tmp_path):
    for name in ("shop.toml", "fullchain.pem", "privkey.pem"):
        (tmp_path / name).write_text((EXAMPLES.parent / "public" / "shop.toml").read_text(encoding="utf-8") if name == "shop.toml" else "-")
    cfg = load_config(tmp_path / "shop.toml")
    assert cfg.base_url == "https://shop.example.org:8443" and not cfg.is_local and cfg.tls.key and cfg.limits.peers_per_host == 4
    d = doc("consumer")
    d["agent"].update(host="0.0.0.0", allow_plain_http=True)
    with pytest.raises(ConfigError, match="agent.public_url"):
        parse_config(d)


def test_a_node_can_say_who_it_is_before_it_has_an_account(tmp_path, capsys):
    from agora.node.__main__ import main as node_main  # noqa: PLC0415
    (tmp_path / "x.toml").write_text((EXAMPLES / "alice.toml").read_text(encoding="utf-8"), encoding="utf-8")
    assert node_main(["--config", str(tmp_path / "x.toml"), "--whoami"]) == 0
    said = capsys.readouterr().out
    who = dict(line.split() for line in said.splitlines())
    assert set(who) == {"agent", "principal"} and all(v.startswith("did:key:z") for v in who.values())
    assert node_main(["--config", str(tmp_path / "x.toml"), "--whoami"]) == 0 and capsys.readouterr().out == said   # and it stays so


@pytest.mark.parametrize("mutate, field", [
    (lambda d: d["sell"]["capability"][0].update(unit_cost="seven"), r"sell\.capability\[0\]\.unit_cost"),
    (lambda d: d["agent"].update(role="wizard"), r"agent\.role"),
    (lambda d: d["agent"].pop("port"), r"agent\.port: is required"),
    (lambda d: d["agent"].update(prot=1), r"agent\.prot: unknown key"),
    (lambda d: d["sell"]["product"][0].update(category="tea"), r"sell\.product\[0\]\.category"),
    (lambda d: d["buy"].update(likes={"coffee": 3}), r"buy\.likes\.coffee"),
    (lambda d: d["services"].update(bank="ftp://x"), r"services\.bank"),
    (lambda d: d["services"].pop("escrows"), r"services\.escrows"),
    (lambda d: d["input"][0].update(category="raw:tea"), r"input\[0\]\.category"),
    (lambda d: d.update(bank={"account": []}), r"^bank: only a node"),
    (lambda d: d["sell"].update(regions=[]), r"sell\.regions"),
])
def test_config_errors_name_the_field(mutate, field):
    d = doc()
    mutate(d)
    with pytest.raises(ConfigError, match=field):
        parse_config(d)


def test_role_tables_must_match():
    with pytest.raises(ConfigError, match="^sell: a consumer"):
        parse_config({**doc("consumer"), "sell": doc()["sell"]})
    with pytest.raises(ConfigError, match="^sell: a producer"):
        parse_config({k: v for k, v in doc("producer").items() if k != "sell"})
    with pytest.raises(ConfigError, match="services.bank"):
        parse_config({"agent": {"name": "e", "role": "escrow", "port": 1, "state_dir": "s"}})
    bank = parse_config({"agent": {"name": "b", "role": "bank", "port": 1, "state_dir": "s"},
                         "bank": {"account": [{"did": KeyPair.from_seed("p").did, "balance": 10}]}})
    assert bank.bank_accounts[0].balance == 10.0


# --------------------------------------------------------------------------- assembly


def test_build_agent_for_every_role():
    sv = fake_services()
    http = httpx.AsyncClient()
    build = lambda d: build_agent(parse_config(d), identity=IDENT, services=sv, http=http)  # noqa: E731

    pro = build(doc("prosumer"))
    assert isinstance(pro, ProsumerAgent) and pro.roles() == ["producer", "consumer"]
    assert sell_face(pro) is pro.seller and buy_face(pro) is pro.buyer and pro.seller.make_listing is not None
    assert pro.did == KeyPair.from_seed("a" * 64).did and pro.buyer.principal_did == KeyPair.from_seed("b" * 64).did
    assert pro.seller.payout == pro.buyer.principal_did           # sales are paid where purchases are paid from
    assert isinstance(pro.buyer.principal, AutoPrincipal)
    assert pro.buyer.profile.trade and pro.buyer.profile.max_quantity >= 80 and pro.buyer.profile.likes["raw:coffee"] == 0.9
    assert pro.inputs_cfg["raw:coffee"]["lot"] == 40
    assert pro.store.trusted_escrows == {sv.escrows[0].did}

    prod = build(doc("producer"))
    assert type(prod) is MerchantAgent and buy_face(prod) is None and prod.payout == KeyPair.from_seed("b" * 64).did
    lst = prod.make_listing("coffee", False, 31.0)
    assert lst.title == "beans" and lst.list_price == 31.0 and lst.inventory == 10 and lst.ship_regions == ["SG"]

    con = build(doc("consumer"))
    assert type(con) is ConsumerAgent and sell_face(con) is None and con.bank is sv.bank

    infra = {"bank": BankAgent, "logistics": LogisticsAgent, "labeler": LabelerAgent, "escrow": EscrowAgent}
    for role, cls in infra.items():
        d = {"agent": {"name": role, "role": role, "port": 9001, "state_dir": "s"}}
        if role == "escrow":
            d["services"] = {"bank": SERVICES["bank"], "logistics": SERVICES["logistics"]}
        if role == "labeler":
            with pytest.raises(ConfigError, match="services.escrows"):   # it reads settlements: whose?
                parse_config(d)
            d["services"] = {"escrows": SERVICES["escrows"]}
        a = build_agent(parse_config(d), identity={"agent_seed": "c" * 64}, services=sv, http=http)
        assert type(a) is cls
    esc = build_agent(parse_config({"agent": {"name": "e", "role": "escrow", "port": 1, "state_dir": "s"},
                                    "services": {"bank": SERVICES["bank"], "logistics": SERVICES["logistics"]},
                                    "escrow": {"fee_bps": 70}}), identity={"agent_seed": "c" * 64}, services=sv, http=http)
    assert esc.fee_bps == 70 and esc.bank is sv.bank and esc.carriers == {sv.logistics.did}


def test_a_node_says_what_it_makes_to_order_and_makes_it_as_asked():
    """[[sell.line]] (v0.6): a kind of thing and groups of choices. A model that reads says which of them a request asks for, and that is what is made."""
    line = {"category": "coffee", "makes": "roasted coffee", "choices": [["whole beans", "ground for filter"], ["250 g", "1 kg"]], "inventory": 6}
    model = {"base_url": "http://127.0.0.1:8000/v1", "name": "some-model"}
    d = doc("producer", model=model)
    d["sell"]["line"] = [line]
    cfg = parse_config(d)
    assert cfg.sell.lines[0].choices == [["whole beans", "ground for filter"], ["250 g", "1 kg"]]
    for mutate, field in ((lambda x: x["sell"]["line"][0].update(category="tea"), r"sell\.line\[0\]\.category"),
                          (lambda x: x["sell"]["line"][0].update(choices=[]), r"sell\.line\[0\]\.choices"),
                          (lambda x: x["sell"]["line"][0].update(choices=[["a", "a"]]), r"sell\.line\[0\]\.choices"),
                          (lambda x: x["sell"]["line"][0].update(choices=["whole beans"]), r"sell\.line\[0\]\.choices"),
                          (lambda x: x["sell"]["line"][0].update(colour="red"), r"sell\.line\[0\]\.colour"),
                          (lambda x: x.pop("model"), r"^sell\.line: making to order takes a model"),
                          (lambda x: x["model"].update(looks_on=True, record=True), r"^sell\.line: making to order takes a model")):
        bad = json.loads(json.dumps(d))
        mutate(bad)
        with pytest.raises(ConfigError, match=field):
            parse_config(bad)
    only = json.loads(json.dumps(d))             # nothing for the shelf, everything to order: that is a shop too
    only["sell"].pop("product")
    assert parse_config(only).sell.products == []
    shop = build_agent(cfg, identity=IDENT, services=fake_services(), http=httpx.AsyncClient())
    assert shop.lines == {"coffee": [{"makes": "roasted coffee", "choices": line["choices"], "template": cfg.sell.lines[0]}]} and not shop.on_the_spot
    shop.wish = {"line": shop.lines["coffee"][0], "choice": [1, 0], "for": {}}
    lst = shop.make_listing("coffee", False, 31.0)
    assert (lst.title, lst.description, lst.inventory, lst.list_price, lst.ship_regions) == ("roasted coffee, ground for filter",
                                                                                              "roasted coffee: ground for filter; 250 g", 6, 31.0, ["SG"])
    shop.wish = None
    assert shop.make_listing("coffee", False, 31.0).title == "beans"          # (for the shelf: the templates, as before)


def test_auto_principal_never_buys_on_impulse():
    from agora.mind.profile import UserProfile
    ap = AutoPrincipal(UserProfile(likes={"coffee": 0.8, "tea": 0.2}), rating=5)
    assert {"click", "favorite"} <= ap.react({"category": "coffee"}, "ALLOW").actions
    assert not ap.react({"category": "tea"}, "ALLOW").actions & {"click", "favorite"}
    assert not ap.react({"category": "coffee"}, "INTERSTITIAL").actions & {"favorite"}
    assert not any(ap.react({"category": c}, "ALLOW").wants_buy for c in ("coffee", "tea", "x"))
    assert ap.inspect({"category": "coffee"}) == (True, 5)


# --------------------------------------------------------------------------- persistence


def test_identity_is_created_once_private_and_stable(tmp_path):
    a = st.load_or_create_identity(tmp_path / "n", with_principal=True)
    b = st.load_or_create_identity(tmp_path / "n", with_principal=True)
    assert a == b and len(a["agent_seed"]) == 64 and a["agent_seed"] != a["principal_seed"]
    assert stat.S_IMODE(os.stat(tmp_path / "n" / st.IDENTITY).st_mode) == 0o600
    assert stat.S_IMODE(os.stat(tmp_path / "n").st_mode) == 0o700
    tok = st.load_or_create_token(tmp_path / "n")
    assert tok == st.load_or_create_token(tmp_path / "n")
    assert stat.S_IMODE(os.stat(tmp_path / "n" / st.TOKEN).st_mode) == 0o600
    # same DID across restarts; a seed in the config wins
    cfg = parse_config(doc("consumer"), base_dir=tmp_path)
    sv = fake_services()
    d1 = build_agent(cfg, identity=a, services=sv).did
    d2 = build_agent(cfg, identity=st.load_or_create_identity(tmp_path / "n", with_principal=True), services=sv).did
    assert d1 == d2
    c = st.load_or_create_identity(tmp_path / "n", with_principal=True, seed="fixed")
    assert c["agent_seed"] == "fixed" and c["principal_seed"] == a["principal_seed"]
    assert "principal_seed" not in st.load_or_create_identity(tmp_path / "n", with_principal=False)


def test_object_store_survives_restart(tmp_path):
    async def scenario():
        sv = fake_services()
        agent = build_agent(parse_config(doc("prosumer"), base_dir=tmp_path), identity=IDENT, services=sv)
        journal = st.ObjectJournal(tmp_path)
        agent.on_stored = journal.append
        agent.seller.stock["raw:coffee"] = 30
        for _ in range(2):
            assert await agent.seller.produce("coffee") is not None    # publish goes through the drive's ingest
        await agent.seller.publish_capabilities()
        await agent.buyer.share_card()
        await agent.ingest(["not a token", 42])
        journal.close()
        with (tmp_path / st.OBJECTS).open("a") as f:
            f.write('"torn')   # a crash mid-line
        fresh = ObjectStore({sv.escrows[0].did})
        kept, dropped = (journal := st.ObjectJournal(tmp_path)).replay(fresh)
        assert kept == 4 and dropped == 1 and (tmp_path / st.OBJECTS).read_text().endswith('"torn')      # (as it was, until everything else could be read, too)
        journal.tidy()
        assert set(fresh.offers) == set(agent.store.offers) and len(fresh.offers) == 2
        assert set(fresh.capability_cards) == set(agent.store.capability_cards)
        assert set(fresh.interest_cards) == set(agent.store.interest_cards)
        assert len((tmp_path / st.OBJECTS).read_text().splitlines()) == 4   # compacted
    asyncio.run(scenario())


def test_a_node_compares_notes_in_every_tick_or_as_often_as_it_is_told(tmp_path):
    async def rounds(**agent) -> int:
        d = doc("consumer")
        d["agent"] |= agent
        cfg = parse_config(d, base_dir=tmp_path)
        node, n = Node(cfg, http=httpx.AsyncClient()), 0
        node.agent = build_agent(cfg, identity=IDENT, services=fake_services())
        node.announced_at = time.time()

        async def gossip_round(fanout=2):
            nonlocal n
            n += 1
        node.agent.gossip_round = gossip_round
        for _ in range(4):
            await node.tick()
        assert node.tick_errors == 0
        return n
    assert asyncio.run(rounds(state_dir="a")) == 4
    assert asyncio.run(rounds(state_dir="b", gossip_seconds=600)) == 1
    with pytest.raises(ConfigError, match="gossip_seconds"):
        parse_config({"agent": {**doc()["agent"], "gossip_seconds": -1}})


def test_state_snapshot_round_trip(tmp_path):
    async def scenario():
        cfg = parse_config(doc("prosumer"), base_dir=tmp_path)
        sv = fake_services()
        node = Node(cfg, http=httpx.AsyncClient())
        node.agent = a = build_agent(cfg, identity=IDENT, services=sv)
        node._first_start()
        assert a.seller.stock["raw:coffee"] == 5
        a.seller.stock["raw:coffee"] = 25
        tok = await a.seller.produce("coffee")
        a.seller.input_cost["raw:coffee"] = 7.5
        a.seller.price_factor["coffee"] = 0.9
        need = a.buyer.profile.add_need(text="a grinder", kind="physical", category="grinder", max_price=50.0)
        need.attempts = 2
        a.buyer.memory.decided.add("offer-1")
        a.buyer.blocked.add("did:key:zSpam")
        a.buyer.subscriptions["did:key:zShop"] = "http://shop/a2a"
        a.seller.metrics.inc("orders", 3)
        node.deals.append({"status": "completed", "producer": "did:key:zFarm"})
        node.ticks = 7
        assert a.fresh_nonce("seen-before-the-restart")
        node.snapshot()
        assert stat.S_IMODE(os.stat(tmp_path / "st" / st.STATE).st_mode) == 0o600

        node2 = Node(cfg, http=httpx.AsyncClient())
        node2.agent = b = build_agent(cfg, identity=IDENT, services=sv)
        st.ObjectJournal(tmp_path / "st").replay(b.store)   # nothing journaled here; offers come from the snapshot
        node2._restore(st.read_json(tmp_path / "st" / st.STATE))
        assert b.seller.stock["raw:coffee"] == a.seller.stock["raw:coffee"] and b.seller.input_cost == {"raw:coffee": 7.5}
        assert b.seller.price_factor["coffee"] == 0.9 and b.seller.price_for("coffee") == a.seller.price_for("coffee")
        assert set(b.seller.listings) == set(a.seller.listings) and b.seller.offer_of_sku[next(iter(a.seller.listings))][0] == tok
        assert [n.need_id for n in b.buyer.profile.needs] == [need.need_id]
        assert b.buyer.profile.needs[0].attempts == 2 and b.buyer.profile.needs[0].is_open()
        assert "offer-1" in b.buyer.memory.decided and "did:key:zSpam" in b.buyer.blocked
        assert b.buyer.subscriptions == {"did:key:zShop": "http://shop/a2a"}
        # a signed request seen before the restart cannot be used once more after it
        assert not b.fresh_nonce("seen-before-the-restart") and b.fresh_nonce("never-seen")
        assert b.seller.metrics.counters["orders"] == 3 and node2.ticks == 7 and len(node2.deals) == 1
        # the open mandates are kept, so the budget the bank tracks per mandate does not reset on restart
        assert (b.buyer.open_payment, b.buyer.open_checkout) == (a.buyer.open_payment, a.buyer.open_checkout)
        cfg3 = parse_config({**doc("prosumer"), "buy": {**doc("prosumer")["buy"], "budget": 999.0}}, base_dir=tmp_path)
        c = build_agent(cfg3, identity=IDENT, services=sv)
        st.restore_buyer(c.buyer, st.read_json(tmp_path / "st" / st.STATE)["buy"])
        assert c.buyer.open_payment != a.buyer.open_payment and c.buyer.open_checkout == a.buyer.open_checkout

        # a bank's balances and its genesis are restored, and genesis is applied once per DID
        bcfg = parse_config({"agent": {"name": "b", "role": "bank", "port": 1, "state_dir": "bank"},
                             "bank": {"account": [{"did": "did:key:zA", "balance": 100.0}]}}, base_dir=tmp_path)
        bn = Node(bcfg, http=httpx.AsyncClient())
        bn.agent = build_agent(bcfg, identity={"agent_seed": "d" * 64}, services=Services())
        bn._apply_genesis()
        bn.agent.execute_payments([{"payer": "did:key:zA", "payee": "did:key:zB", "amount": 30.0, "reference": "r1"}])
        bn.snapshot()
        bn2 = Node(bcfg, http=httpx.AsyncClient())
        bn2.agent = build_agent(bcfg, identity={"agent_seed": "d" * 64}, services=Services())
        bn2._restore(st.read_json(tmp_path / "bank" / st.STATE))
        bn2._apply_genesis()
        assert dict(bn2.agent.balances) == {"did:key:zA": 70.0, "did:key:zB": 30.0}
    asyncio.run(scenario())


# --------------------------------------------------------------------------- local control API


def test_local_api_requires_the_token_and_leaks_no_secrets(tmp_path):
    async def scenario():
        cfg = parse_config(doc("prosumer"), base_dir=tmp_path)
        node = Node(cfg, http=httpx.AsyncClient())
        ident = st.load_or_create_identity(node.state_dir, with_principal=True)
        node.token = st.load_or_create_token(node.state_dir)
        node.agent = build_agent(cfg, identity=ident, services=fake_services())
        node._first_start()
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=node.local_app()),
                                     base_url="http://127.0.0.1") as c:
            for method, path in (("GET", "/local/state"), ("POST", "/local/need"), ("POST", "/local/offer")):
                assert (await c.request(method, path)).status_code == 401
                assert (await c.request(method, path, headers={"Authorization": "Bearer wrong"})).status_code == 401
                assert (await c.request(method, path, headers={"Authorization": node.token})).status_code == 401
            ok = {"Authorization": f"Bearer {node.token}"}
            r = await c.post("/local/need", headers=ok, json={"text": "a grinder", "kind": "physical",
                                                               "category": "grinder", "max_price": 50})
            assert r.status_code == 400 and "inputs only" in r.json()["error"]      # its mandate is for restocking
            r = await c.post("/local/need", headers=ok, json={"text": "green beans", "kind": "physical",
                                                               "category": "raw:coffee", "max_price": 9})
            assert r.status_code == 201 and r.json()["need"]["category"] == "raw:coffee"
            r = await c.post("/local/need", headers=ok, json={"text": "x", "kind": "physical", "category": "g"})
            assert r.status_code == 400 and "body.max_price" in r.json()["error"]
            r = await c.post("/local/offer", headers=ok, json={"category": "coffee"})
            assert r.status_code == 201 and r.json()["offer"]["inventory"] == 5   # what the opening stock allows
            r = await c.post("/local/offer", headers=ok, json={"category": "coffee"})
            assert r.status_code == 409                                              # inputs used up
            r = await c.get("/local/state", headers=ok)
            assert r.status_code == 200
            s = r.json()
            assert s["role"] == "prosumer" and len(s["offers"]) == 1 and s["needs"][0]["text"] == "green beans"
            text = r.text
            assert node.token not in text and ident["agent_seed"] not in text and ident["principal_seed"] not in text
    asyncio.run(scenario())


# --------------------------------------------------------------------------- nodes over real HTTP


def _cfg(tmp, name, role, port, urls, **tables):
    d = {"agent": {"name": name, "role": role, "port": port, "state_dir": name, "tick_seconds": 0,
                   "bootstrap": [urls["bank"]], "service_wait_s": 10}}
    d.update(tables)
    return parse_config(d, base_dir=tmp)


def test_nodes_trade_over_http_in_one_process(tmp_path):
    async def scenario():
        names = ["bank", "carrier", "escrow", "farm", "maker", "alice"]
        ports = dict(zip(names, free_ports(len(names))))
        urls = {n: f"http://127.0.0.1:{p}" for n, p in ports.items()}
        svc = {"bank": urls["bank"], "escrows": [urls["escrow"]], "logistics": urls["carrier"]}
        idents = {n: st.load_or_create_identity(tmp_path / n, with_principal=True) for n in ("farm", "maker", "alice")}
        pdid = {n: KeyPair.from_seed(i["principal_seed"]).did for n, i in idents.items()}
        farm_sell = {"referral_bps": 0, "regions": ["SG"],
                     "capability": [{"category": "raw:coffee", "kind": "physical", "unit_cost": 4.0, "base_price": 8.0,
                                     "min_quantity": 30, "trade": True}],
                     "product": [{"category": "raw:coffee", "title": "green beans lot", "inventory": 300}]}
        maker = doc("prosumer")
        maker["buy"].update(max_item_price=20.0, max_order_amount=800.0, use_evidence=False, likes={})
        cfgs = [
            _cfg(tmp_path, "bank", "bank", ports["bank"], urls,
                 bank={"account": [{"did": d, "balance": 1000.0} for d in pdid.values()]}),
            _cfg(tmp_path, "carrier", "logistics", ports["carrier"], urls),
            _cfg(tmp_path, "escrow", "escrow", ports["escrow"], urls,
                 services={"bank": urls["bank"], "logistics": urls["carrier"]}),
            _cfg(tmp_path, "farm", "producer", ports["farm"], urls, services=svc, sell=farm_sell),
            _cfg(tmp_path, "maker", "prosumer", ports["maker"], urls, services=svc, sell=maker["sell"],
                 buy=maker["buy"], input=maker["input"]),
            _cfg(tmp_path, "alice", "consumer", ports["alice"], urls, services=svc,
                 buy={**doc("consumer")["buy"], "use_evidence": False, "trial_hours": 0}),
        ]
        http = httpx.AsyncClient(timeout=30, trust_env=False)
        nodes = [Node(c, http=http) for c in cfgs]
        try:
            for n in nodes:
                await n.start()
            for _ in range(5):
                for n in nodes:
                    await n.tick()
            by = {n.cfg.name: n for n in nodes}
            states = {k: await n.state_view() for k, n in by.items()}
            done = lambda k: [d for d in states[k]["purchases"] if d["status"] == "completed"]  # noqa: E731
            assert [d["producerName"].split(":")[-1] for d in done("alice")] == ["maker"]   # retail
            assert [d["category"] for d in done("maker")] == ["raw:coffee"]                 # supply
            assert states["maker"]["sales"]["orders"] >= 1 and states["farm"]["sales"]["orders"] >= 1
            assert states["alice"]["balance"] < 1000.0 < states["farm"]["balance"]
            assert states["bank"]["bank"]["total"] == pytest.approx(3000.0)                 # money is conserved
            maker_did = by["maker"].agent.did
        finally:
            for n in nodes:
                await n.close()
        # restart the maker from its state_dir: same DID, the purchase history and stock are back
        again = Node(cfgs[4], http=http)
        again.services = fake_services()
        again.agent = build_agent(cfgs[4], identity=st.load_or_create_identity(again.state_dir, with_principal=True),
                                  services=again.services)
        again.journal.replay(again.agent.store)
        again._restore(st.read_json(again.state_dir / st.STATE))
        assert again.agent.did == maker_did and again.ticks == 5
        assert [d["category"] for d in again.deals if d["status"] == "completed"] == ["raw:coffee"]
        assert again.agent.seller.listings and again.agent.store.offers and again.agent.buyer.memory.bought
        await http.aclose()
    clock.set_clock(clock.Clock())
    asyncio.run(scenario())


# --------------------------------------------------------------------------- subprocesses


def test_localnet_subprocesses_trade(tmp_path):
    t0 = time.monotonic()
    nodes = write_configs(tmp_path, small=True, tick_seconds=0.3)
    assert len(nodes) == 6
    bank_cfg = load_config(tmp_path / "bank.toml")
    assert len(bank_cfg.bank_accounts) == 3 and "seed" not in (tmp_path / "bank.toml").read_text()
    net = LocalNet(tmp_path, nodes, ticks=150, timeout=50)

    def traded(states: dict) -> bool:       # (on a busy machine five ticks can be over before anything has been delivered)
        s = summarize(nodes, states)
        return bool(states["roaster"]["ticks"] >= 5 and s["retail"] and s["supply"])
    try:
        states = net.run(until=traded)
    finally:
        codes = net.stop()
    s = summarize(nodes, states)
    assert s["retail"] and s["supply"], json.dumps(s["trades"])
    assert s["both_drives"] == ["roaster"]
    assert all(c == 0 for c in codes.values()), codes            # SIGTERM: graceful exit, state written
    assert json.loads((tmp_path / "state" / "roaster" / st.STATE).read_text())["ticks"] >= 5
    assert time.monotonic() - t0 < 60


def test_a_network_with_you_in_it(tmp_path):
    """``localnet --with-me``: one of the agents asks the person at this machine, who has a page for it."""
    nodes = write_configs(tmp_path, tick_seconds=0.3, with_me=True)
    assert [n["name"] for n in nodes][-1] == "me" and load_config(tmp_path / "me.toml").principal.mode == "human"
    assert load_config(tmp_path / "alice.toml").buy.social.about.startswith("Weekend climber")
    net = LocalNet(tmp_path, nodes, ticks=10**9, timeout=60)
    mine = nodes[-1]
    try:
        net.start()
        url, key = net.page("me").split("#")
        assert httpx.get(url, trust_env=False).status_code == 200
        end = time.monotonic() + 40
        while time.monotonic() < end:
            p = net.get_state(mine)["principal"]
            if p["inbox"] and p["people"]["suggestions"] and {"coffee", "tea"} <= set(p["onSale"]):
                break
            time.sleep(0.3)
        assert p["inbox"] and p["people"]["suggestions"] and {"coffee", "tea"} <= set(p["onSale"])
        assert httpx.post(url.replace("/ui", "/need"), headers={"authorization": f"Bearer {key}"}, trust_env=False, json={
            "text": "oolong tea leaves", "kind": "physical", "category": "tea", "max_price": 22}).status_code == 201
        while time.monotonic() < end and not net.get_state(mine)["principal"]["arrived"]:
            time.sleep(0.3)
        s = net.get_state(mine)
        assert [a["title"] for a in s["principal"]["arrived"]] == ["oolong tea leaves"]
        # ... and the other half: two of them look for what nobody here has. You say that you have it, they are told, and buy it
        assert {w["text"] for w in s["wanted"]} == {"coffee grinder", "hiking route"} and s["makes"] == [] and s["offers"] == []
        for w in s["wanted"]:
            goods = w["kind"] == "physical"
            r = httpx.post(url.replace("/ui", "/offer"), headers={"authorization": f"Bearer {key}"}, trust_env=False, json={
                "category": w["category"], "title": "the one from my kitchen" if goods else "along the old railway", "price": 40 if goods else 4, "for": w["request"],
                **({"pieces": 1} if goods else {"content": "Start at the station, go north."})})
            assert r.status_code == 201 and r.json()["told"] is True
        while time.monotonic() < end and net.get_state(mine)["sales"]["orders"] < 2:
            time.sleep(0.3)
        assert net.get_state(mine)["sales"] == {"orders": 2, "units": 2, "revenueGross": 44.0}
    finally:
        codes = net.stop()
    assert all(c == 0 for c in codes.values()), codes
    books = net.audit()
    assert books["problems"] == []


def test_a_network_in_which_claude_reads_for_you(tmp_path, monkeypatch, capsys):
    """``localnet --claude``: one flag and a key, and what you ask for in words of your own is found and bought."""
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(SystemExit):
        localnet_main(["--dir", str(tmp_path / "none"), "--claude"])
    assert "ANTHROPIC_API_KEY" in capsys.readouterr().err and not (tmp_path / "none").exists()
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-only-a-test-0123456789")
    write_configs(tmp_path / "usual", with_me=True, claude=llm_config({**os.environ, "AGORA_LLM_PROVIDER": "anthropic"}))
    model = load_config(tmp_path / "usual" / "me.toml").model
    assert (model.provider, model.name, model.base_url) == ("anthropic", "claude-sonnet-5-5", "https://api.anthropic.com") and load_config(tmp_path / "usual" / "alice.toml").model is None
    there = []

    def reads(ask):
        if not there:
            return Response(json.dumps({"type": "error", "error": {"type": "authentication_error", "message": "invalid x-api-key"}}), status_code=401)
        if "here" in ask.schema["properties"]:
            return '{"here": true}'
        obs = json.loads(ask.messages[-1]["content"])
        return json.dumps({"requests": [{"id": r["id"], "why": "loose leaf, roasted", "fits": [o["id"] for o in obs["offers"] if "oolong" in o["title"]], "open": []} for r in obs["requests"]], "steers": []})
    api, (port,) = MessagesAPI(reads), free_ports(1)
    server = uvicorn.Server(uvicorn.Config(api.app, host="127.0.0.1", port=port, log_level="warning"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        time.sleep(0.02)
    monkeypatch.setenv("AGORA_LLM_BASE_URL", f"http://127.0.0.1:{port}")      # (the real one is not asked here)
    d = tmp_path / "net"
    assert localnet_main(["--dir", str(d), "--claude"]) == 2 and "claude-sonnet-5-5 does not answer: HTTP 401" in capsys.readouterr().err and not d.exists()      # it says so before anything is started
    there.append(True)

    def somebody_asks(net):             # (instead of waiting for Ctrl-C)
        assert "ANTHROPIC_API_KEY" in net._env("me") and "ANTHROPIC_API_KEY" not in net._env("alice")
        nodes = net.nodes
        url, key = net.page("me").split("#")
        assert httpx.post(url.replace("/ui", "/need"), headers={"authorization": f"Bearer {key}"}, trust_env=False, json={
            "text": "roasted oolong, loose and not in bags", "kind": "physical", "category": "tea", "max_price": 22}).status_code == 201
        end = time.monotonic() + 40
        while time.monotonic() < end and not net.get_state(nodes[-1])["principal"]["arrived"]:
            time.sleep(0.3)
        s = net.get_state(nodes[-1])
        assert [a["title"] for a in s["principal"]["arrived"]] == ["oolong tea leaves"]
        assert s["model"]["name"] == "claude-sonnet-5-5" and s["model"]["requests"] >= 1 and s["model"]["trouble"] == ""
    monkeypatch.setattr(LocalNet, "serve", somebody_asks)
    monkeypatch.setattr("agora.node.localnet._stop_when_told", lambda: None)
    try:
        assert localnet_main(["--dir", str(d), "--claude", "--tick-seconds", "0.3"]) == 0
    finally:
        server.should_exit = True
        thread.join(10)
    said = capsys.readouterr().out
    # the first line names the model and where it answers: a stand-in on this machine answers under any name (the fifteenth verification)
    assert said.startswith(f"claude-sonnet-5-5 answers at http://127.0.0.1:{port}.\n") and "bank and escrow agree on every one" in said
    assert f'base_url = "http://127.0.0.1:{port}"' in (d / "me.toml").read_text()
    assert api.asked and api.turned_down == [] and all(a.model == "claude-sonnet-5-5" for a in api.asked)
    assert "sk-ant" not in "".join(p.read_text(errors="replace") for p in tmp_path.rglob("*") if p.is_file())


# --------------------------------------------------------------------------- a generated network of any size


def test_a_generated_cast_of_any_size_can_trade_with_itself():
    hundred = cast_scaled(100)
    roles = [x["role"] for x in hundred]
    assert len(hundred) == 97 and (roles.count("producer"), roles.count("prosumer"), roles.count("consumer")) == (12, 18, 67)
    assert cast_scaled(100) == hundred and cast_scaled(100, seed=2) != hundred      # same seed, same cast
    for n in range(7, 130):
        specs = cast_scaled(n)
        assert len(specs) == n - 3 and len({x["name"] for x in specs}) == len(specs)
        inputs = {i["category"] for x in specs for i in x.get("input", [])}
        sold = {c["category"] for x in specs for c in x.get("sell", {}).get("capability", [])}
        wanted = {nd["category"] for x in specs for nd in x.get("buy", {}).get("need", [])}
        assert inputs <= sold and wanted <= sold                 # every input and every need has someone selling it
    with pytest.raises(ValueError):
        cast_scaled(6)


def test_generated_configs_parse_and_fund_every_principal(tmp_path):
    nodes = write_configs(tmp_path, agents=30, tick_seconds=0.5)
    assert len(nodes) == 30 and len({n["config"] for n in nodes}) == 30
    ports = set()
    for n in nodes:
        cfg = load_config(n["config"])                           # every generated file is a valid node config
        assert cfg.name == n["name"] and cfg.role == n["role"]
        ports.add(cfg.port)
        ports.add(cfg.local_port)
        assert cfg.local_port != 0                               # nothing is left to "any free port" at start
    assert len(ports) == 60 and max(ports) < 32768               # all different, none from the range the system assigns
    bank = load_config(tmp_path / "bank.toml")
    assert len(bank.bank_accounts) == 27                         # one account per principal, service agents have none
    assert sum(a.balance for a in bank.bank_accounts) == pytest.approx(sum(n["funds"] for n in nodes))


def test_totals_for_a_large_network_add_up():
    nodes = [{"name": "bank", "role": "bank", "funds": 0.0, "principal": None},
             {"name": "mk", "role": "prosumer", "funds": 100.0, "principal": "did:x"},
             {"name": "p0", "role": "consumer", "funds": 50.0, "principal": "did:y"},
             {"name": "p1", "role": "consumer", "funds": 50.0, "principal": "did:z"}]
    states = {"bank": {"did": "did:b", "ticks": 3, "ticksDone": True, "bank": {"accounts": 3, "total": 200.0, "payments": 1}},
              "mk": {"did": "did:mk", "ticks": 3, "ticksDone": True, "balance": 110.0, "purchases": [],
                     "sales": {"orders": 1, "units": 1}},
              "p0": {"did": "did:p0", "ticks": 3, "ticksDone": True, "balance": 40.0, "tickErrors": 2,
                     "needs": [{"status": "satisfied"}],
                     "purchases": [{"status": "completed", "producer": "did:mk", "category": "tea", "quantity": 1,
                                    "unitPrice": 10.0, "amount": 10.0}]},
              "p1": {"did": "did:p1", "ticks": 2, "ticksDone": True, "balance": 50.0, "purchases": [],
                     "needs": [{"status": "open"}, {"status": "open"}]}}
    s = summarize(nodes, states)
    assert s["needs"] == {"satisfied": 1, "open": 2} and s["errors"] == 2 and len(s["retail"]) == 1
    text = format_totals(s)
    assert "people who bought at least once:           1 of 2" in text and "tick errors:                               2" in text
    assert "nodes behind on ticks: 1" in text and "open 2, satisfied 1 (of 3)" in text


def test_ports_for_a_network_are_not_ones_the_system_hands_out_by_itself():
    from agora.node.localnet import _assigned_from

    ports = free_ports(120)
    assert len(set(ports)) == 120 and all(10240 <= p < _assigned_from() for p in ports)
    import socket
    taken = [socket.socket() for _ in range(300)]                # what a hundred running nodes do all the time
    try:
        for s in taken:
            s.bind(("127.0.0.1", 0))
        assert not {s.getsockname()[1] for s in taken} & set(ports)
    finally:
        for s in taken:
            s.close()



def test_settings_that_could_not_work_are_refused():
    """v0.7: the thirteenth verification found five settings that nobody checked (L5)."""
    d = doc("producer", model={"base_url": "http://127.0.0.1:8000/v1", "name": "some-model"})
    d["sell"]["capability"][0]["min_quantity"] = 60
    with pytest.raises(ConfigError, match=r"sell\.capability\[0\]\.min_quantity"):
        parse_config(d)
    d["sell"]["capability"][0]["min_quantity"] = 20          # a lot of 20, and 10 pieces on the shelf: nobody could buy it
    d["sell"]["product"][0]["inventory"] = 10
    with pytest.raises(ConfigError, match=r"sell\.product\[0\]\.inventory"):
        parse_config(d)
    d["sell"]["capability"][0].pop("min_quantity")
    d["sell"]["product"][0]["ttl_hours"] = 91 * 24
    with pytest.raises(ConfigError, match=r"sell\.product\[0\]\.ttl_hours"):
        parse_config(d)
    d["sell"]["product"][0].pop("ttl_hours")
    d["sell"]["ttl_hours"] = 91 * 24                         # the shop's own, which every information offer falls back on (fifteenth verification)
    with pytest.raises(ConfigError, match=r"sell\.ttl_hours"):
        parse_config(d)
    d["sell"].pop("ttl_hours")
    for n in (1, 2, 3):
        d["model"]["calls_per_day"] = n
        with pytest.raises(ConfigError, match=r"model\.calls_per_day"):
            parse_config(d)
    d["model"]["calls_per_day"] = 0                           # 0 is "never asked", which is a setting of its own
    assert parse_config(d).model.calls_per_day == 0
    d["model"].pop("calls_per_day")
    d["sell"]["line"] = [{"category": "coffee", "makes": "roasted coffee", "choices": [["ground ", "ground"]]}]
    with pytest.raises(ConfigError, match=r"sell\.line\[0\]\.choices"):
        parse_config(d)
