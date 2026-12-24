"""Who sends something back can say why (v0.7): it is not what the offer said, or it is, and they do not want it after all.

Until then every return counted against its seller. In a week of the market in which most agents cannot read, eight of ten honest makers were labelled a scam risk, because
agents had bought the wrong thing from them and sent it back; and of the things that Opus 5.6 chose in two weeks, fifty were stopped for that reason and no other."""

import asyncio
import json

import pytest
from test_hardening import cand, shop_of
from test_open_network import human
from test_prosumer import Owner, run
from test_verified_v04c import page_of, tell

from agora import clock
from agora.agents.consumer import Reaction
from agora.agents.infra import LabelerAgent
from agora.crypto import KeyPair, jws_decode_unverified
from agora.node.page import buyers_view
from agora.protocol.records import NOT_AS_DESCRIBED, NOT_WANTED, make_record, make_settlement, not_wanted, verify_record, verify_settlement
from agora.protocol.schema import ProtocolError
from agora.skills.market import track_record


class Fussy(Owner):
    """Sends back what they do not like, and says why (or not)."""

    def __init__(self, name, why):
        super().__init__(name, ["coffee"])
        self.why = why

    def inspect(self, offer):
        return False, 2

    def why_back(self, offer):
        return self.why


@pytest.mark.parametrize("why", [NOT_WANTED, NOT_AS_DESCRIBED, None, "the moon"])
def test_what_is_as_described_and_not_wanted_is_no_fault_of_its_seller(why):
    async def scenario(w):
        shop, alice, bob = shop_of(w), w.person("alice", ["coffee"]), w.person("bob", ["coffee"])
        alice.principal = Fussy("alice", why)
        await w.up()
        need = alice.profile.add_need(text="coffee", kind="physical", category="coffee", max_price=40.0)
        await shop.ingest([await alice.share_card()])
        tok = await shop.produce("coffee")
        paid = w.bank.balances[alice.principal_did]
        done = await alice.buy(cand(tok), reservation=40, need=need)
        assert done["status"] == "refunded" and w.bank.balances[alice.principal_did] == paid        # the money is back, whatever they say
        st = verify_settlement(done["settlement"])
        said = why if why in (NOT_WANTED, NOT_AS_DESCRIBED) else None
        assert st["reason"] == "returned" and st.get("said") == said and not_wanted(st) is (why == NOT_WANTED)
        ours = why == NOT_WANTED
        assert w.escrow.books[shop.did]["refunds"] == 1 and w.escrow.books[shop.did]["notWanted"] == ours
        # by her own store (the settlement), and by that of somebody who has only the escrow's record
        await bob.skills.call(bob, "trust", items=[cand(tok)])
        assert bob.store.settlements == {}
        for who in (alice, bob):
            s = who.store.merchant_stats(shop.did)
            assert (s["refunds"], s["unwanted"], s["settled"], s["refund_rate"]) == (1, 1, 0, 0.0) if ours else (1, 0, 1, 1.0)
            assert (track_record(s) == track_record({"sales": 0, "buyers": 0, "refunds": 0, "complaints": 0})) is ours
            assert (who.trust_view(shop.did)["refunds"], who.trust_view(shop.did)["notWanted"]) == ((0, 1) if ours else (1, 0))
        # her own agent holds nothing against the seller, and writes no bad review of a thing that was what it said; it does not buy the same thing again for now
        assert (alice.memory.trust(shop.did) == 0.5) is ours and (alice.store.reviews == {}) is ours
        assert alice.done_with(jws_decode_unverified(tok)[1], need) and need.status == "open"
        await shop.follow_up_orders()
        assert shop.listings[shop.sku_of_offer[done["offerId"]]].inventory == 20                      # and the shop has it back on its shelf
    run(scenario)


def test_what_they_picked_themselves_and_did_not_want_after_all_does_not_shut_the_seller_out():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        for why, out in ((NOT_WANTED, False), (NOT_AS_DESCRIBED, True)):
            alice.principal = Fussy("alice", why)
            report: dict = {"purchases": [], "needs_satisfied": [], "forwards": 0, "shown": []}
            acts = await alice._take_reaction(cand(await shop.produce("coffee")), Reaction({"click"}, wants_buy=True, reservation=40.0), report, need_id=None)
            assert report["purchases"][0]["status"] == "refunded" and "return" in acts and ("report" in acts) is out and (shop.did in alice.blocked) is out
    run(scenario)


def test_a_labeler_warns_of_who_sells_what_is_not_as_described_and_friends_cannot_hide_it():
    async def scenario(w):
        lab = LabelerAgent("lab", port=next(w.port), min_refunds=2, refund_rate=0.3, trusted_escrows=w.trusted, **w.kw)
        w.agents.append(lab)
        good, bad = shop_of(w, "good", inventory=60), shop_of(w, "bad", inventory=60)
        ann, bea = w.person("ann", ["coffee"], funds=9000.0), w.person("bea", ["coffee"], funds=9000.0)
        ann.principal, bea.principal = Fussy("ann", NOT_WANTED), Fussy("bea", NOT_AS_DESCRIBED)
        await w.up()
        a, b = await good.produce("coffee"), await bad.produce("coffee")
        for _ in range(6):                         # six wrong choices of buyers at the one; and six friends of the other, who order and send back at no cost
            for tok in (a, b):
                assert (await ann.buy(cand(tok), reservation=40))["notWanted"] is True
        for _ in range(2):
            assert "notWanted" not in await bea.buy(cand(b), reservation=40)
        labels = [jws_decode_unverified(t)[1] for t in await lab.analyze()]
        assert [(x["subject"], x["label"], x["severity"]) for x in labels] == [(bad.did, "scam-risk", 1.0)]
        assert len(labels[0]["evidence"]) == 2     # the two, and not the six
        # the same by the escrow's record alone, where it is a matter of complaints
        w.escrow.books[good.did] |= {"sales": 4, "buyers": {f"b{i}": None for i in range(4)}, "complaints": {"b1": None, "b2": None}}
        clock.get_clock().advance(60)
        (again,) = await lab.analyze()
        assert jws_decode_unverified(again)[1]["severity"] == 0.8           # two complaints among four buyers: the six do not water it down
    run(scenario)


