"""The buying drive beyond what was asked for: with attention to spare, an agent goes through what it knows of and
finds what its principal might like. Without it, a person sees only what a seller or a friend happened to send."""

from test_node import doc
from test_prosumer import goods, run

from agora import clock
from agora.node.config import parse_config
from agora.node.runtime import _profile
from agora.protocol.schema import PHYSICAL, verify_offer
from agora.skills.market import search_local

HOUR = 3600.0


def shop(w, name, category, **kw):
    return w.seller(name, {category: {"kind": PHYSICAL, "unit_cost": 10.0, "base_price": 30.0}}, goods(category, **kw))


async def on_sale(w, person, *sellers, n=1) -> list[str]:
    """Offers this person's agent knows of, and nobody has sent it: they came with the gossip."""
    out = []
    for s in sellers:
        for _ in range(n):
            tok = await s.produce(next(iter(s.capabilities)))
            person.store.add(tok)
            out.append(verify_offer(tok)["offerId"])
    return out


def test_attention_nobody_claims_goes_to_what_the_principal_might_like():
    async def scenario(w):
        good, junk, far, dear = ([shop(w, f"good{i}", "coffee") for i in range(3)], shop(w, "junk", "garden"),
                                 shop(w, "far", "coffee", regions=("US",)), shop(w, "dear", "coffee"))
        dear.capabilities["coffee"]["base_price"] = 90.0
        ann = w.person("ann", ["coffee"])
        await w.up()
        hers = await on_sale(w, ann, *good, n=2)
        await on_sale(w, ann, junk, far, dear)
        rep = await ann.step()
        seen = [s["offerId"] for s in rep["shown"]]
        assert len(seen) == 4 and set(seen) <= set(hers)               # as much as she looks at in a tick, all of it hers to have
        assert {ann.first_seen[o] for o in seen} == {"search"} and not set(hers) - set(seen) & set(ann.first_seen)
        rep = await ann.step()                                         # the rest, and nothing twice
        assert {s["offerId"] for s in rep["shown"]} == set(hers) - set(seen)
        assert (await ann.step())["shown"] == []
    run(scenario)


def test_an_agent_that_is_not_to_look_around_does_not():
    async def scenario(w):
        tea, ann, bob = shop(w, "tea", "coffee"), w.person("ann", ["coffee"], browse=False), w.person("bob", ["coffee"])
        bob.brain.pull = False
        await w.up()
        for p in (ann, bob):
            await on_sale(w, p, tea)
            assert (await p.step())["shown"] == []
    run(scenario)


def test_a_days_attention_is_not_spent_in_the_morning():
    """Six things a day: a quarter of them at once, then one every four hours if nothing else comes; and when something does, that was it for a while."""
    async def scenario(w):
        shops, ann = [shop(w, f"tea{i}", "coffee") for i in range(6)], w.person("ann", ["coffee"])
        ann.profile.attention_per_day = 6
        await w.up()
        await on_sale(w, ann, *shops, n=2)
        got = []
        for _ in range(24):
            got.append(len((await ann.step())["shown"]))
            clock.get_clock().advance(HOUR)
        assert sum(got) == 6 and got[:9] == [2, 0, 0, 0, 1, 0, 0, 0, 1]
        clock.get_clock().advance(24 * HOUR)
        got = []
        for hour in range(8):
            if hour == 3:
                ann.shown_at.append(clock.now())                       # a friend sent something: that was it for a while
            got.append(len((await ann.step())["shown"]))
            clock.get_clock().advance(HOUR)
        assert got == [2, 0, 0, 0, 0, 0, 0, 1]
    run(scenario)


def test_one_shop_does_not_fill_the_shelf_a_person_looks_at():
    """A new price makes a new offer, and that used to be enough to be shown again: a shop that took a cent off every hour
    had all of the attention that nobody claimed. Nor does it help to have many things: a shop is found three times a day,
    which is as often as it may knock."""
    async def scenario(w):
        pushy, big, ann = shop(w, "pushy", "coffee"), shop(w, "big", "coffee"), w.person("ann", ["coffee"])
        await w.up()
        mug = pushy.make_listing("coffee", False, 30.0)
        mug.title = "the same mug"
        shown = []
        for hour in range(72):
            mug.list_price = round(mug.list_price - 0.01, 2)
            tok = await pushy.publish(mug)
            ann.store.add(tok)
            if hour % 8 == 0:
                await on_sale(w, ann, big, n=2)
            shown.append([(s["producer"], s["offer"]["title"], s["offer"]["price"]["amount"]) for s in (await ann.step())["shown"]])
            clock.get_clock().advance(HOUR)
        flat = [x for tick in shown for x in tick]
        assert [t for _, t, _ in flat].count("the same mug") == 1 and all(sum(d == big.did for tick in shown[i:i + 24] for d, _, _ in tick) <= 3 for i in range(49))
        # clearly cheaper, and it is news again; but not twice on one day
        prices = []
        for hour in range(48):
            if hour in (1, 2):
                mug.list_price = round(mug.list_price * 0.9, 2)
                ann.store.add(await pushy.publish(mug))
            prices += [s["offer"]["price"]["amount"] for s in (await ann.step())["shown"] if s["offer"]["title"] == "the same mug"]
            clock.get_clock().advance(HOUR)
        assert len(prices) == 2 and prices[1] < 0.95 * prices[0]
    run(scenario)


