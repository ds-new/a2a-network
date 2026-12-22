"""v0.4: people meet through their agents only if both of them say yes, and nobody learns about a no.

(In v0.3 any agent became a "friend" by saying so, could then ask what the principal liked, and could recommend
things past the daily limits.)
"""

import json
import re

import pytest
from test_hardening import shop_of
from test_prosumer import Owner, peer, run

from agora import clock
from agora.agents.consumer import ConsumerAgent
from agora.agents.social import ANSWER_WITHIN_S, RECEIVED, SocialLife, SocialPrefs
from agora.crypto import KeyPair, jws_decode_unverified
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.profile import UserProfile
from agora.protocol.records import sign_instruction
from agora.protocol.schema import PHYSICAL, ProtocolError, make_signed
from agora.protocol.social import OneTimeKey, make_social_card, plain_note, request_hash, verify_social_card
from agora.skills.market import signed_query

DAY = 86400.0


class Person(Owner):
    """Says yes to the people on ``yes``, no to those on ``no``, and has not looked yet at anybody else."""

    def __init__(self, name, likes=()):
        super().__init__(name, likes)
        self.yes, self.no, self.shown = set(), set(), []

    def meet_person(self, card, note, match, shared):
        self.shown.append((card["agent"], note, match, shared))
        return True if card["agent"] in self.yes else False if card["agent"] in self.no else None


def person(w, name, likes=("coffee", "books"), *, social=True, dislikes=(), **prefs):
    who = Person(name, likes)
    prof = UserProfile(likes={c: 0.8 for c in likes}, stated_likes=set(likes), dislikes=set(dislikes), region="SG",
                       attention_per_tick=4, explore=False)
    p = SocialPrefs(**{**dict(adult=True, languages=("en",), contact={"name": name, "contact": f"{name}@example.org"}), **prefs})
    a = ConsumerAgent(name, principal=who, principal_key=who.key, profile=prof, bank=peer(w.bank), escrows=[peer(w.escrow)],
                      logistics=peer(w.carrier), labelers=set(), brain=ConsumerRuleBrain(explore_rate=0.0),
                      social=p if social else None, **w._base())
    w.bank.open_account(a.principal_did, 300.0)
    w.agents.append(a)
    return a


def request_of(sender, target, key=None, card=None, note="hello", signer=None):
    key = key or OneTimeKey()
    return sign_instruction((signer or sender).key, {"type": "agora.friend.request", "target": target.did, "note": note,
                                                     "card": card or sender.social.my_card(), "key": key.public})


async def tell(sender, to, data):
    return sender.status_data(await sender.send(to.rpc_url, data))


def test_two_people_meet_when_both_say_yes_and_only_they_can_read_the_details():
    async def scenario(w):
        ann, ben = person(w, "ann"), person(w, "ben")
        await w.up()
        wire = []
        original = w.net.handle_async_request

        async def tap(request):
            res = await original(request)
            await res.aread()
            wire.append((bytes(request.content) + res.content).decode("utf-8", "replace"))
            return res
        w.net.handle_async_request = tap
        await ann.step()                                     # her agent found him, and asks her first
        assert set(ann.social.suggestions) == {ben.did} and ben.social.incoming == {} and ann.friends == {}
        ann.principal.yes.add(ben.did)
        await ann.step()                                     # she says yes: his agent hears of it, he has not looked yet
        (r,) = ben.social.incoming.values()
        assert r["from"] == ann.did and ben.friends == {} and ann.social.contacts == {}
        ben.principal.yes.add(ann.did)
        await ben.step()
        assert ann.friends == {ben.did: ben.rpc_url} and ben.friends == {ann.did: ann.rpc_url}
        assert ann.social.contacts[ben.did] == {"name": "ben", "contact": "ben@example.org"}
        assert ben.social.contacts[ann.did] == {"name": "ann", "contact": "ann@example.org"}
        assert ann.friend_cards[ben.did]["agent"] == ben.did and ben.friend_cards[ann.did]["agent"] == ann.did
        everything = "".join(wire)                           # every byte that went over the network, decoded where it is a token
        for tok in set(re.findall(r"eyJ[\w-]+\.eyJ[\w-]+\.[\w-]+", everything)):
            everything += json.dumps(jws_decode_unverified(tok)[1])
        assert "agora.friend.confirm" in everything and "example.org" not in everything
        # friends' agents answer each other's questions from now on, as invited friends always did
        need = ben.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        ann.memory.record("reaction", offerId=(await _liked(w, ann)), category="coffee", signal=1.0, source="cold")
        assert len((await tell(ben, ann, signed_query(ben, ann.did, need)))["items"]) == 1
    run(scenario)


