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
        tea, junk, far, dear = (shop(w, "tea", "coffee"), shop(w, "junk", "garden"), shop(w, "far", "coffee", regions=("US",)),
                                shop(w, "dear", "coffee"))
        dear.capabilities["coffee"]["base_price"] = 90.0
        ann = w.person("ann", ["coffee"])
        await w.up()
        good = await on_sale(w, ann, tea, n=6)
        await on_sale(w, ann, junk, far, dear)
        rep = await ann.step()
        seen = [s["offerId"] for s in rep["shown"]]
        assert len(seen) == 4 and set(seen) <= set(good)               # as much as she looks at in a tick, all of it hers to have
        assert {ann.first_seen[o] for o in seen} == {"search"} and not set(good) - set(seen) & set(ann.first_seen)
        rep = await ann.step()                                         # the rest, and nothing twice
        assert {s["offerId"] for s in rep["shown"]} == set(good) - set(seen)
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
    """Six things a day: one every four hours if nothing else comes; and when something does, that was it for a while."""
    async def scenario(w):
        tea, ann = shop(w, "tea", "coffee"), w.person("ann", ["coffee"])
        ann.profile.attention_per_day = 6
        await w.up()
        await on_sale(w, ann, tea, n=12)
        got = []
        for _ in range(24):
            got.append(len((await ann.step())["shown"]))
            clock.get_clock().advance(HOUR)
        assert sum(got) == 6 and max(got) == 1 and got[:5] == [1, 0, 0, 0, 1]
        clock.get_clock().advance(24 * HOUR)
        got = []
        for hour in range(8):
            if hour == 3:
                ann.shown_at.append(clock.now())                       # a friend sent something: that was it for a while
            got.append(len((await ann.step())["shown"]))
            clock.get_clock().advance(HOUR)
        assert got == [1, 0, 0, 0, 0, 0, 0, 1]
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