def test_what_the_agent_does_not_want_does_not_hide_what_it_does():
    """X's retrieval model knows nothing of the principal's taste at first. What it put on top was looked at, not wanted,
    forgotten, and found again the next time: the coffee behind it never had its turn."""
    async def scenario(w):
        tools, beans = [shop(w, f"g{i}", "garden") for i in range(12)], [shop(w, f"c{i}", "coffee") for i in range(8)]
        ann = w.person("ann", ["coffee"])
        ann.profile.attention_per_day, ann.profile.explore = 10, False
        await w.up()
        assert ann.skills.has("x_retrieve")
        await on_sale(w, ann, *tools, *beans)
        got = []
        for _ in range(30):
            got += [s["offer"]["category"] for s in (await ann.step())["shown"]]
            clock.get_clock().advance(HOUR)
        assert got == ["coffee"] * 8
    run(scenario)


def test_what_was_passed_over_is_not_picked_up_again():
    async def scenario(w):
        shady, fair, ann = shop(w, "shady", "coffee"), shop(w, "fair", "coffee"), w.person("ann", ["coffee"])
        ann.skills.remove("x_reputation")
        ann.profile.attention_per_day, ann.profile.likes["coffee"] = 10, 0.3
        ann.memory.producers[shady.did]["negative"] = 9              # just to her taste, and from somebody she had trouble with
        await w.up()
        (oid,) = await on_sale(w, ann, shady)
        assert (await ann.step())["shown"] == [] and oid in ann.memory.passed and ann.browsed_at == 0.0
        assert await search_local(ann) == []
        (other,) = await on_sale(w, ann, fair)
        assert [s["offerId"] for s in (await ann.step())["shown"]] == [other]      # at the next tick, not in two hours
    run(scenario)


def test_what_is_found_leaves_room_for_those_who_come():
    """Strangers can have half of a day. If what the agent finds by itself were to use that up, a newcomer with grounds to
    call would be told in the afternoon that there is no attention left, every day."""
    async def scenario(w):
        many, new, ann = [shop(w, f"s{i}", "coffee") for i in range(12)], shop(w, "new", "coffee"), w.person("ann", ["coffee"])
        ann.profile.attention_per_day = 10
        await w.up()
        ann.store.records["did:key:zOld"] = {w.escrow.did: {"sales": 5, "refunds": 0, "cancelled": 0, "gmv": 500.0, "buyers": 5,
                                                          "complaints": 0, "at": clock.now()}}     # (somebody here has a history)
        await on_sale(w, ann, *many)
        await new.ingest([await ann.share_card()])
        by = []
        for hour in range(24):
            if hour in (18, 19):
                tok = await new.produce("coffee")
                await new.propose(ann.did, ann.rpc_url, tok, verify_offer(tok))
            by += [s["producer"] == new.did for s in (await ann.step())["shown"]]
            clock.get_clock().advance(HOUR)
        assert by.count(True) == 2 and by.count(False) == 3            # (half of the strangers' half, rounded up)
    run(scenario)


def test_what_is_found_is_not_all_of_a_kind():
    async def scenario(w):
        tea, book, ann = shop(w, "tea", "coffee"), shop(w, "book", "books"), w.person("ann", ["coffee", "books"])
        ann.profile.likes["coffee"] = 0.95
        await w.up()
        await on_sale(w, ann, tea, book, n=8)
        assert {c.offer["category"] for c in await search_local(ann, k=6)} == {"coffee", "books"}
        assert [c.offer["category"] for c in await search_local(ann, k=1)] == ["coffee"]
    run(scenario)


def test_a_person_browses_and_a_business_does_not_unless_told_so():
    for role, said, does in (("consumer", None, True), ("prosumer", None, False), ("consumer", False, False), ("prosumer", True, True)):
        d = doc(role)
        if said is not None:
            d["buy"]["browse"] = said
        assert _profile(parse_config(d)).browse is does