async def _liked(w, who):
    shop = shop_of(w)
    w.net.register(shop.base_url, shop.app)
    tok = await shop.produce("coffee")
    await who.ingest([tok])
    return next(iter(who.store.offers))


def test_saying_so_does_not_make_anyone_a_friend():
    async def scenario(w):
        ann, eve = person(w, "ann"), person(w, "eve")
        await w.up()
        old = sign_instruction(eve.key, {"type": "agora.friend", "target": ann.did, "rpcUrl": eve.rpc_url})
        assert (await tell(eve, ann, {"type": "agora.friend", "instruction": old}))["type"] == "agora.error"
        # answers to requests that were never made, and invites that were never given
        fake = sign_instruction(eve.key, {"type": "agora.friend.accept", "target": ann.did, "request": "sha256:x",
                                          "key": OneTimeKey().public, "contact": "AAAA"})
        assert (await tell(eve, ann, {"type": "agora.friend.accept", "accept": fake}))["type"] == "agora.error"
        join = sign_instruction(eve.key, {"type": "agora.friend.join", "target": ann.did, "code": "guess", "rpcUrl": eve.rpc_url})
        assert (await tell(eve, ann, {"type": "agora.friend.join", "join": join}))["type"] == "agora.error"
        assert ann.friends == {}
        need = eve.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        ann.memory.record("reaction", offerId=(await _liked(w, ann)), category="coffee", signal=1.0, source="cold")
        assert (await tell(eve, ann, signed_query(eve, ann.did, need)))["items"] == []
    run(scenario)


def test_every_no_sounds_like_not_read_yet():
    async def scenario(w):
        ann = person(w, "ann", incoming_per_day=2)
        cast = {n: person(w, n) for n in ("liked", "refused", "blocked", "third", "fourth", "again")}
        cast["stranger"] = person(w, "stranger", likes=("sports", "travel"))
        cast["foreign"] = person(w, "foreign", languages=("fi",))
        await w.up()
        ann.social.block(cast["blocked"].did)
        ann.principal.no.add(cast["refused"].did)
        answers = {}
        for name in ("refused", "again", "stranger", "foreign", "blocked", "third", "fourth"):
            answers[name] = await tell(cast[name], ann, {"type": "agora.friend.request", "request": request_of(cast[name], ann)})
        answers["again2"] = await tell(cast["again"], ann, {"type": "agora.friend.request", "request": request_of(cast["again"], ann)})
        assert all(a == RECEIVED for a in answers.values())
        assert {r["from"] for r in ann.social.incoming.values()} == {cast["refused"].did, cast["again"].did}   # two a day, no more
        before = {n: c.metrics.counters.get("a2a_sent", 0) for n, c in cast.items()}
        sent = ann.client.bytes_sent
        await ann.social.step()                              # she turns one down; the other she has not answered
        assert len(ann.social.incoming) == 1 and ann.friends == {}
        assert ann.metrics.counters.get("friends_made") is None and before["refused"] == cast["refused"].metrics.counters["a2a_sent"]
        assert "agora.friend.accept" not in str(sent) and all(c.friends == {} for c in cast.values())
        clock.get_clock().advance(ANSWER_WITHIN_S + 60)      # silence ends by itself, on both sides
        await ann.social.step()
        assert ann.social.incoming == {}
    run(scenario)


def test_what_is_forged_replayed_or_meant_for_someone_else_is_refused():
    async def scenario(w):
        ann, ben, eve = person(w, "ann"), person(w, "ben"), person(w, "eve")
        await w.up()
        # eve cannot ask in ben's name, nor show his card as hers, nor send ben's request a second time or to someone else
        for token in (request_of(ben, ann, signer=eve), request_of(eve, ann, card=ben.social.my_card())):
            await tell(eve, ann, {"type": "agora.friend.request", "request": token})
        assert ann.social.incoming == {}
        genuine = request_of(ben, ann)
        assert (await tell(ben, ann, {"type": "agora.friend.request", "request": genuine})) == RECEIVED
        assert (await tell(eve, ann, {"type": "agora.friend.request", "request": genuine}))["type"] == "agora.error"
        assert (await tell(eve, eve, {"type": "agora.friend.request", "request": genuine}))["type"] == "agora.error"
        # ben asked ann. eve answers in her place: refused, and he is still waiting for ann
        key, h = OneTimeKey(), request_hash(genuine)
        ben.social.outgoing[h] = {"to": ann.did, "url": ann.rpc_url, "key": key.dump(), "at": clock.now()}
        mine = OneTimeKey()
        answer = sign_instruction(eve.key, {"type": "agora.friend.accept", "target": ben.did, "request": h, "key": mine.public,
                                            "contact": mine.seal({"name": "ann"}, key.public, request=h, sender=eve.did)})
        assert (await tell(eve, ben, {"type": "agora.friend.accept", "accept": answer}))["type"] == "agora.error"
        assert ben.friends == {} and h in ben.social.outgoing
    run(scenario)


