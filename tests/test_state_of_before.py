"""A state directory that the version before has written is opened by this one, and nothing is missing.

``data/state-v0.4.tar.gz`` is a local network of v0.4 (commit ec23faa) that was killed, all ten processes at once, in the middle of its first trades: some of what happened is in
snapshots, some only in the logs. ``expected.json`` in it says what v0.4 itself found there when it was started again (``python tests/test_state_of_before.py DIR`` with that code).
None of the first eight verifications had tried this, and the ninth found that a change of one field had made every such directory unreadable."""

import asyncio
import json
import logging
import sys
import tarfile
from pathlib import Path

import httpx

from agora import clock
from agora.agents.base import Peer
from agora.node import audit
from agora.node import store as st
from agora.node.config import load_config
from agora.node.runtime import Node, Services, buy_face, sell_face

DATA = Path(__file__).parent / "data" / "state-v0.4.tar.gz"


def of(node: Node) -> dict:
    """What an agent has and owes."""
    a, b, s = node.agent, buy_face(node.agent), sell_face(node.agent)
    out = {}
    if b is not None:
        out.update(needs=sorted([n.text, n.category, n.status] for n in b.profile.needs), open_orders=sorted(b.open_orders), bought=sorted(b.memory.bought), limits=sorted(n.max_price for n in b.profile.needs if n.purpose == "use"))
    if s is not None:
        out.update(stock={k: v for k, v in sorted(s.stock.items()) if v}, shelf=sorted([x.title, x.inventory, x.list_price, x.cost] for x in s.listings.values()), orders=sorted(s._orders), unsettled=sorted(s.unsettled),
                   offers=sorted(p["offerId"] for _, p in s.active_offer_tokens()))
    if hasattr(a, "balances"):
        out.update(money=round(sum(a.balances.values()), 2), balances={k: round(v, 2) for k, v in sorted(a.balances.items())})
    if hasattr(a, "contracts"):
        out.update(contracts=sorted([k, c["status"], bool(c.get("funded_at")), bool(c.get("delivered_at"))] for k, c in a.contracts.items()))
    if hasattr(a, "shipped"):
        out.update(parcels=sorted(a.shipped))
    return out


async def open_all(base: Path) -> dict:
    where = {p.parent.name: json.loads(p.read_text()) for p in base.glob("state/*/local.json")}

    def peer(name, role):
        return Peer(where[name]["did"], where[name]["a2a"], where[name]["a2a"] + "/a2a", [role], name)
    services, found = Services(bank=peer("bank", "bank"), escrows=[peer("escrow", "escrow")], logistics=peer("carrier", "logistics")), {}
    for path in sorted(base.glob("*.toml")):
        cfg = load_config(path)
        n = Node(cfg, http=httpx.AsyncClient())
        who = st.load_or_create_identity(n.state_dir, with_principal=cfg.has_principal, seed=cfg.seed, principal_seed=cfg.principal_seed)
        fresh = n.open(who, services)[0]
        assert not fresh, cfg.name
        found[cfg.name] = of(n)
        await n.close()
    return found


def test_what_v04_wrote_down_is_all_there(tmp_path):
    async def scenario():
        with tarfile.open(DATA) as t:
            t.extractall(tmp_path, filter="data")
        base = tmp_path / "net04"
        expected = json.loads((base / "expected.json").read_text())
        clock.set_clock(clock.VirtualClock(expected["at"]))
        try:
            first = await open_all(base)
            assert first == expected["found"]
            assert sum(len(x.get("open_orders", ())) + len(x.get("unsettled", ())) for x in first.values()) > 0 and first["bank"]["money"] > 5000          # (it is in the middle of things)
            assert await open_all(base) == first                               # ... and so it is when this version has written it down
        finally:
            clock.set_clock(clock.Clock())
        assert audit.main([str(base / "state" / "bank"), str(base / "state" / "escrow")]) in (0, None)
    asyncio.run(scenario())


if __name__ == "__main__":        # to be run with the code of the version that wrote it
    logging.disable(logging.CRITICAL)
    at = json.loads((Path(sys.argv[1]) / "at.json").read_text())
    clock.set_clock(clock.VirtualClock(at))
    (Path(sys.argv[1]) / "expected.json").write_text(json.dumps({"at": at, "found": asyncio.run(open_all(Path(sys.argv[1])))}, indent=1))
