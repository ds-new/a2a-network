"""v0.5: two agents tell each other what they have, and hand over what the other lacks, in few bytes.

  * a sieve says what is known in little more than a byte each, and what it hides by mistake once comes with the next exchange;
  * a pack is a quarter of what is in it, comes out the same to the letter, and cannot be made to grow without end;
  * a topic on which more is said than one agent can keep is shared: each takes some sellers, all together have them all;
  * agents from before v0.5 are understood, and understand us.
"""

import base64
import json
import random
import zlib
from collections import Counter

import pytest
from test_hardening import shop_of
from test_prosumer import run
from test_store_and_gossip import DAY, card, offer, pair

from agora import clock
from agora.agents.base import AgoraAgent, read_shares
from agora.crypto import KeyPair
from agora.protocol import packing, store as store_module
from agora.protocol.packing import Known, pack, sieve, unpack
from agora.protocol.schema import make_endorsement, make_intent, verify_offer
from agora.protocol.store import COVERS_S, KEEPS_ASKED_S, MOST_ASKED, SHARES_CHANGE_S, SMALLEST_SHARE, ObjectStore, lot_of, parse


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def names(n, seed=0):
    r = random.Random(seed)
    return [r.randbytes(8) for _ in range(n)]


# ---------------------------------------------------------------------------------- the sieve


def test_a_sieve_knows_all_it_was_given_and_is_seldom_wrong_about_the_rest():
    have, others = names(3000), names(3000, 1)
    s = sieve(b"".join(have), 12345)
    k = Known({"sieve": json.loads(json.dumps(s))})
    assert k.among(have).all()                                                    # never sent again
    assert k.among(others).mean() < 0.02                                          # (one in 120)
    assert len(s["bits"]) < 1.8 * len(have) < 0.2 * len(base64.b64encode(b"".join(have)))
    assert Known({"sieve": sieve(b"", 1)}).among(others).sum() == 0 and len(Known({"sieve": sieve(b"", 1)}).among([])) == 0


def test_what_one_sieve_hides_the_next_one_does_not():
    have, others = names(500), names(20_000, 1)
    hidden = [n for n, h in zip(others, Known({"sieve": sieve(b"".join(have), 1)}).among(others)) if h]
    assert 50 < len(hidden)
    assert Known({"sieve": sieve(b"".join(have), 2)}).among(hidden).mean() < 0.05
    assert len({json.dumps(AgoraAgent._gossip(a, "x", None)["sieve"]["salt"]) for a in [a_node()] for _ in range(20)}) == 20      # (each exchange has its own)


def a_node():
    a = AgoraAgent("n", port=9000)
    return a


@pytest.mark.parametrize("said", [
    {}, {"sieve": None}, {"sieve": 3}, {"sieve": {}}, {"sieve": {"salt": 1}}, {"sieve": {"salt": "1", "bits": "AAAA"}}, {"sieve": {"salt": -1, "bits": "AAAA"}},
    {"sieve": {"salt": 2 ** 80, "bits": "AAAA"}}, {"sieve": {"salt": 1, "bits": "%%%"}}, {"sieve": {"salt": 1, "bits": ""}}, {"sieve": {"salt": 1, "bits": "A" * 3_000_000}},
    {"sieve": {"salt": True, "bits": ["AAAA"]}}, {"have": 7}, {"have": "%%%"}, {"have": "AAAA"}])
def test_a_sieve_that_makes_no_sense_says_nothing_is_known(said):
    assert Known(said).among(names(50)).sum() == 0


def test_a_sieve_with_every_bit_set_only_hurts_who_sends_it():
    s = ObjectStore()
    s.add_many([offer("a"), offer("b")])
    full = {"sieve": {"salt": 1, "bits": base64.b64encode(b"\xff" * 100).decode()}}
    assert s.missing_from(Known(full), {"coffee"}, ("offer",)) == [] and s.count("offer") == 2


def test_agents_from_before_the_sieve_are_understood():
    s = ObjectStore()
    s.add_many([offer("a"), offer("b"), offer("c")])
    have = s.holdings({"coffee"}, ("offer",))
    assert s.missing_from(Known({"have": base64.b64encode(have[:16]).decode()}), {"coffee"}, ("offer",)) != []
    assert len(s.missing_from(Known({"have": base64.b64encode(have[:16]).decode()}), {"coffee"}, ("offer",))) == 1
    assert len(s.missing_from(have[:16], {"coffee"}, ("offer",))) == 1