def test_the_last_word_counts_until_the_money_is_back_and_the_carrier_alone_settles_by_it():
    async def scenario(w):
        back = {"here": False}
        w.carrier.confirm_return = lambda co: back["here"]
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        contract, noted = w.escrow.contracts[eid], []
        w.escrow.note = lambda what, entry: noted.append(entry)
        await mei.judge(eid, False, why=NOT_AS_DESCRIBED)
        assert contract["said"] == NOT_AS_DESCRIBED and contract["status"] == "funded"
        await mei.judge(eid, False, why=NOT_WANTED)                          # (the wrong button)
        assert contract["said"] == NOT_WANTED
        n = len(noted)
        for reason in (NOT_WANTED, "because", 7, None):                    # said already, or nothing that can be said: nothing is written down
            await tell(mei, w.escrow, "agora.escrow.dispute", escrowId=eid, reason=reason)
        assert len(noted) == n and contract["said"] == NOT_WANTED
        assert (await tell(shop, w.escrow, "agora.escrow.dispute", escrowId=eid, reason=NOT_AS_DESCRIBED))["type"] == "agora.error"      # nobody speaks for her
        back["here"] = True
        await w.carrier.upkeep()                                            # her node is off: the carrier says that the parcel is here
        assert contract["status"] == "refunded" and not_wanted(verify_settlement(contract["settlement"]))
        assert w.escrow.books[shop.did]["notWanted"] == 1
        clock.get_clock().advance(3600)
        ((_, done),) = await mei.settle_waiting(eid)                        # ... and she finds it settled
        assert done["status"] == "refunded" and done["notWanted"] is True and mei.memory.trust(shop.did) == 0.5 and mei.store.reviews == {}
    run(scenario)


def test_records_of_before_are_read_as_before_and_nonsense_is_turned_away():
    escrow = KeyPair.from_seed("escrow")
    row = {"sales": 5, "buyers": 4, "refunds": 3, "complaints": 0, "gmv": 99.0}
    assert verify_record(make_record(escrow, {"m": row}))["sellers"]["m"] == row                                    # (an escrow of v0.6)
    assert verify_record(make_record(escrow, {"m": {**row, "notWanted": 3}}))
    for bad in (4, -1, 1.5, "1", None):
        with pytest.raises(ProtocolError):
            verify_record(make_record(escrow, {"m": {**row, "notWanted": bad}}))

    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        alice.principal = Fussy("alice", None)
        await w.up()
        done = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        co = verify_settlement(done["settlement"])["checkout"]

        def settled(said):
            return make_settlement(w.escrow.key, escrow_id="e1", checkout_token=co, status="refunded", reason="returned", splits=[], fee=0.0, said=said)
        assert not_wanted(verify_settlement(settled("something a later version says"))) is False      # (it is read all the same)
        for bad in (["x"], "x" * 41, 7):
            with pytest.raises(ProtocolError):
                verify_settlement(settled(bad))
    run(scenario)


def test_a_person_says_it_on_the_page_and_a_node_that_goes_off_in_between_does_not_forget_it():
    async def scenario(w):
        w.carrier.confirm_return = lambda co: False
        shop, mei = shop_of(w), human(w, "mei")
        log = []
        mei.note = lambda what, entry: log.append((what, json.loads(json.dumps(entry))))
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        page = page_of(mei)
        with pytest.raises(Exception, match="not-as-described or not-wanted"):
            await page.judge({"escrowId": eid, "ok": False, "why": "do not like the box"})
        assert (await page.judge({"escrowId": eid, "ok": False, "why": "not-wanted"}))["status"] == "returning"
        assert mei.open_orders[eid]["verdict"] == [False, 1, NOT_WANTED] and [e["set"]["verdict"] for k, e in log if "verdict" in e.get("set", {})] == [[False, 1, NOT_WANTED]]
        assert buyers_view(mei, type("N", (), {"library": staticmethod(lambda n: [])}))["goingBack"][0]["escrowId"] == eid
        before = mei.memory.trust(shop.did)
        mei.order_ended(mei.open_orders[eid], "refunded")                   # what the log of a crash is read as
        assert mei.memory.trust(shop.did) == before
    run(scenario)


def test_in_a_market_where_most_cannot_read_honest_makers_keep_their_name(tmp_path):
    """Two days of it are enough to see: with nobody saying why, the makers from whom the wrong things were bought are held to be cheats."""
    from agora.sim.run import run_world  # noqa: PLC0415
    from agora.sim.world import SimConfig  # noqa: PLC0415

    def week(say_why):
        rep = asyncio.run(run_world(SimConfig(seed=27, words=True, rounds=9, say_why=say_why), tmp_path / str(say_why), verbose=False))
        makers = [m for m in rep["merchants"] if m["honest"] and m["role"] == "maker"]
        assert rep["totals"]["money_conserved"]
        return sum(m["refunds"] for m in makers), sum(m["as_described_and_not_wanted"] for m in makers), sum("scam-risk" in str(m["labels"]) for m in makers)
    back, unwanted, warned = week(1.0)
    assert back >= unwanted > 5 and warned == 0
    back, unwanted, warned = week(0.0)
    assert back > 5 and unwanted == 0 and warned >= 2
