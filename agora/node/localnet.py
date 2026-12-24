"""A local network of independent agent processes, for a demo or a smoke test.

    python -m agora.node.localnet --dir /tmp/agora-localnet --ticks 12
    python -m agora.node.localnet --dir /tmp/agora-100 --ticks 12 --agents 100    # a generated network
    python -m agora.node.localnet --dir /tmp/agora-kill --ticks 20 --kill 15      # kill -9 at random, 15 times
    python -m agora.node.localnet --dir /tmp/agora-me --with-me                   # you are in it, with a page in your browser
    python -m agora.node.localnet --dir /tmp/agora-claude --claude                # ... and Claude reads for you

Writes one config per agent into ``--dir``, starts each agent as its own ``python -m agora.node``
subprocess on free ports, waits until every node has run ``--ticks`` ticks, then reads every node's
local control API and prints who sold and bought what. All children are stopped with SIGTERM and
killed if they do not exit in time. At the end the books of the bank and the escrow are compared order by
order (agora/node/audit.py). With ``--kill N``, N times during the run a process is picked at random, bank and
escrow included, killed with SIGKILL and started again a moment later. With ``--with-me`` one more agent joins, and
its principal is you: the address of its page is printed, and the network runs until Ctrl-C.

The cast: bank, carrier (logistics), escrow; one wholesale supplier of green coffee and tea leaves
(sells lots of 30+ to businesses only); two makers (prosumers: sell coffee / tea to people, buy
their raw input from the supplier); one media outlet (sells paid coffee reports); three people.

Money: before anything starts, localnet creates each node's identity (state_dir/identity.json) so it
knows the principals' DIDs, and writes them with an opening balance into the bank's config as
``[[bank.account]]``. The bank opens each account once. Where money comes from in a real
deployment is outside this demo.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import random
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

from ..crypto import KeyPair
from ..llm import CLAUDE, llm_config, why_silent
from . import store as st
from .audit import audit, report

ROOT = Path(__file__).resolve().parents[2]   # directory that contains the agora package

# --------------------------------------------------------------------------- the cast

INFRA = ("bank", "carrier", "escrow")
SPARE = tuple(f"{name}-2" for name in INFRA)          # ... and one more of each (--spare): the second escrow has its account at the second bank
MANY = 20   # above this many processes: start them in groups, follow progress on disk, print totals not rows


def cast(*, small: bool = False) -> list[dict]:
    """Agent specs (without ports); ``small`` keeps one maker and one person (for a quick smoke test)."""
    supplier = {"name": "greenfarm", "role": "producer", "funds": 100.0, "sell": {
        "referral_bps": 0, "regions": ["SG"],
        "capability": [
            {"category": "raw:coffee", "kind": "physical", "unit_cost": 4.8, "base_price": 8.0,
             "min_quantity": 30, "trade": True},
            {"category": "raw:tea", "kind": "physical", "unit_cost": 3.0, "base_price": 5.0,
             "min_quantity": 30, "trade": True}],
        "product": [
            {"category": "raw:coffee", "title": "green arabica beans (wholesale lot)",
             "description": "unroasted arabica for roasters, lots of 30 kg or more", "tags": ["coffee", "wholesale"],
             "inventory": 400},
            {"category": "raw:tea", "title": "dried tea leaves (wholesale lot)",
             "description": "loose leaf for tea makers, lots of 30 kg or more", "tags": ["tea", "wholesale"],
             "inventory": 400}]}}
    roaster = {"name": "roaster", "role": "prosumer", "funds": 2000.0, "sell": {
        "referral_bps": 300, "regions": ["SG"],
        "capability": [{"category": "coffee", "kind": "physical", "unit_cost": 7.0, "base_price": 30.0,
                        "inputs": {"raw:coffee": 1}, "input_price": {"raw:coffee": 8.0}}],
        "product": [{"category": "coffee", "title": "single-origin espresso beans", "tags": ["arabica", "espresso"],
                     "description": "freshly roasted single-origin espresso beans, 1 kg", "inventory": 20},
                    {"category": "coffee", "title": "house blend coffee beans", "tags": ["blend", "filter"],
                     "description": "medium roast house blend for filter coffee, 1 kg", "inventory": 20}]},
        "buy": {"region": "SG", "disclosure": "public", "budget": 5000.0, "max_item_price": 20.0,
                "max_order_amount": 800.0, "use_evidence": False},
        "input": [{"category": "raw:coffee", "kind": "physical", "lot": 40, "reorder_point": 10, "opening_stock": 15}]}
    teahouse = {"name": "teahouse", "role": "prosumer", "funds": 2000.0, "sell": {
        "referral_bps": 300, "regions": ["SG"],
        "capability": [{"category": "tea", "kind": "physical", "unit_cost": 4.0, "base_price": 18.0,
                        "inputs": {"raw:tea": 1}, "input_price": {"raw:tea": 5.0}}],
        "product": [{"category": "tea", "title": "oolong tea leaves", "tags": ["oolong", "loose-leaf"],
                     "description": "roasted oolong loose leaf tea, 250 g", "inventory": 20}]},
        "buy": {"region": "SG", "disclosure": "public", "budget": 5000.0, "max_item_price": 12.0,
                "max_order_amount": 500.0, "use_evidence": False},
        "input": [{"category": "raw:tea", "kind": "physical", "lot": 40, "reorder_point": 10, "opening_stock": 12}]}
    media = {"name": "beanwire", "role": "producer", "funds": 50.0, "sell": {
        "referral_bps": 1000, "regions": ["SG"],
        "capability": [{"category": "coffee-news", "kind": "information", "unit_cost": 0.0, "base_price": 4.0,
                        "paid_only": True}],
        "product": [{"category": "coffee-news", "title": "this week's coffee harvest report",
                     "description": "prices and quality of the new harvest, by origin",
                     "content": "Harvest report: yields up in Minas Gerais, Yirgacheffe lots scarce, prices firm.",
                     "teaser": "which origins will be scarce this year", "tags": ["coffee", "market"]}]}}

    def person(name: str, likes: dict, needs: list[dict], funds: float = 400.0) -> dict:
        return {"name": name, "role": "consumer", "funds": funds,
                "buy": {"region": "SG", "disclosure": "public", "budget": 300.0, "max_item_price": 150.0,
                        "likes": likes, "dislikes": ["sports"], "info_price_max": 6.0, "use_evidence": False,
                        "need": needs}}
    alice = person("alice", {"coffee": 0.8}, [
        {"text": "single-origin espresso beans", "kind": "physical", "category": "coffee", "max_price": 35.0}])
    bob = person("bob", {"tea": 0.8, "coffee-news": 0.6}, [
        {"text": "oolong tea leaves", "kind": "physical", "category": "tea", "max_price": 22.0},
        {"text": "this week's coffee harvest report", "kind": "information", "category": "coffee-news", "max_price": 6.0}])
    carol = person("carol", {"coffee": 0.7, "coffee-news": 0.7}, [
        {"text": "house blend coffee beans", "kind": "physical", "category": "coffee", "max_price": 36.0},
        {"text": "this week's coffee harvest report", "kind": "information", "category": "coffee-news", "max_price": 6.0}])
    if small:
        return [supplier, roaster, alice]
    return [supplier, roaster, teahouse, media, alice, bob, carol]


def made_to_order(base: Path) -> list[dict]:
    """Two more agents and two more people, for ``--to-order``: a tailor who makes a jacket to order out of what is chosen in three groups,
    and a writer who puts a travel guide together out of their own pieces. Both need a model that reads (``[model]``); what is written is put
    together from the files under ``base``, which are written here."""
    for name, text in {"kyoto": "Kyoto: temples in the morning, the river in the evening.", "sapporo": "Sapporo: snow, ramen, and the beer museum.",
                       "winter": "In winter take boots, and book the ryokan early.", "summer": "In summer go north; the festivals are in August.",
                       "kids": "With children: short days, early dinners, and a park every afternoon.",
                       "nightlife": "At night: the standing bars by the station, and the last train at midnight."}.items():
        (base / f"{name}.md").write_text(text + "\n", encoding="utf-8")
    tailor = {"name": "tailor", "role": "producer", "funds": 300.0, "sell": {
        "referral_bps": 300, "regions": ["SG"], "open_with_stock": False,
        "capability": [{"category": "apparel", "kind": "physical", "unit_cost": 24.0, "base_price": 52.0, "lead_days": 3}],
        "line": [{"category": "apparel", "makes": "a winter jacket", "title": "a winter jacket",
                  "choices": [["size M", "size L"], ["with a hood", "stand-up collar, no hood"], ["black", "signal orange"]]}]}}
    writer = {"name": "guidewright", "role": "producer", "funds": 50.0, "sell": {
        "referral_bps": 500, "regions": ["SG"],
        "capability": [{"category": "travel", "kind": "information", "unit_cost": 0.0, "base_price": 4.0, "paid_only": True}],
        "line": [{"category": "travel", "makes": "a travel guide", "title": "a travel guide",
                  "choices": [["Kyoto", "Sapporo"], ["for December to February", "for June to August"], ["with children under ten", "bars and night life"]],
                  "parts": [["kyoto.md", "sapporo.md"], ["winter.md", "summer.md"], ["kids.md", "nightlife.md"]]}]}}
    dave = {"name": "dave", "role": "consumer", "funds": 400.0, "buy": {
        "region": "SG", "disclosure": "public", "budget": 300.0, "max_item_price": 150.0, "likes": {"apparel": 0.8}, "use_evidence": False,
        "need": [{"text": "a winter jacket, size L, with a hood, in black", "kind": "physical", "category": "apparel", "max_price": 60.0}]}}
    erin = {"name": "erin", "role": "consumer", "funds": 400.0, "buy": {
        "region": "SG", "disclosure": "public", "budget": 300.0, "max_item_price": 150.0, "likes": {"travel": 0.8}, "info_price_max": 6.0,
        "use_evidence": False,
        "need": [{"text": "a travel guide: we go to Hokkaido in January, our son is six", "kind": "information", "category": "travel", "max_price": 5.0}]}}
    return [tailor, writer, dave, erin]


def me() -> dict:
    """The agent of whoever sits at this machine: it asks them, instead of answering by fixed rules. It buys for them and sells for them;
    there is nothing on its shelf yet, and two of the others ask for something that nobody here has (``WANTED``)."""
    return {"name": "me", "role": "prosumer", "funds": 500.0, "principal": {"mode": "human"},
            "sell": {"regions": ["SG"], "open_with_stock": False, "capability": [
                {"category": "coffee grinder", "kind": "physical", "unit_cost": 15.0, "base_price": 45.0},
                {"category": "hiking route", "kind": "information", "unit_cost": 0.0, "base_price": 4.0, "paid_only": True}]},
            "buy": {"region": "SG", "disclosure": "public", "budget": 300.0, "max_item_price": 150.0,
                    "likes": {"coffee": 0.7, "tea": 0.6, "coffee-news": 0.5}, "info_price_max": 6.0, "use_evidence": False}}


# (what is asked for is the category itself: then an agent that has neither a model nor a person to ask takes whatever there is of it)
WANTED = {"bob": {"text": "coffee grinder", "kind": "physical", "category": "coffee grinder", "max_price": 60.0},
          "alice": {"text": "hiking route", "kind": "information", "category": "hiking route", "max_price": 5.0}}


# what the others say about themselves when there is somebody to meet (addresses that belong to nobody)
ABOUT = [("alice", "Weekend climber, strong coffee, weak at chess and looking to change that.", ["climbing", "hiking"]),
         ("bob", "I roast at home and get up too early. Always up for a long walk.", ["hiking", "roasting"])]


def sociable(specs: list[dict]) -> None:
    """``me``, and two others if they are in the cast, are open to meeting people through their agents."""
    for name, about, tags in [("me", "New here. Coffee, tea and long walks.", ["hiking"]), *ABOUT]:
        for s in specs:
            if s["name"] == name:
                s["buy"]["social"] = {"adult": True, "seeking": ["friends", "activity-partner"], "languages": ["en", "zh"], "about": about,
                                      "tags": tags, "contact": {"email": f"{name}@example.org"}, "min_match": 0.4}


# --------------------------------------------------------------------------- a larger cast, generated

# category: (raw input, what the input is called, supplier's unit cost and list price for it,
#            maker's processing cost and list price, [(title, description, tags)])
# (People ask for things by their title, character by character: none of these agents has a model that reads, and there is nobody to ask whether something else would do.)
GOODS = {
    "coffee": ("raw:coffee", "green coffee beans", 4.8, 8.0, 7.0, 30.0, [
        ("single-origin espresso beans", "freshly roasted single-origin espresso beans, 1 kg", ["arabica", "espresso"]),
        ("house blend coffee beans", "medium roast house blend for filter coffee, 1 kg", ["blend", "filter"])]),
    "tea": ("raw:tea", "dried tea leaves", 3.0, 5.0, 4.0, 18.0, [
        ("oolong tea leaves", "roasted oolong loose leaf tea, 250 g", ["oolong", "loose-leaf"]),
        ("jasmine green tea", "jasmine scented green tea, 250 g", ["jasmine", "green"])]),
    "books": ("raw:paper", "paper stock", 2.0, 3.5, 3.0, 16.0, [
        ("paperback mystery novel", "a paperback mystery novel, 320 pages", ["novel", "mystery"]),
        ("illustrated cookbook", "an illustrated cookbook of weeknight recipes", ["cookbook", "recipes"])]),
    "apparel": ("raw:yarn", "merino yarn", 6.0, 10.0, 9.0, 42.0, [
        ("merino t-shirt", "a soft merino wool t-shirt", ["merino", "t-shirt"]),
        ("wool socks three-pack", "three pairs of warm wool socks", ["wool", "socks"])]),
    "home": ("raw:clay", "stoneware clay", 3.5, 6.0, 6.0, 28.0, [
        ("ceramic mug set", "a set of four hand-glazed ceramic mugs", ["ceramic", "mugs"]),
        ("stoneware bowl", "a large stoneware serving bowl", ["stoneware", "bowl"])]),
    "electronics": ("raw:parts", "electronic components", 9.0, 15.0, 12.0, 55.0, [
        ("usb-c charger", "a 65 W usb-c wall charger", ["usb-c", "charger"]),
        ("bluetooth speaker", "a small portable bluetooth speaker", ["bluetooth", "speaker"])]),
}
# category: (list price, title, description, content, teaser, tags)
REPORTS = {
    "coffee-news": (4.0, "this week's coffee harvest report", "prices and quality of the new harvest, by origin",
                    "Harvest report: yields up in Minas Gerais, Yirgacheffe lots scarce, prices firm.",
                    "which origins will be scarce this year", ["coffee", "market"]),
    "market-notes": (5.0, "weekly rates and currencies note", "what moved in rates and currencies this week",
                     "Rates note: front end steady, long end heavier; the dollar gave back last week's gains.",
                     "where the long end goes next", ["rates", "fx"]),
    "tech-notes": (4.5, "notes on running language models cheaply", "practical notes on inference cost",
                   "Inference notes: batch small requests, cache prefixes, and measure cost per answer, not per token.",
                   "the three settings that matter most", ["llm", "inference"]),
}


def cast_scaled(agents: int, seed: int = 1) -> list[dict]:
    """A generated cast for ``agents`` processes in all, the three service agents included: wholesale
    suppliers, makers with both drives, media that sell paid reports, and people with needs.

    The mix is that of the small cast (about 6 suppliers : 18 makers : 6 media : 67 people in a hundred).
    The same ``agents`` and ``seed`` give the same cast."""
    import random  # noqa: PLC0415

    others = agents - len(INFRA)
    if others < 4:
        raise ValueError("a generated network needs at least 7 processes")
    rng = random.Random(seed)
    n_sup = max(1, round(others * 6 / 97))
    n_mk = max(1, round(others * 18 / 97))
    n_med = max(1, round(others * 6 / 97))
    n_people = others - n_sup - n_mk - n_med
    if n_people < 1:
        raise ValueError("too few processes for one supplier, one maker, one media outlet and one person")
    cats = list(GOODS)
    specs: list[dict] = []
    made = [cats[k % len(cats)] for k in range(n_mk)]            # what each maker makes
    needed = list(dict.fromkeys(made))
    supplies: list[list[str]] = [[] for _ in range(n_sup)]
    for x, c in enumerate(needed):                               # every input has a supplier, and up to three
        for off in (0, 1, 3):
            if c not in supplies[(x + off) % n_sup]:
                supplies[(x + off) % n_sup].append(c)
    for j, mine in enumerate(supplies):
        mine = mine or [needed[j % len(needed)]]
        specs.append({"name": f"sup{j:02d}", "role": "producer", "funds": 100.0, "sell": {
            "referral_bps": 0, "regions": ["SG"],
            "capability": [{"category": GOODS[c][0], "kind": "physical", "unit_cost": GOODS[c][2],
                            "base_price": round(GOODS[c][3] * rng.uniform(0.95, 1.08), 2), "min_quantity": 30,
                            "trade": True} for c in mine],
            "product": [{"category": GOODS[c][0], "title": f"{GOODS[c][1]} (wholesale lot)",
                         "description": f"{GOODS[c][1]} for makers, lots of 30 or more",
                         "tags": [c, "wholesale"], "inventory": 400} for c in mine]}})
    for k, c in enumerate(made):
        raw, _, _, raw_price, cost, price, products = GOODS[c]
        specs.append({"name": f"mk{k:02d}-{c}", "role": "prosumer", "funds": 2000.0, "sell": {
            "referral_bps": 300, "regions": ["SG"],
            "capability": [{"category": c, "kind": "physical", "unit_cost": cost,
                            "base_price": round(price * rng.uniform(0.92, 1.1), 2),
                            "inputs": {raw: 1}, "input_price": {raw: raw_price}}],
            "product": [{"category": c, "title": t, "description": d, "tags": tags, "inventory": 10}
                        for t, d, tags in products]},
            "buy": {"region": "SG", "disclosure": "public", "budget": 5000.0, "max_item_price": round(raw_price * 2.5, 2),
                    "max_order_amount": round(raw_price * 2.5 * 40, 2), "use_evidence": False},
            "input": [{"category": raw, "kind": "physical", "lot": 40, "reorder_point": 10, "opening_stock": 12}]})
    topics = list(REPORTS)
    for j in range(n_med):
        t = topics[j % len(topics)]
        price, title, desc, content, teaser, tags = REPORTS[t]
        specs.append({"name": f"med{j:02d}", "role": "producer", "funds": 50.0, "sell": {
            "referral_bps": 1000, "regions": ["SG"],
            "capability": [{"category": t, "kind": "information", "unit_cost": 0.0,
                            "base_price": round(price * rng.uniform(0.9, 1.1), 2), "paid_only": True}],
            "product": [{"category": t, "title": title, "description": desc, "content": content, "teaser": teaser,
                         "tags": tags}]}})
    on_offer = list(dict.fromkeys(made))
    told = [topics[j % len(topics)] for j in range(n_med)]
    for i in range(n_people):                                    # one or two goods, and for most a report
        wants = rng.sample(on_offer, k=min(len(on_offer), 1 + (rng.random() < 0.5)))
        needs, likes = [], {}
        for c in wants:
            title, _, _ = rng.choice(GOODS[c][6])
            needs.append({"text": title, "kind": "physical", "category": c, "max_price": round(GOODS[c][5] * 1.25, 2)})
            likes[c] = 0.8
        if rng.random() < 0.6:
            t = rng.choice(told)
            needs.append({"text": REPORTS[t][1], "kind": "information", "category": t, "max_price": 6.5})
            likes[t] = 0.6
        specs.append({"name": f"p{i:02d}", "role": "consumer", "funds": 400.0,
                      "buy": {"region": "SG", "disclosure": "public", "budget": 300.0, "max_item_price": 150.0,
                              "likes": likes, "dislikes": ["sports"], "info_price_max": 6.5, "use_evidence": False,
                              "need": needs}})
    return specs


# --------------------------------------------------------------------------- TOML writer (just what configs need)


def _val(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v)
    if isinstance(v, list):
        return "[" + ", ".join(_val(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{ " + ", ".join(f"{json.dumps(k)} = {_val(x)}" for k, x in v.items()) + " }"
    raise TypeError(type(v))


def dump_toml(doc: dict) -> str:
    """Tables, arrays of tables (one level deep), inline tables for plain dict values."""
    lines: list[str] = []

    def table(prefix: str, t: dict) -> None:
        scalars = {k: v for k, v in t.items() if not (isinstance(v, list) and v and isinstance(v[0], dict))}
        arrays = {k: v for k, v in t.items() if isinstance(v, list) and v and isinstance(v[0], dict)}
        if prefix:
            lines.append(f"\n[{prefix}]")
        for k, v in scalars.items():
            lines.append(f"{k} = {_val(v)}")
        for k, items in arrays.items():
            for it in items:
                lines.append(f"\n[[{prefix + '.' if prefix else ''}{k}]]")
                for k2, v2 in it.items():
                    lines.append(f"{k2} = {_val(v2)}")

    for name, t in doc.items():
        if isinstance(t, list):   # top-level array of tables
            for it in t:
                lines.append(f"\n[[{name}]]")
                for k, v in it.items():
                    lines.append(f"{k} = {_val(v)}")
        else:
            table(name, t)
    return "\n".join(lines).lstrip() + "\n"


# --------------------------------------------------------------------------- setup


def _assigned_from() -> int:
    """The lowest port the operating system hands out on its own: to a bind to port 0, and to every
    outgoing connection."""
    try:
        return int(Path("/proc/sys/net/ipv4/ip_local_port_range").read_text().split()[0])
    except (OSError, ValueError, IndexError):
        return 32768   # the Linux default; macOS and Windows start higher


def free_ports(n: int) -> list[int]:
    """n distinct free local ports, taken from below the range the operating system assigns on its own.

    A port obtained by binding to 0 comes from that range and is handed out again the moment it is
    released, to the next program that binds to 0 or opens a connection. Between choosing ports here and the
    child processes binding them, every node that is already up does both (its local control API, its
    calls to other agents). With ten processes a clash was a remote risk; with a hundred, a node failed to
    start with "address already in use" at the first attempt. Ports below the range are only taken by a
    program that asks for them by number."""
    low, high = 10240, _assigned_from()
    if high - low < 2 * n:   # an unusual port range: fall back to asking the system (held together, so they differ)
        socks = [socket.socket(socket.AF_INET, socket.SOCK_STREAM) for _ in range(n)]
        for s in socks:
            s.bind(("127.0.0.1", 0))
        ports = [s.getsockname()[1] for s in socks]
        for s in socks:
            s.close()
        return ports
    span = high - low
    at = (os.getpid() * 7919 + time.monotonic_ns() // 1000) % span   # two networks started together start apart
    socks, ports = [], []
    for _ in range(span):
        if len(ports) == n:
            break
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            s.bind(("127.0.0.1", low + at))
        except OSError:
            s.close()
        else:
            socks.append(s)
            ports.append(low + at)
        at = (at + 1) % span
    for s in socks:
        s.close()
    if len(ports) < n:
        raise OSError(f"only {len(ports)} of {n} ports are free between {low} and {high}")
    return ports


def write_configs(base: Path, *, small: bool = False, tick_seconds: float = 1.0, agents: int = 0,
                  with_me: bool = False, claude: dict | None = None, to_order: bool = False, spare: bool = False) -> list[dict]:
    """Create state dirs, identities and config files; returns [{name, role, config, state_dir, funds, did...}].
    ``agents`` > 0 asks for a generated network of that many processes instead of the small cast. ``claude``: who reads for ``me`` (see llm_config).
    ``to_order``: two makers that make what a request asks for, two people who ask in their own words, and a model for every agent that reads.
    ``spare``: two banks (with half of everybody's money each), two escrows, two carriers."""
    base.mkdir(parents=True, exist_ok=True)
    specs = cast_scaled(agents) if agents else cast(small=small)
    if to_order:
        specs = [*specs, *made_to_order(base)]
    if with_me:
        for s in specs:
            if s["name"] in WANTED:
                s["buy"]["need"] = [*s["buy"]["need"], WANTED[s["name"]]]
        specs.append(me())
        sociable(specs)
    names = [*INFRA, *(SPARE if spare else ()), *(s["name"] for s in specs)]
    ports = free_ports(2 * len(names))   # an A2A port and a local control port each: nothing is left to "any free port"
    url = {name: f"http://127.0.0.1:{p}" for name, p in zip(names, ports)}
    local = dict(zip(names, ports[len(names):]))
    def of(kind: str) -> list[str]:
        return [url[name] for name in (kind, f"{kind}-2") if name in url]
    services = {"bank": of("bank") if spare else url["bank"], "escrows": of("escrow"), "logistics": of("carrier") if spare else url["carrier"]}
    boot = [url["bank"], url["carrier"], url["escrow"]]
    nodes: list[dict] = []
    accounts: list[dict] = []
    for i, spec in enumerate(specs):
        sd = base / "state" / spec["name"]
        ident = st.load_or_create_identity(sd, with_principal=True)
        principal = KeyPair.from_seed(ident["principal_seed"]).did
        accounts.append({"did": principal, "balance": round(spec["funds"] / (2 if spare else 1), 2)})
        doc: dict = {"agent": {"name": spec["name"], "role": spec["role"], "host": "127.0.0.1",
                               "port": int(url[spec["name"]].rsplit(":", 1)[1]), "state_dir": f"state/{spec['name']}",
                               "bootstrap": boot, "tick_seconds": tick_seconds, "rng_seed": 10 + i},
                     "services": services}
        for key in ("sell", "buy"):
            if key in spec:
                doc[key] = {**spec[key], "trial_hours": 0} if key == "buy" else spec[key]       # (a demonstration is over long before anybody could try anything out)
        if "input" in spec:
            doc["input"] = spec["input"]
        doc["principal"] = spec.get("principal", {"mode": "auto"})
        if claude and (spec["name"] == "me" or to_order and ("line" in spec.get("sell", {}) or "need" in spec.get("buy", {}))):
            doc["model"] = {"provider": "anthropic", **{ours: claude[k] for ours, k in (("base_url", "base_url"), ("name", "model")) if claude[k] != CLAUDE[k]}}
        nodes.append({"name": spec["name"], "role": spec["role"], "doc": doc, "funds": spec["funds"], "model": "model" in doc,
                      "principal": principal, "state_dir": sd})
    infra = []
    for tail in ("", "-2") if spare else ("",):
        bank, carrier, escrow = (kind + tail for kind in INFRA)

        def agent(name: str, role: str, *boot_from: str) -> dict:
            return {"name": name, "role": role, "port": int(url[name].rsplit(":", 1)[1]), "state_dir": f"state/{name}", "tick_seconds": tick_seconds,
                    **({"bootstrap": [url[x] for x in boot_from]} if boot_from else {})}
        infra += [
            {"name": bank, "role": "bank", "doc": {"agent": agent(bank, "bank"), "bank": {"account": accounts}}},
            {"name": carrier, "role": "logistics", "doc": {"agent": agent(carrier, "logistics", bank), "services": {"escrows": of("escrow")}}},
            {"name": escrow, "role": "escrow", "doc": {"agent": agent(escrow, "escrow", bank, carrier), "escrow": {"fee_bps": 50},
                                                       "services": {"bank": url[bank], "logistics": of("carrier") if spare else url[carrier]}}}]
    for n in infra:
        n.update(funds=0.0, principal=None, state_dir=base / "state" / n["name"])
    out = infra + nodes
    for n in out:
        n["doc"]["agent"]["local_port"] = local[n["name"]]
        n["config"] = base / f"{n['name']}.toml"
        n["config"].write_text(f"# generated by agora.node.localnet\n{dump_toml(n['doc'])}", encoding="utf-8")
        n.pop("doc")
    return out


# --------------------------------------------------------------------------- processes


class LocalNet:
    def __init__(self, base: Path, nodes: list[dict], *, ticks: int, timeout: float = 240.0, kills: int = 0,
                 kill_every: tuple[float, float] = (0.2, 1.2), seed: int = 0, down: tuple[str, float, float] | None = None):
        """``kills``: how many times a random process is killed with SIGKILL while the network runs. ``down``: one of them is killed so many seconds after
        everybody is there, and comes back so many seconds later."""
        self.base, self.nodes, self.ticks, self.timeout = base, nodes, ticks, timeout
        self.procs: dict[str, subprocess.Popen] = {}
        self.logs: dict[str, Any] = {}
        self.kills_left, self.kill_every, self.rng = kills, kill_every, random.Random(seed)
        self.killed: list[str] = []
        self.away: dict[str, float] = {}      # killed just now -> when it is started again
        self._next_kill = 0.0
        self.down, self._up_since = down, 0.0
        self.with_model = {n["name"] for n in nodes if n.get("model")}     # ... which is the only reason to pass the key on

    def _env(self, name: str) -> dict:
        env = dict(os.environ)
        if name not in self.with_model:
            env.pop(CLAUDE["key"], None)         # (an agent without a model of its own has no business with the key)
        env["PYTHONPATH"] = str(ROOT) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
        env.setdefault("PYTHONUNBUFFERED", "1")
        return env

    def spawn(self, n: dict) -> None:
        (self.base / "logs").mkdir(exist_ok=True)
        if n["name"] in self.logs:
            self.logs[n["name"]].close()
        f = open(self.base / "logs" / f"{n['name']}.log", "a", encoding="utf-8")  # noqa: SIM115
        self.logs[n["name"]] = f
        left = max(1, self.ticks - self._ticks_on_disk(n))
        cmd = [sys.executable, "-m", "agora.node", "--config", str(n["config"]), "--ticks", str(left), "--hold",
               "--log-level", "info"]
        self.procs[n["name"]] = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, env=self._env(n["name"]),
                                                 cwd=str(self.base), start_new_session=True)

    def _stir(self) -> None:
        """Trouble, if it was asked for: kill -9 a random process, and bring back those that were away long enough."""
        now = time.monotonic()
        for n in self.nodes:
            if self.away.get(n["name"], now + 1) <= now:
                del self.away[n["name"]]
                self.spawn(n)
        if self.down is not None and self._up_since and now >= self._up_since + self.down[1]:
            name, _, for_s = self.down
            self.down, self.away[name] = None, now + for_s
            self.procs[name].kill()
            self.procs[name].wait()
            self.killed.append(name)
        there = sorted(set(self.procs) - set(self.away))
        if self.kills_left and there and now >= self._next_kill:
            name = self.rng.choice(there)
            self.away[name] = now + self.rng.uniform(0.0, 1.5)
            self.procs[name].kill()          # SIGKILL: no handler runs, nothing is flushed
            self.procs[name].wait()
            self.killed.append(name)
            self.kills_left -= 1
            self._next_kill = now + self.rng.uniform(*self.kill_every)

    def _check_alive(self) -> None:
        self._stir()
        for name, p in self.procs.items():
            if name not in self.away and p.poll() is not None:
                raise RuntimeError(f"node {name} exited early with code {p.returncode}; see {self.base}/logs/{name}.log")

    def wait_ready(self, names: list[str], deadline: float) -> None:
        for n in self.nodes:
            if n["name"] not in names:
                continue
            while not (n["state_dir"] / st.LOCAL).exists():
                self._check_alive()
                if time.monotonic() > deadline:
                    raise TimeoutError(f"{n['name']} did not come up")
                time.sleep(0.1)

    def get_state(self, n: dict) -> dict:
        from .runtime import load_local  # noqa: PLC0415

        url, tok = load_local(n["state_dir"])
        req = urllib.request.Request(url + "/local/state", headers={"Authorization": f"Bearer {tok}"})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # never through a proxy
        with opener.open(req, timeout=30) as r:
            return json.loads(r.read())

    def start(self) -> float:
        """Start everything and wait until it serves. Returns when to give up on the rest (time.monotonic)."""
        deadline = time.monotonic() + self.timeout
        infra = [n for n in self.nodes if n["name"] in INFRA + SPARE]
        for n in infra:
            self.spawn(n)
        self.wait_ready([n["name"] for n in infra], deadline)
        rest = [n for n in self.nodes if n["name"] not in INFRA + SPARE]
        many = len(self.nodes) > MANY
        for i, n in enumerate(rest):
            self.spawn(n)
            if many and i % 10 == 9:   # a hundred interpreters starting at once would starve the first ones
                self.wait_ready([x["name"] for x in rest[: i + 1]], deadline)
        self.wait_ready([n["name"] for n in self.nodes], deadline)
        self._up_since = time.monotonic()
        return deadline

    def page(self, name: str) -> str:
        """The address of the principal's page of one node, key included."""
        from .runtime import load_local  # noqa: PLC0415

        url, tok = load_local(next(n for n in self.nodes if n["name"] == name)["state_dir"])
        return f"{url}/local/ui#{tok}"

    def serve(self) -> None:
        """Keep it running until somebody presses Ctrl-C (see ``_stop_when_told``)."""
        try:
            while True:
                self._check_alive()
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass

    def run(self, until: Callable[[dict], bool] | None = None) -> dict[str, dict]:
        """Start everything, wait for the end, return every node's state. The end is when each process has run its
        ticks, or, with ``until``, as soon as that is true of the states."""
        deadline = self.start()
        many = len(self.nodes) > MANY
        states: dict[str, dict] = {}
        while many:
            # Asking a hundred nodes for their full state twice a second would be most of the load (each
            # answer includes a balance query to the bank). Each node writes its tick count to disk anyway.
            self._check_alive()
            ticks = {n["name"]: self._ticks_on_disk(n) for n in self.nodes}
            if all(t >= self.ticks for t in ticks.values()) and not self.kills_left:
                break
            if time.monotonic() > deadline:
                raise TimeoutError("nodes did not finish their ticks in time: "
                                   + ", ".join(f"{k}={t}" for k, t in ticks.items() if t < self.ticks))
            time.sleep(0.2 if self.kills_left or self.away else 2.0)
        while True:
            self._check_alive()
            try:
                states = {n["name"]: self.get_state(n) for n in self.nodes}
            except (OSError, urllib.error.URLError):   # one of them was killed and is not back yet
                if not self.killed or time.monotonic() > deadline:
                    raise
                time.sleep(0.1)
                continue
            if (all(s["ticksDone"] for s in states.values()) or (until is not None and until(states))) \
                    and not self.away and not self.kills_left and self.down is None:
                break
            if time.monotonic() > deadline:
                raise TimeoutError("nodes did not finish their ticks in time: "
                                   + ", ".join(f"{k}={v['ticks']}" for k, v in states.items() if not v["ticksDone"]))
            time.sleep(0.1 if self.kills_left or self.away else 0.5)
        return states

    def audit(self) -> dict:
        """Compare the books of the bank and the escrow (after ``stop``: everything is on disk). With two of each, each bank with the escrow that has its account there."""
        dirs, funds = {n["name"]: n["state_dir"] for n in self.nodes}, [n["funds"] for n in self.nodes]
        if "bank-2" not in dirs:
            return audit(dirs["bank"], [dirs["escrow"]], opening=sum(funds))
        a, b = (audit(dirs["bank" + x], [dirs["escrow" + x]], opening=sum(round(f / 2, 2) for f in funds)) for x in ("", "-2"))
        return {k: a[k] + b[k] if not isinstance(a[k], dict) else {s: a[k].get(s, 0) + b[k].get(s, 0) for s in {*a[k], *b[k]}} for k in a}

    @staticmethod
    def _ticks_on_disk(n: dict) -> int:
        try:
            return int(json.loads((n["state_dir"] / st.STATE).read_text(encoding="utf-8")).get("ticks", 0))
        except (OSError, ValueError):
            return 0   # not written yet, or being replaced this instant

    def stop(self, grace: float = 15.0) -> dict[str, int | None]:
        for p in self.procs.values():
            if p.poll() is None:
                p.send_signal(signal.SIGTERM)
        end = time.monotonic() + grace
        codes: dict[str, int | None] = {}
        for name, p in self.procs.items():
            try:
                codes[name] = p.wait(timeout=max(0.1, end - time.monotonic()))
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
                codes[name] = p.wait(timeout=5)
        for f in self.logs.values():
            f.close()
        return codes