# ---------------------------------------------------------------------------------- the pack


def things():
    """Objects as they travel: offers, a card, and recommendations of recommendations, which quote what they are about."""
    o = [offer(f"s{i}", title=f"beans {i} 咖啡豆 \"quoted\" \\ and a\nnew line") for i in range(8)]
    first = make_endorsement(KeyPair.from_seed("x"), offer_token=o[0])
    second = make_endorsement(KeyPair.from_seed("y"), offer_token=o[0], parent=first)
    return [*o, card("c"), first, second, make_endorsement(KeyPair.from_seed("z"), offer_token=o[0], parent=second), make_endorsement(KeyPair.from_seed("y"), offer_token=o[1])]


def test_a_pack_comes_out_the_same_to_the_letter_and_is_much_smaller():
    t = things()
    p = pack(t)
    assert unpack(p) == t and all(parse(x) is not None for x in unpack(p))
    assert len(p) < 0.45 * sum(map(len, t))
    assert unpack(pack([])) == [] and unpack(pack(t[:1])) == t[:1] and unpack(pack([t[0], t[0]])) == [t[0], t[0]]
    many = [offer(f"m{i}", title=f"thing {i}") for i in range(150)]
    assert unpack(pack(many)) == many and len(pack(many)) < 0.36 * sum(map(len, many))


def test_what_would_not_come_out_the_same_travels_as_it_is():
    """Base64 with other bits at the end says the same, but it is another text, with another name."""
    head, body, sig = offer("a").split(".")
    odd = [f"{head}.{body}.{sig[:-1]}{'B' if sig[-1] != 'B' else 'C'}", f"{head}.{body}", "nonsense", "", f"{head}=.{body}.{sig}", f"{head}.{body}.{sig}.x",
           f"{packing._whole(b'{ }')}.{packing._whole(b'a' + chr(1).encode() + b'0' + chr(2).encode())}.{sig}", f"{head}.{packing._whole(b'line' + bytes([10]) + b'line')}.{sig}"]
    good = offer("b")
    assert unpack(pack([*odd, good])) == [x for x in [*odd, good] if x]


def packed(top, *bodies, n=None, head='{"alg":"EdDSA"}'):
    text = "\n".join([json.dumps(top), *(x for b in bodies for x in (head, b))]).encode()
    n = len(bodies) if n is None else n
    return base64.b64encode(n.to_bytes(4, "big") + b"\0" * 64 * len(bodies) + zlib.compress(text)).decode()


def test_nothing_a_pack_says_can_make_it_grow_without_end():
    doubling = [f"\x01{i - 1}\x02\x01{i - 1}\x02" if i else "x" * 1000 for i in range(60)]             # each quotes the one before twice: 2**60 kilobytes
    out = unpack(packed([59, 5], *doubling))
    assert sum(map(len, out)) < 2 * 1.4 * packing.MOST_IN_ONE
    wide = ["x" * 200_000, *(["\x010\x02" for _ in range(3000)])]                                         # three thousand times the same big thing
    assert sum(map(len, unpack(packed(list(range(3001)), *wide)))) <= 3 * packing.MOST_UNPACKED
    bomb = base64.b64encode((0).to_bytes(4, "big") + zlib.compress(b"[" + b" " * 50_000_000 + b"]")).decode()
    assert len(bomb) < 100_000 and unpack(bomb) == []
    assert unpack("A" * 5_000_000) == []


@pytest.mark.parametrize("p", [
    None, 3, [], "", "%%", "AAAA", base64.b64encode(b"\xff\xff\xff\xff").decode(), base64.b64encode(b"\0\0\0\0").decode(), base64.b64encode(b"\0\0\0\0" + zlib.compress(b"{}")).decode(),
    base64.b64encode(b"\0\0\0\0" + zlib.compress(b"\xff\xfe")).decode(), base64.b64encode(b"\0\0\0\0" + zlib.compress(b"[" * 100_000)).decode(),
    packed([0], "x", n=2), packed([7, -1, None, {}, [], True], "x"), packed([0], "\x015\x02")])
def test_a_pack_that_makes_no_sense_is_empty_or_holds_nothing_valid(p):
    assert all(parse(x) is None for x in unpack(p))


