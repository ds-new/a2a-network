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

import pytest
from test_prosumer import run
from test_store_and_gossip import DAY, card, offer, pair

from agora import clock
from agora.agents.base import AgoraAgent, read_shares
from agora.crypto import KeyPair
from agora.protocol import packing
from agora.protocol.packing import Known, pack, sieve, unpack
from agora.protocol.schema import make_endorsement
from agora.protocol.store import COVERS_S, SHARES_CHANGE_S, ObjectStore, lot_of, parse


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
    assert all(3 <= s.shares["coffee"] <= 5 for s in stores)                                         # 800 offers in two days: a sixteenth is 50
    held = [{a for a in s.offers_by_producer if s.offers_by_producer[a]} for s in stores]
    assert all(s.count("offer") <= 60 for s in stores)
    assert all(lot_of(a) & ((1 << s.shares["coffee"]) - 1) == s.lot & ((1 << s.shares["coffee"]) - 1) for s, h in zip(stores, held) for a in h)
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
    assert s.shares["coffee"] == 1 and {p["producer"] for _, p in s.offers.values()} == {d for d in (KeyPair.from_seed(f"seller-{i}").did for i in range(100)) if lot_of(d) & 1}


def test_who_takes_a_share_is_sent_that_share():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        await b.ingest([offer(f"s{i}") for i in range(80)])
        a.store.shares["coffee"], a.store.lot = 2, 1
        said = a._gossip("agora.gossip", None)["want"]
        assert read_shares(json.loads(json.dumps(said)))["coffee"] == (2, 1)
        got = await a.compare_notes(a.peers[b.did])
        mine = [i for i in range(80) if lot_of(KeyPair.from_seed(f"s{i}").did) & 3 == 1]
        assert got == len(mine) == a.count("gossip_objects_received") and 5 < got < 40                  # nothing is sent only to be dropped
        assert a.store.count("offer") == len(mine)
    run(scenario)


def test_whom_an_agent_deals_with_is_kept_whatever_its_share():
    s = ObjectStore()
    friend = KeyPair.from_seed("friend").did
    s.known = lambda did: did == friend
    s.shares["coffee"], s.lot = 3, (lot_of(friend) + 1) % 8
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
    k = s.shares["coffee"]
    assert k >= 1
    for _ in range(40):                                        # it has gone quiet
        clock.get_clock().advance(DAY / 2)
        s.gc()
    assert "coffee" not in s.shares and s.count("offer") == 0
    assert s.add(offer("late")) is not None


def test_a_topic_that_is_not_full_is_not_shared():
    s = ObjectStore()
    for _ in range(6):
        busy(s, 40)
        clock.get_clock().advance(DAY)
        s.gc()
    assert not s.shares and COVERS_S > SHARES_CHANGE_S


@pytest.mark.parametrize("want", [None, {}, {"shares": 3}, {"shares": [[]]}, {"shares": [["coffee", 1]]}, {"shares": [["coffee", 0, 0]]}, {"shares": [["coffee", 99, 0]]},
                                  {"shares": [["coffee", "1", 0]]}, {"shares": [["coffee", True, 0]]}, {"shares": [["coffee", 1, -1]]}, {"shares": [[3, 1, 0]]}])
def test_a_share_that_makes_no_sense_is_no_share(want):
    assert read_shares(want) == {}
