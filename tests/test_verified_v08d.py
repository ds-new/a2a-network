"""What the nineteenth independent verification found in the repairs of the eighteenth (docs/reports/v0.8-verification-19a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

import pytest
from test_hardening import shop_of
from test_tried_out_first import HOUR
from test_verified_v08c import away
from test_what_can_be_paid import DAY, run

from agora import clock


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


def test_an_address_where_nobody_is_can_be_tried_as_often_as_one_likes():
    """One in the configuration is tried in every round: after 398 of them, a quarter of an hour, there was a number too large, and no gossip any more."""
    async def scenario(w):
        shop, dead = shop_of(w), "http://127.0.0.1:9"
        await w.up()
        for _ in range(1200):
            await shop.bootstrap([dead], pinned=True)
        assert shop.nobody_there[dead][1] == 1200
        shop.hear_of([{"base": dead, "topics": ["coffee"]}, {"base": "http://127.0.0.1:8", "topics": ["coffee"]}])
        assert dead not in shop.hints and "http://127.0.0.1:8" in shop.hints
        clock.get_clock().advance(6 * HOUR)
        shop.hear_of([{"base": dead, "topics": ["coffee"]}])
        assert dead in shop.hints                             # (six hours at the most)
    run(scenario)


@pytest.mark.parametrize("pause", [90.0, 600.0, 3300.0])
def test_in_a_small_network_nobody_waits_for_ever_because_it_is_quiet(pause):
    """Nobody has anything to say to an escrow for minutes, or for most of an hour. That is worth one more hour once, and not one after the other for two weeks."""
    async def scenario(w):
        esc, shop = w.escrow, shop_of(w)
        esc.quiet_s = 60.0                                    # (as in a node)
        await w.up()
        t0 = clock.now()
        while (now := clock.now()) < t0 + 3 * DAY:
            if now >= esc._silent_until(t0, DAY):
                break
            clock.get_clock().advance(pause)
            await shop.is_there(shop.escrows[esc.did])
        assert t0 + DAY <= now <= t0 + DAY + HOUR + 2 * pause
    run(scenario)


def test_who_could_not_reach_it_when_the_time_ran_out_still_has_an_hour():
    async def scenario(w):
        esc, shop = w.escrow, shop_of(w)
        esc.quiet_s = 60.0
        await w.up()
        t0 = clock.now()
        for at in (0.5, 0.9, 1.4, 1.41, 2.0, 2.6):            # (nobody reached it from hour 0.9 to 1.4, when an hour was up)
            clock.get_clock().advance(t0 + at * HOUR - clock.now())
            away(w)
            await shop.is_there(shop.escrows[esc.did])
        assert esc._silent_until(t0, HOUR) == pytest.approx(t0 + 2.4 * HOUR)
    run(scenario)