def test_hostile_bytes_never_raise():
    r, good = random.Random(1), base64.b64decode(pack(things()))
    for _ in range(300):
        b = bytearray(good)
        for _ in range(r.randint(1, 6)):
            b[r.randrange(len(b))] = r.randrange(256)
        unpack(base64.b64encode(bytes(b[: r.choice([len(b), r.randrange(len(b))])])).decode())
        Known({"sieve": {"salt": r.getrandbits(40), "bits": base64.b64encode(r.randbytes(r.randrange(200))).decode()}}).among(names(20))


# ---------------------------------------------------------------------------------- an exchange


def test_an_exchange_with_an_agent_from_before_v05_works_both_ways():
    """It says what it has as a list of names, and cannot read a pack: it is sent plain objects."""
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        await a.ingest([offer("a1"), offer("a2")])
        await b.ingest([offer("b1")])
        old = b._gossip

        def as_before(type_, theirs, introduce=True):
            d = old(type_, theirs)
            have = b.store.holdings(b.topics(), b.own_kinds())
            return {k: v for k, v in d.items() if k not in ("sieve", "packs", "meets")} | {"have": base64.b64encode(have).decode()}
        b._gossip = as_before
        assert await a.compare_notes(a.peers[b.did]) == 1 and b.store.count("offer") == 3              # (we begin)
        await a.ingest([offer("a3")])
        await b.ingest([offer("b2")])
        assert await b.compare_notes(b.peers[a.did]) == 1 and a.store.count("offer") == 5 and b.store.count("offer") == 5      # (it begins)
    run(scenario)


def test_what_both_have_costs_next_to_nothing():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        for n in (a, b):
            await n.ingest([offer(f"m{i}") for i in range(200)])
        before = a.client.bytes_sent + a.client.bytes_received
        for _ in range(4):
            assert await a.compare_notes(a.peers[b.did]) == 0
        assert (a.client.bytes_sent + a.client.bytes_received - before) / 4 < 3000                     # 2 x 200 names: 4.3 KB as a list, 0.7 KB as sieves
    run(scenario)


# ---------------------------------------------------------------------------------- shares of a busy topic


COFFEE = ("coffee", "sellers")


def busy(s, sellers=400, rounds=1, label="t"):
    """A topic on which more is on offer than the store has room for."""
    for r in range(rounds):
        for i in range(sellers):
            clock.get_clock().advance(1)
            s.add(offer(f"{label}{i}", title=f"thing {r}"))


def test_a_busy_topic_is_shared_and_all_together_have_it_all():
    """Two hundred sellers, each with something new twice a day, and thirty-two agents with room for sixty offers each."""
    stores = [ObjectStore() for _ in range(32)]
    for i, s in enumerate(stores):
        s.per_topic["offer"], s.lot = 60, i
    for r in range(12):
        new = [offer(f"seller-{i}", title=f"thing {r}") for i in range(200)]
        for s in stores:
            s.add_many(new)
            s.gc()
        clock.get_clock().advance(SHARES_CHANGE_S + 1)
    assert all(3 <= s.shares[COFFEE] <= SMALLEST_SHARE for s in stores)                               # 800 offers in two days: a sixteenth is 50
    held = [{a for a in s.offers_by_producer if s.offers_by_producer[a]} for s in stores]
    assert all(s.count("offer") <= 60 for s in stores)
    assert all(lot_of(a) & ((1 << s.shares[COFFEE]) - 1) == s.lot & ((1 << s.shares[COFFEE]) - 1) for s, h in zip(stores, held) for a in h)
    assert set().union(*held) == {KeyPair.from_seed(f"seller-{i}").did for i in range(200)}           # nobody's things are nowhere


def test_a_share_is_as_large_as_there_is_room_for():
    """What had to go before the share was taken is no reason to take a smaller one yet."""
    s = ObjectStore()
    s.per_topic["offer"], s.lot = 60, 1
    everything = [offer(f"seller-{i}", ttl=96) for i in range(100)]
    for _ in range(4):
        s.add_many(everything)
        s.gc()
        clock.get_clock().advance(SHARES_CHANGE_S + 1)
    assert s.shares[COFFEE] == 1 and {p["producer"] for _, p in s.offers.values()} == {d for d in (KeyPair.from_seed(f"seller-{i}").did for i in range(100)) if lot_of(d) & 1}