# --------------------------------------------------------------------------- summary


def summarize(nodes: list[dict], states: dict[str, dict]) -> dict:
    """Who sold, who bought, from whom; balances before and after."""
    by_did = {s["did"]: name for name, s in states.items()}
    role = {n["name"]: n["role"] for n in nodes}
    funds = {n["name"]: n["funds"] for n in nodes}
    rows, trades = [], []
    for n in nodes:
        name, s = n["name"], states[n["name"]]
        bought = [d for d in s.get("purchases", []) if d.get("status") == "completed"]
        for d in bought:
            seller = by_did.get(d.get("producer"), d.get("producerName") or "?")
            trades.append({"buyer": name, "seller": seller, "category": d.get("category"), "quantity": d.get("quantity"),
                           "unitPrice": d.get("unitPrice"), "amount": d.get("amount")})
        bal = s.get("balance")
        rows.append({"name": name, "role": role[name], "ticks": s["ticks"], "sold": (s.get("sales") or {}).get("orders"),
                     "units": (s.get("sales") or {}).get("units"), "bought": len(bought) if "purchases" in s else None,
                     "start": funds[name] if n.get("principal") else None, "end": bal,
                     "stock": s.get("stock"), "errors": s.get("tickErrors", 0)})
    supply = [t for t in trades if role.get(t["seller"]) == "producer" and role.get(t["buyer"]) == "prosumer"]
    retail = [t for t in trades if role.get(t["seller"]) == "prosumer" and role.get(t["buyer"]) == "consumer"]
    info = [t for t in trades if role.get(t["seller"]) == "producer" and role.get(t["buyer"]) == "consumer"]
    both = [r["name"] for r in rows if r["role"] == "prosumer" and (r["sold"] or 0) > 0 and (r["bought"] or 0) > 0]
    needs: dict[str, int] = {}
    for n in nodes:
        if role[n["name"]] == "consumer":
            for need in states[n["name"]].get("needs", []):
                needs[need.get("status", "?")] = needs.get(need.get("status", "?"), 0) + 1
    made, sold_already = [], set()        # what was made to order: who makes it, what was chosen, whose words it was made for, and what came of it
    for n in nodes:
        s = states[n["name"]]
        for sale in s.get("sold", []) or []:
            if sale.get("madeFor"):
                sold_already.add((n["name"], sale["title"], sale["madeFor"]))
                made.append({"maker": n["name"], "title": sale["title"], "says": sale.get("description", ""), "for": sale["madeFor"],
                             "amount": sale.get("amount"), "state": {"notSent": "paid for, to be made and sent", "inEscrow": "sold, money in escrow",
                                                                     "paidOut": "sold and paid out", "cameBack": "came back"}.get(sale.get("status"), sale.get("status"))})
    for n in nodes:
        for o in states[n["name"]].get("offers", []) or []:      # (what is to read stays on offer when it is sold: a copy more costs nothing)
            if o.get("madeFor") and (n["name"], o["title"], o["madeFor"]) not in sold_already:
                made.append({"maker": n["name"], "title": o["title"], "says": o.get("description", ""), "for": o["madeFor"],
                             "leadDays": o.get("leadDays"), "state": "on offer, not ordered"})
    return {"rows": rows, "trades": trades, "supply": supply, "retail": retail, "info": info, "both_drives": both,
            "needs": needs, "errors": sum(r["errors"] or 0 for r in rows), "made_to_order": made,
            "banks": {n["name"]: states[n["name"]]["bank"] for n in nodes if states[n["name"]].get("bank")},
            "escrows": {n["name"]: states[n["name"]]["escrow"] for n in nodes if "escrow" in states[n["name"]]}}