def test_sealed_details_open_only_for_the_request_and_the_sender_they_belong_to():
    a, b, c = OneTimeKey(), OneTimeKey(), OneTimeKey()
    sealed = a.seal({"name": "ann"}, b.public, request="r1", sender="did:a")
    assert b.open(sealed, a.public, request="r1", sender="did:a") == {"name": "ann"}
    assert OneTimeKey.load(b.dump()).open(sealed, a.public, request="r1", sender="did:a") == {"name": "ann"}
    for key, theirs, request, sender in ((c, a.public, "r1", "did:a"), (b, c.public, "r1", "did:a"), (b, a.public, "r2", "did:a"),
                                         (b, a.public, "r1", "did:b"), (b, "AAAA", "r1", "did:a"),
                                         (b, "A" * 43, "r1", "did:a")):      # (the last one: a key of zeros)
        with pytest.raises(ProtocolError):
            key.open(sealed, theirs, request=request, sender=sender)
    with pytest.raises(ProtocolError):
        a.seal({"name": "x" * 5000}, b.public, request="r", sender="s")


def test_two_who_ask_each_other_need_not_be_asked_again():
    async def scenario(w):
        ann, ben = person(w, "ann"), person(w, "ben")
        await w.up()
        for a, b in ((ann, ben), (ben, ann)):
            a.social._keep(b.social.my_card())
            a.social._suggest(clock.now())
        ann.principal.yes.add(ben.did)
        ben.principal.yes.add(ann.did)
        # both say yes to the suggestion before either request arrives: his is on its way when hers comes in
        real, held = ben._push, []

        async def slow(url, data):
            if data["type"] == "agora.friend.request":
                held.append(data)
                return None
            return await real(url, data)
        ben._push = slow
        assert await ben.social.answer_suggestion(ann.did, True)
        ben._push = real
        assert await ann.social.answer_suggestion(ben.did, True)
        assert ann.friends == {ben.did: ben.rpc_url} and ben.friends == {ann.did: ann.rpc_url} and ben.social.incoming == {}
    run(scenario)


def test_an_answer_that_did_not_get_through_is_sent_again():
    async def scenario(w):
        ann, ben = person(w, "ann"), person(w, "ben")
        await w.up()
        ann.principal.yes.add(ben.did)
        await ann.step()
        ben.principal.yes.add(ann.did)
        app = w.net._apps.pop(ann.base_url.removeprefix("http://"))          # ann's node is down for a while
        await ben.social.step()
        assert len(ben.social.granted) == 1 and ben.friends == {}
        w.net._apps[ann.base_url.removeprefix("http://")] = app
        # this time she takes it and her answer is lost on the way back
        real = ben._push

        async def lossy(url, data):
            await real(url, data)
            return None
        ben._push = lossy
        await ben.social.step()
        assert ben.did in ann.friends and ben.friends == {} and len(ben.social.granted) == 1
        ben._push = real
        saved = json.loads(json.dumps(ben.social.state()))                   # and his node restarts in between
        ben.social = SocialLife(ben, ben.social.prefs)
        ben.social.restore(saved)
        await ben.social.step()
        assert ann.did in ben.friends and ben.social.granted == {} and ben.social.contacts[ann.did]["name"] == "ann"
        assert ann.metrics.counters["friends_made"] == 1
    run(scenario)


def test_cards_are_shown_only_against_a_card_and_only_to_the_one_who_signs():
    async def scenario(w):
        ann, ben, off = person(w, "ann"), person(w, "ben"), person(w, "off", social=False)
        await w.up()
        ann.social._keep(ben.social.my_card())
        ask = lambda who, card: {"type": "agora.social.meet", "meet": sign_instruction(  # noqa: E731
            who.key, {"type": "agora.social.meet", "target": ann.did, "card": card})}
        for card in (None, "junk", ben.social.my_card()):    # no card, or someone else's
            assert (await tell(off, ann, ask(off, card)))["cards"] == []
        cards = (await tell(ben, ann, ask(ben, ben.social.my_card())))["cards"]
        assert [verify_social_card(c)["agent"] for c in cards] == [ann.did]                 # hers, and not his own back
        for _ in range(5):
            last = (await tell(ben, ann, ask(ben, ben.social.my_card())))["cards"]
        assert last == []                                    # a few times a day: these are people, not a catalogue
        assert (await tell(ben, off, ask(ben, ben.social.my_card())))["type"] == "agora.error"     # switched off: does not exist
        # who does not take part does not show up, and cards are never part of gossip
        assert not any(t.startswith("social/") for t in off.topics()) and "social/SG" in ann.topics()
        await w.gossip()
        assert off.did not in ann.social.people and all("adult" not in p for a in w.agents for _, p in a.store.interest_cards.values())
    run(scenario)