def test_who_takes_a_share_is_sent_that_share():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        b.store.add_many([offer(f"s{i}") for i in range(80)])
        a.store.shares[COFFEE], a.store.lot = 2, 1
        said = a._gossip("agora.gossip", None)["want"]
        assert read_shares(json.loads(json.dumps(said))) == {COFFEE: (2, 1)}
        got = await a.compare_notes(a.peers[b.did])
        mine = [i for i in range(80) if lot_of(KeyPair.from_seed(f"s{i}").did) & 3 == 1]
        assert got == len(mine) == a.count("gossip_objects_received") and 5 < got < 40                  # nothing is sent only to be dropped
        assert a.store.count("offer") == len(mine)
    run(scenario)


def test_whom_an_agent_deals_with_is_kept_whatever_its_share():
    s = ObjectStore()
    friend = KeyPair.from_seed("friend").did
    s.known = lambda did: did == friend
    s.shares[COFFEE], s.lot = 3, (lot_of(friend) + 1) % 8
    assert s.add(offer("friend")) and s.count("offer") == 1
    others = [f"o{i}" for i in range(40)]
    s.add_many([offer(o) for o in others])
    assert {p["producer"] for _, p in s.offers.values()} == {friend, *(d for d in (KeyPair.from_seed(o).did for o in others) if lot_of(d) & 7 == s.lot)}


def test_a_share_grows_again_when_there_is_room():
    s = ObjectStore()
    s.per_topic["offer"] = 50
    for _ in range(3):
        busy(s, 150)
        clock.get_clock().advance(SHARES_CHANGE_S + 1)
        s.gc()
    k = s.shares[COFFEE]
    assert k >= 1
    for _ in range(40):                                        # it has gone quiet
        clock.get_clock().advance(DAY / 2)
        s.gc()
    assert not s.shares and s.count("offer") == 0
    assert s.add(offer("late")) is not None


def test_a_topic_that_is_not_full_is_not_shared():
    s = ObjectStore()
    for _ in range(6):
        busy(s, 40)
        clock.get_clock().advance(DAY)
        s.gc()
    assert not s.shares and COVERS_S > SHARES_CHANGE_S


@pytest.mark.parametrize("want", [None, {}, {"shares": 3}, {"shares": [[]]}, {"shares": [["coffee", 1, 0]]}, {"shares": [["coffee", "sellers", 0, 0]]}, {"shares": [["coffee", "sellers", 99, 0]]},
                                  {"shares": [["coffee", "sellers", "1", 0]]}, {"shares": [["coffee", "sellers", True, 0]]}, {"shares": [["coffee", "sellers", 1, -1]]}, {"shares": [[3, "sellers", 1, 0]]},
                                  {"shares": [["coffee", 3, 1, 0]]}])
def test_a_share_that_makes_no_sense_is_no_share(want):
    assert read_shares(want) == {}


# ---------------------------------------------------------------------------------- what the sixth verification found about shares


def made_for(s, n, bits=8):
    """Names whose number ends like that of ``s``: anybody can make them, it takes seconds."""
    out, i = [], 0
    while len(out) < n:
        if not (lot_of(KeyPair.from_seed(f"made{i}").did) ^ s.lot) & ((1 << bits) - 1):
            out.append(f"made{i}")
        i += 1
    return out


def test_names_made_for_a_share_do_not_make_an_agent_look_away_from_the_rest():
    """If all that comes is from those who fall to us anyway, half of them is as much: then no share is taken."""
    s = ObjectStore()
    s.lot = 77
    bad, honest = made_for(s, 17), [f"honest{i}" for i in range(60)]
    known = []
    for half in range(12):
        s.add_many([offer(b, title=f"junk {half}/{j}") for b in bad for j in range(15)])
        for i, h in enumerate(honest):
            if i % 2 == half % 2:
                clock.get_clock().advance(600)
                s.add(offer(h, title=f"beans {half}"))
        clock.get_clock().advance(SHARES_CHANGE_S + 1 - 30 * 600)
        s.gc()
        known.append(len({p["producer"] for _, p in s.offers.values()} & {KeyPair.from_seed(h).did for h in honest}))
    assert not s.shares and min(known) >= 30             # (as many as before there were shares: those who have said something since the flood came by)