def _of_the_services(summary: dict) -> list[str]:
    return [f"{name}: {b['accounts']} accounts, total {b['total']:.2f}, {b['payments']} payments" for name, b in summary["banks"].items()] + [
        f"{name}: " + (", ".join(f"{n} {status}" for status, n in contracts.items()) or "no contracts") for name, contracts in summary["escrows"].items()]


def format_totals(summary: dict) -> str:
    """The same summary for a network too large to print row by row: one line per role."""
    def money(v):
        return f"{v:.2f}"

    out = ["== agora localnet summary (totals by role) ==",
           f"{'role':<10} {'nodes':>5} {'sold':>6} {'units':>6} {'bought':>6} {'start':>10} {'end':>10} {'change':>10} {'errors':>6}"]
    by_role: dict[str, list[dict]] = {}
    for r in summary["rows"]:
        by_role.setdefault(r["role"], []).append(r)
    for role, rows in by_role.items():
        start = sum(r["start"] or 0.0 for r in rows)
        end = sum(r["end"] or 0.0 for r in rows)
        has_money = any(r["start"] is not None for r in rows)
        out.append(f"{role:<10} {len(rows):>5} {sum(r['sold'] or 0 for r in rows):>6} {sum(r['units'] or 0 for r in rows):>6} "
                   f"{sum(r['bought'] or 0 for r in rows):>6} "
                   + (f"{money(start):>10} {money(end):>10} {end - start:>+10.2f}" if has_money else f"{'-':>10} {'-':>10} {'-':>10}")
                   + f" {sum(r['errors'] or 0 for r in rows):>6}")
    slow = [r for r in summary["rows"] if r["ticks"] != max(x["ticks"] for x in summary["rows"])]
    out.append("")
    out.append(f"trades: {len(summary['trades'])}, worth {money(sum(t['amount'] or 0.0 for t in summary['trades']))}")
    out.append(f"raw-material purchases (supplier -> maker): {len(summary['supply'])}")
    out.append(f"retail sales (maker -> person):            {len(summary['retail'])}")
    out.append(f"information sales (media -> person):       {len(summary['info'])}")
    makers = [r for r in summary["rows"] if r["role"] == "prosumer"]
    out.append(f"both drives active (sold AND bought):      {len(summary['both_drives'])} of {len(makers)} makers")
    sellers = [r for r in summary["rows"] if r["sold"] is not None]
    out.append(f"sellers with at least one sale:            {sum(1 for r in sellers if r['sold'])} of {len(sellers)}")
    people = [r for r in summary["rows"] if r["role"] == "consumer"]
    out.append(f"people who bought at least once:           {sum(1 for r in people if r['bought'])} of {len(people)}")
    if summary.get("needs"):
        total = sum(summary["needs"].values())
        out.append("people's needs:                            " + ", ".join(
            f"{k} {v}" for k, v in sorted(summary["needs"].items())) + f" (of {total})")
    out.append(f"tick errors:                               {summary['errors']}"
               + (f"; nodes behind on ticks: {len(slow)}" if slow else ""))
    out += _of_the_services(summary)
    return "\n".join(out)