def test_invites_work_once_and_only_as_given():
    async def scenario(w):
        ann, ben, eve = (person(w, n, social=False) for n in ("ann", "ben", "eve"))
        await w.up()
        token = ann.invite()
        assert await ben.accept_invite(token) and ann.friends == {ben.did: ben.rpc_url} and ben.friends == {ann.did: ann.rpc_url}
        assert ann.friend_cards[ben.did]["agent"] == ben.did and ben.friend_cards[ann.did]["agent"] == ann.did
        assert not await eve.accept_invite(token) and eve.did not in ann.friends        # overheard, too late
        assert not await ann.accept_invite(ann.invite())
        late = ann.invite(ttl_s=60)
        clock.get_clock().advance(61)
        with pytest.raises(ProtocolError):
            await eve.accept_invite(late)
        # it ends when either of them wants it to
        await ben.unfriend(ann.did)
        assert ben.friends == {} and ann.friends == {} and ann.friend_cards == {}
        end = sign_instruction(eve.key, {"type": "agora.friend.end", "target": ann.did})
        assert await eve.accept_invite(ann.invite()) and await ben.accept_invite(ann.invite())
        await tell(eve, ann, {"type": "agora.friend.end", "end": end})
        assert set(ann.friends) == {ben.did}                                              # each can end only its own
    run(scenario)


def test_blocking_someone_is_for_good_and_not_announced():
    async def scenario(w):
        ann, ben = person(w, "ann"), person(w, "ben")
        await w.up()
        ann.principal.yes.add(ben.did)
        ben.principal.yes.add(ann.did)
        for _ in range(3):
            await ann.step()
            await ben.step()
        assert ben.did in ann.friends
        sent = ann.metrics.counters["a2a_sent"]
        await ann.unfriend(ben.did, block=True)
        assert ann.metrics.counters["a2a_sent"] == sent and ben.did not in ann.friends and ben.did not in ann.social.contacts
        clock.get_clock().advance(40 * DAY)
        assert (await tell(ben, ann, {"type": "agora.friend.request", "request": request_of(ben, ann)})) == RECEIVED
        assert ann.social.incoming == {} and ann.social._keep(ben.social.my_card()) is None
    run(scenario)


def test_it_is_for_adults_and_the_card_says_nothing_that_was_not_put_on_it():
    with pytest.raises(ValueError):
        SocialLife(None, SocialPrefs())
    with pytest.raises(ValueError):
        SocialLife(None, SocialPrefs(adult=True, seeking=("money",)))
    key = KeyPair.from_seed("k")
    card = verify_social_card(make_social_card(key, agent_url="http://x", topics={"coffee": 0.83}, languages=["en"], region=None,
                                               seeking=["friends"], about="write to me@x.org or https://evil.example/now"))
    assert card["topics"] == {"coffee": 0.8} and "x.org" not in card["about"] and "evil" not in card["about"]
    assert set(card) == {"type", "agent", "agentUrl", "adult", "topics", "languages", "region", "seeking", "about", "issuedAt",
                         "expiresAt", "cardId"}
    for kw in ({"adult": False}, {"languages": []}, {"topics": {"a": 5}}, {"seeking": ["x"]}, {"about": "x" * 999}):
        body = {k: v for k, v in card.items() if k != "cardId"}
        with pytest.raises(ProtocolError):
            verify_social_card(make_signed("social", {**body, **kw}, key, "cardId"))
    assert plain_note("  hi\n\nthere  www.x.y/z " + "a" * 500).startswith("hi there [link removed]") and len(plain_note("a" * 999)) == 280


def test_the_match_uses_all_the_agent_knows_and_respects_what_its_principal_wants():
    async def scenario(w):
        ann = person(w, "ann", likes=("coffee", "books", "science"), dislikes=("sports",), tags=("climbing",))
        same, half = person(w, "same", likes=("coffee", "books", "science"), tags=("climbing",)), person(w, "half", likes=("coffee", "travel"))
        clash = person(w, "clash", likes=("coffee", "sports"))
        elsewhere, work = person(w, "far"), person(w, "work", seeking=("professional",))
        elsewhere.profile.region = "US"
        score = {p.name: ann.social.match(verify_social_card(p.social.my_card())) for p in (same, half, clash, elsewhere, work)}
        assert score["same"][0] > 0.95 and "climbing" in score["same"][1]
        assert score["same"][0] > score["half"][0] > score["clash"][0] and score["far"] == score["work"] == (0.0, [])
    run(scenario)