def test_a_share_has_a_bottom_and_is_given_back_soon_after_a_flood():
    s = ObjectStore()
    s.per_topic["offer"] = 60
    for r in range(16):                                   # from everywhere, and more than ten times what there is room for
        s.add_many([offer(f"flood{i}", title=f"thing {r}", ttl=24 * 60) for i in range(400)])
        clock.get_clock().advance(SHARES_CHANGE_S + 1)
        s.gc()
    assert s.shares == {COFFEE: SMALLEST_SHARE}
    days = 0
    while s.shares and days < 60:
        clock.get_clock().advance(DAY)
        s.add_many([offer(f"honest{i}", title=f"day {days}") for i in range(10)])
        s.gc()
        days += 1
    assert 2 <= days <= 8                                 # (what the flood has left on the shelf is valid for two months)
    s.add_many([offer(f"honest{i}", title="now") for i in range(10)])
    assert {KeyPair.from_seed(f"honest{i}").did for i in range(10)} <= {p["producer"] for _, p in s.offers.values()}


def test_too_many_sellers_are_no_reason_to_miss_what_people_ask_for():
    s = ObjectStore()
    s.per_topic.update(offer=50, intent=500)
    asks = [make_intent(KeyPair.from_seed(f"buyer{i}"), consumer_url="http://x/a2a", text="beans", kind="physical", category="coffee", max_price=20.0, region="SG", ttl_hours=100) for i in range(120)]
    s.add_many(asks[:60])
    for r in range(4):
        s.add_many([offer(f"seller{i}", title=f"thing {r}") for i in range(150)])
        clock.get_clock().advance(SHARES_CHANGE_S + 1)
        s.gc()
    s.add_many(asks[60:])
    assert s.shares[COFFEE] >= 1 and ("coffee", "buyers") not in s.shares and s.count("intent") == 120


def test_what_an_agent_asks_for_it_keeps_whoevers_it_is_and_however_full_the_shelf():
    s = ObjectStore()
    s.per_topic["offer"], s.lot, s.shares[COFFEE] = 40, 0, 3
    strange = [n for n in (f"x{i}" for i in range(400)) if lot_of(KeyPair.from_seed(n).did) & 7]
    ours = [n for n in (f"x{i}" for i in range(2000)) if not lot_of(KeyPair.from_seed(n).did) & 7]
    wish = offer(strange[0], title="the one", ttl=24 * 9)
    assert s.add(wish) is None and s.count("offer") == 0                                             # it comes by: not in our share
    assert s.add(wish, asked="coffee") is not None and s.count("offer") == 1                             # it was asked for (and had been turned away before)
    clock.get_clock().advance(10)
    s.add_many([offer(n) for n in ours[:200]])
    assert s.count("offer") == 41 and s.floors                                                      # the shelf is full, and it is still there
    mine = offer(ours[0], title="asked for, and ours anyway", ttl=24 * 9)
    assert s.add(mine, asked="coffee") is not None
    clock.get_clock().advance(KEEPS_ASKED_S + 1)
    s.gc()
    assert s._asked == {} and s.offers_by_producer.keys() == {KeyPair.from_seed(ours[0]).did}          # two days later there is no more reason for the one, and still one for the other
    assert s._held["coffee", "offer"] == 1 and not s._uncounted.get(("coffee", "offer"))
    s.add_many([offer(n, title="new") for n in ours[1:60]])
    assert s.count("offer") == 40 and KeyPair.from_seed(ours[0]).did not in s.offers_by_producer      # ... until the shelf is full of newer things


def test_what_was_asked_for_has_its_limit():
    s = ObjectStore()
    s.per_topic["offer"], s.shares[COFFEE] = 40, SMALLEST_SHARE
    for i in range(MOST_ASKED + 150):
        s.add(offer(f"n{i}"), asked="coffee")
    assert len(s._asked) == MOST_ASKED and s.count("offer") <= MOST_ASKED + 40