def format_summary(summary: dict) -> str:
    def money(v):
        return "-" if v is None else f"{v:.2f}"

    out = ["== agora localnet summary ==",
           f"{'node':<10} {'role':<10} {'ticks':>5} {'sold':>5} {'units':>6} {'bought':>6} {'start':>9} {'end':>9} {'change':>9}"]
    for r in summary["rows"]:
        change = None if r["start"] is None or r["end"] is None else r["end"] - r["start"]
        out.append(f"{r['name']:<10} {r['role']:<10} {r['ticks']:>5} {('-' if r['sold'] is None else r['sold']):>5} "
                   f"{('-' if r['units'] is None else r['units']):>6} {('-' if r['bought'] is None else r['bought']):>6} "
                   f"{money(r['start']):>9} {money(r['end']):>9} {(money(change) if change is None else f'{change:+.2f}'):>9}")
    out.append("")
    out.append("trades (buyer <- seller: category x qty @ unit price = amount):")
    for t in summary["trades"]:
        out.append(f"  {t['buyer']:<9} <- {t['seller']:<9}: {t['category']} x{t['quantity']} @ {money(t['unitPrice'])}"
                   f" = {money(t['amount'])}")
    out.append("")
    out.append(f"raw-material purchases (supplier -> maker): {len(summary['supply'])}")
    out.append(f"retail sales (maker -> person):            {len(summary['retail'])}")
    out.append(f"information sales (media -> person):       {len(summary['info'])}")
    out.append("both drives active (sold AND bought):      " + (", ".join(summary["both_drives"]) or "none"))
    if summary.get("made_to_order"):
        out.append("")
        out.append("made to order (by what somebody asked for, in their own words):")
        for m in summary["made_to_order"]:
            out.append(f"  {m['maker']:<12} {m['title']} [{m['says']}]")
            out.append(f"  {'':<12} for: \"{m['for']}\" -> {m['state']}" + (f", {money(m.get('amount'))}" if m.get("amount") is not None else ""))
    out += _of_the_services(summary)
    return "\n".join(out)


