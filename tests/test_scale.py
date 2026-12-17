"""What only showed once the economy was run with a hundred agents.

  * a recommendation that has been passed on as often as a chain may be long stops there; it does not end
    the tick of the agent that would have passed it on once more.
"""

from test_hardening import shop_of
from test_prosumer import run

from agora.protocol.schema import MAX_ENDORSEMENT_DEPTH, make_endorsement, verify_offer
from agora.ranking.pipeline import Candidate


def test_a_recommendation_at_the_depth_limit_stops_instead_of_ending_the_tick():
    async def scenario(w):
        shop = shop_of(w)
        people = [w.person(f"p{i}", ["coffee"]) for i in range(MAX_ENDORSEMENT_DEPTH + 2)]
        await w.up()
        tok = await shop.produce("coffee")
        offer = verify_offer(tok)
        last, nxt = people[-2], people[-1]           # the agent holding the recommendation, and a friend who wants it
        assert await last.befriend(nxt.did, nxt.rpc_url) and await nxt.befriend(last.did, last.rpc_url)
        await nxt.share_card()

        def chain(n):                                # a recommendation that has gone through n agents
            token = make_endorsement(people[0].key, offer_token=tok)
            for person in people[1:n]:
                token = make_endorsement(person.key, offer_token=tok, parent=token)
            return Candidate(offer["offerId"], tok, offer, "friend", in_network=True,
                             endorsers=[x.did for x in people[:n]], endorsement_token=token)

        assert await last.forward(chain(MAX_ENDORSEMENT_DEPTH - 1)) == 1     # one below the limit: passed on
        assert [c.source for c in nxt.queue] == ["friend"]
        assert len(nxt.queue[0].endorsers) == MAX_ENDORSEMENT_DEPTH
        assert await last.forward(chain(MAX_ENDORSEMENT_DEPTH)) == 0         # at the limit: it stops, nothing raised
        assert last.metrics.counters["forwards_at_depth_limit"] == 1 and len(nxt.queue) == 1
    run(scenario)