def test_who_looks_for_something_is_shown_what_comes_closest_and_what_they_do_not_have_yet():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        b.store.add_many([offer(f"s{i}", title=f"plain thing {i}") for i in range(120)] + [offer(f"moka{i}", title=f"moka pot no {i}") for i in range(6)] + [offer(f"t{i}", title=f"later thing {i}") for i in range(60)])
        a.store.shares[COFFEE], a.store.lot = SMALLEST_SHARE, 0
        assert await a.find({"coffee"}, like="a small moka pot") == 20
        titles = [p["title"] for _, p in a.store.offers.values()]
        assert sum("moka" in t for t in titles) == 6 and len(titles) == 20                           # ... of whoever they are, though it carries a sixteenth
        assert await a.find({"coffee"}, like="a small moka pot") == 20 and a.store.count("offer") == 40  # the next twenty
        asked = {"type": "agora.find", "topics": ["coffee"], "like": 7, "sieve": "x"}                  # nonsense is no wish
        assert len(b.status_data(await a.send(b.rpc_url, asked), "agora.found")["objects"]) == 20
    run(scenario)


def test_a_buyer_that_carries_a_share_finds_what_is_not_in_it():
    """(The verifier's case: a friend had the wanted offer, six rounds of asking brought it, and the store threw it away six times.)"""
    async def scenario(w):
        shop, alice, bob = shop_of(w), w.person("alice", ["coffee"], funds=300.0, browse=False), w.person("bob", ["coffee"], funds=300.0, browse=False)
        await w.up()
        tok = await shop.produce("coffee")
        title = verify_offer(tok)["title"]
        await bob.ingest([tok])
        alice.store.shares[COFFEE], alice.store.lot = 3, lot_of(shop.did) + 1
        fill = [n for n in (f"f{i}" for i in range(200)) if not (lot_of(KeyPair.from_seed(n).did) ^ alice.store.lot) & 7][:5]
        alice.store.add_many([offer(n, title="tea towel") for n in fill])                             # sellers enough, and nothing that would do
        assert alice.store.add(tok) is None and alice.store.count("offer") == 5
        need = alice.profile.add_need(text=title, kind="physical", category="coffee", max_price=60.0)
        alice.profile.exact_words = True
        alice.peers = {bob.did: alice.peers[bob.did]} if bob.did in alice.peers else {}
        if not alice.peers:
            await alice.discover(bob.base_url)
        for _ in range(3):
            await alice.step()
            clock.get_clock().advance(3600)
        assert alice.count("finds") >= 1 and need.status == "satisfied"
        found = alice.count("finds")
        await alice.skills.call(alice, "find_sellers", need=alice.profile.add_need(text="", kind="physical", category="coffee", max_price=60.0))
        assert alice.count("finds") == found                                                          # what would do is here already: nobody is asked
    run(scenario)