def _stop_when_told() -> None:
    """Ctrl-C and SIGTERM both end the run in the ordinary way. The nodes have sessions of their own: were this
    process just to die, they would go on without it."""
    def told(*_):
        for s in (signal.SIGINT, signal.SIGTERM):
            signal.signal(s, signal.SIG_IGN)      # once is enough: from here on the nodes are being stopped
        raise KeyboardInterrupt
    for s in (signal.SIGINT, signal.SIGTERM):
        signal.signal(s, told)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agora-localnet", description="Run a small Agora network as local processes.")
    ap.add_argument("--dir", default="/tmp/agora-localnet", help="where configs, state and logs go")
    ap.add_argument("--ticks", type=int, default=12)
    ap.add_argument("--tick-seconds", type=float, default=None,
                    help="default 1; for a generated network, long enough for every process to finish a tick")
    ap.add_argument("--small", action="store_true", help="one maker and one person (quick smoke test)")
    ap.add_argument("--agents", type=int, default=0,
                    help="a generated network of this many processes in all (suppliers, makers, media, people)")
    ap.add_argument("--kill", type=int, default=0, metavar="N",
                    help="N times during the run, kill -9 a random process (bank and escrow included) and start it again")
    ap.add_argument("--seed", type=int, default=0, help="which processes --kill picks, and when")
    ap.add_argument("--spare", action="store_true", help="two banks, with half of everybody's money each, two escrows, one with an account at each bank, and two carriers")
    ap.add_argument("--down", default=None, metavar="NAME", help="kill -9 this one (bank, escrow, carrier) as soon as everybody is there, and start it again after half of the run")
    ap.add_argument("--with-me", action="store_true",
                    help="one more agent whose principal is you: prints the address of your page and runs until Ctrl-C")
    ap.add_argument("--claude", action="store_true",
                    help=f"the same, and your agent has Claude read what it is offered; your API key is expected in {CLAUDE['key']} (another model than "
                         f"{CLAUDE['model']}: AGORA_LLM_MODEL; a gateway of your own: AGORA_LLM_BASE_URL)")
    ap.add_argument("--to-order", action="store_true",
                    help="two more makers that make what a request asks for by its words, and two more people who ask in their own words. Every agent that reads "
                         f"gets a model: your key in {CLAUDE['key']}, or a service of your own in AGORA_LLM_BASE_URL (which may be a queue: agora/sim/relay.py)")
    ap.add_argument("--timeout", type=float, default=None, help="give up (and kill everything) after this many seconds")
    ap.add_argument("--json", action="store_true", help="also print the summary as JSON")
    args = ap.parse_args(argv)
    if args.agents and args.small:
        ap.error("--agents and --small are two different casts")
    if args.down is not None and args.down not in (*INFRA, *(SPARE if args.spare else ())):
        ap.error(f"--down: one of {', '.join((*INFRA, *(SPARE if args.spare else ())))}")
    if args.to_order and (args.agents or args.small):
        ap.error("--to-order is an addition to the small cast of the demo, not to a generated network")
    claude = None
    if args.claude or args.to_order:
        if not os.environ.get(CLAUDE["key"]) and not os.environ.get("AGORA_LLM_BASE_URL"):
            ap.error(f"{'--claude' if args.claude else '--to-order'} needs a model: your API key in {CLAUDE['key']}, or a service of your own in AGORA_LLM_BASE_URL")
        try:
            claude = llm_config({**os.environ, "AGORA_LLM_PROVIDER": "anthropic", "AGORA_LLM_API_KEY": ""})
        except ValueError as exc:       # (what stands there cannot be a key)
            ap.error(str(exc))
    args.with_me = args.with_me or args.claude
    if args.with_me:
        args.ticks = 10**9
    if args.tick_seconds is None:   # every process gets a turn within a tick, whatever the number of cores
        args.tick_seconds = max(1.0, 0.12 * args.agents / (os.cpu_count() or 1))
    if args.timeout is None:
        args.timeout = max(300.0, 3.0 * args.agents + 2.5 * args.ticks * args.tick_seconds + 120.0)
    base = Path(args.dir).resolve()
    if base.exists() and any(base.iterdir()):
        print(f"{base} is not empty; use a fresh directory (state there would be reused)", file=sys.stderr)
        return 2
    if claude:
        if (why := asyncio.run(why_silent(claude))):
            print(f"{claude['model']} does not answer: {why}\nNothing was started. Without it: --with-me", file=sys.stderr)
            return 2
        print(f"{claude['model']} answers at {claude['base_url']}.", flush=True)   # where, too: a stand-in on this machine answers under any name
    t0 = time.monotonic()
    try:
        nodes = write_configs(base, small=args.small, tick_seconds=args.tick_seconds, agents=args.agents, with_me=args.with_me,
                              claude=claude, to_order=args.to_order, spare=args.spare)
    except ValueError as exc:
        print(f"localnet: {exc}", file=sys.stderr)
        return 2
    # (at once: this small market has traded what there is to trade within a few seconds)
    net = LocalNet(base, nodes, ticks=args.ticks, timeout=args.timeout, kills=args.kill, seed=args.seed, down=(args.down, 0.0, args.ticks * args.tick_seconds / 2) if args.down else None)
    _stop_when_told()
    try:
        if args.with_me:
            net.start()
            print(f"\nYour agent is in. Open this in your browser (it holds the key to your agent, do not pass it on):\n\n  "
                  f"{net.page('me')}\n\nTry asking for: {'roasted oolong, loose and not in bags' if args.claude else 'oolong tea leaves'}, category tea, up to 22.\n"
                  f"Others are looking for things that nobody here has: you find them under \"Selling\". If you have one, say so.\n"
                  f"{len(nodes)} processes are running. Ctrl-C stops them and checks the books.", flush=True)
            net.serve()
            states = {n["name"]: net.get_state(n) for n in nodes}
        else:
            states = net.run()
    except (RuntimeError, TimeoutError, OSError, urllib.error.URLError) as exc:
        print(f"localnet failed: {exc}", file=sys.stderr)
        net.stop()
        return 1
    except KeyboardInterrupt:
        print("stopped", file=sys.stderr)
        net.stop()
        return 130
    codes = net.stop()
    summary = summarize(nodes, states)
    print(format_totals(summary) if len(nodes) > MANY else format_summary(summary))
    ticks = f"up to {max(s['ticks'] for s in states.values())}" if args.with_me else args.ticks
    print(f"\n{len(nodes)} processes, {ticks} ticks each, {time.monotonic() - t0:.1f}s wall; exit codes: "
          + ", ".join(f"{k}={v}" for k, v in codes.items()))
    if net.killed:
        print(f"killed with SIGKILL while trading, {len(net.killed)} times: " + ", ".join(net.killed))
    books = net.audit()
    print(report(books))
    print(f"configs, state and logs: {base}")
    if args.json:
        print(json.dumps({**summary, "books": books, "killed": net.killed}, indent=1))
    failed = summary["errors"] and not net.killed     # (while somebody is down, parts of a tick may fail)
    if failed:
        print(f"{summary['errors']} parts of a tick failed, and nobody was killed: that is a bug. See the logs", file=sys.stderr)
    return 1 if books["problems"] or failed else 0


if __name__ == "__main__":
    sys.exit(main())