def test_what_is_brought_to_the_door_is_taken_whoever_brings_it_but_crowds_nothing_out():
    """Somebody who comes with his request, or his offer, is heard though he does not fall to us. But a stranger can come four hundred times: what
    we have asked for stays, and he has his place on the shelf like everybody, by how new it is."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0, browse=False)
        await w.up()
        wish = offer("somebody", title="the one", ttl=24 * 9)
        await alice.ingest([wish], asked="coffee")
        s = shop.store
        s.lot, s.shares["coffee", "buyers"] = lot_of(alice.did) + 1, 1
        ask = make_intent(alice.key, consumer_url=alice.rpc_url, text="beans", kind="physical", category="coffee", max_price=20.0, region="SG")
        assert s.add(ask) is None and await shop.ingest([ask]) == 1
        alice.store.per_topic["offer"] = 50
        for i in range(500):
            clock.get_clock().advance(1)
            await alice.ingest([offer(f"door{i}")])
        held = {p["title"] for _, p in alice.store.offers.values()}
        assert "the one" in held and alice.store.count("offer") == 51 and len(alice.store._asked) == 1
    run(scenario)


# ---------------------------------------------------------------------------------- the books of a store


def recount(s):
    """What a store has counted must be what is there."""
    held, apart = Counter(), Counter()
    for t, objects in s._topics.items():
        for gid, o in objects.items():
            assert s._objects.get(o.name) is o
            (apart if gid in s._uncounted.get((t, o.cls), ()) else held)[t, o.cls] += 1
            assert gid in s._uncounted.get((t, o.cls), ()) or o.age in s._ages[t, o.cls]
    there = list(s._objects.values())
    assert all(any(o.gid in s._topics.get(t, ()) for t in o.topics) for o in there)
    assert +Counter(s._held) == held and +Counter({k: len(v) for k, v in s._uncounted.items()}) == apart
    assert +Counter(s._by_author) == Counter(o.by for o in there) and +Counter(s._count) == Counter(o.kind for o in there)
    assert all(n <= s.per_topic[cls] for (_, cls), n in held.items()) and len(s._asked) <= store_module.MOST_ASKED
    assert sum(map(len, s.offers_by_producer.values())) == len(s.offers) == s.count("offer")


@pytest.mark.parametrize("seed", range(14))
def test_whatever_happens_to_a_store_its_counts_are_right(seed, monkeypatch):
    """Objects come by, are brought, are asked for, are replaced, run out; whom the agent deals with changes, and what share it takes."""
    monkeypatch.setattr(store_module, "MOST_ASKED", 8)
    r, s, known, made = random.Random(seed), ObjectStore(), set(), []
    s.per_topic.update(offer=12, report=5, intent=10, endorsement=6)
    s.per_kind.update(offer=r.choice([25, 60]), endorsement=8)
    s.per_author.update(offer=4)
    s.lot, s.known, names_ = r.randrange(16), known.__contains__, [f"n{i}" for i in range(40)]
    for _ in range(300):
        cat = r.choice(["coffee", "tea"])
        if r.random() < 0.55 or not made:
            who, what, thing = r.choice(names_), r.randrange(5), dict(price=r.randrange(5, 20), sku=r.choice([None, "a", "b"]))
            made.append(card(who, ("coffee", "tea")) if what == 0 else make_endorsement(KeyPair.from_seed(who), offer_token=offer(r.choice(names_), cat, title="e", **thing)) if what == 1
                        else make_intent(KeyPair.from_seed(who), consumer_url="http://x/a2a", text="x", kind="physical", category=cat, max_price=9.0, region="SG", ttl_hours=r.choice([2, 48])) if what == 2
                        else offer(who, cat, title=f"x{r.randrange(3)}", ttl=r.choice([1, 24, 200]), **thing))
        token, how = r.choice(made[-1:] + made[-30:]), r.random()
        s.add(token, whoever=how < 0.4, asked="coffee" if how < 0.2 else None)
        if r.random() < 0.1:
            known ^= {KeyPair.from_seed(r.choice(names_)).did}
        if r.random() < 0.15:
            clock.get_clock().advance(r.choice([60, 3600, SHARES_CHANGE_S + 1, 3 * DAY]))
            s.gc()
        if r.random() < 0.05:
            at = (cat, r.choice(["sellers", "buyers"]))
            s.shares[at] = 1
            s._take_share(at, r.randrange(4), clock.now())
        recount(s)


def test_something_that_was_here_before_is_counted_once():
    s = ObjectStore()
    s.per_topic["offer"], s.lot = 5, 0
    ours = [n for n in (f"x{i}" for i in range(400)) if not lot_of(KeyPair.from_seed(n).did) & 1]
    other = next(n for n in (f"y{i}" for i in range(400)) if lot_of(KeyPair.from_seed(n).did) & 1)
    s.shares[COFFEE] = 1
    wish = offer(other, ttl=24 * 30)
    s.add(offer(ours[-1], ttl=24 * 30))
    for _ in range(2):                                    # asked for, let go again after two days, asked for once more
        assert s.add(wish, asked="coffee") is not None
        recount(s)
        clock.get_clock().advance(KEEPS_ASKED_S + 1)
        s.gc()
        recount(s)
    s.add(wish, asked="coffee")
    for n in ours[:12]:                                   # the shelf fills up
        clock.get_clock().advance(1)
        s.add(offer(n, ttl=24 * 30))
        recount(s)
    assert s.count("offer") == 6


def test_what_is_let_go_finds_its_place_on_a_full_shelf_or_none():
    for new, kept in ((5, 5), (3, 5), (1, 3)):
        s = ObjectStore()
        s.per_topic["offer"] = 5
        for i in range(2):
            clock.get_clock().advance(1)
            s.add(offer(f"asked{i}", ttl=24 * 30), asked="coffee")
        for i in range(new):
            clock.get_clock().advance(1)
            s.add(offer(f"new{i}", ttl=24 * 30))
            recount(s)
        assert s.count("offer") == new + 2
        clock.get_clock().advance(KEEPS_ASKED_S)
        s.gc()
        recount(s)
        assert s.count("offer") == kept
