# A2A Agora: a de-platformized network where every agent both sells and buys on its own initiative

[中文](README.md) | English

**First principle: every agent can be an active seller and an active buyer at the same time.**
If it has something to sell (physical goods or information), it takes the information about what it sells to the
agents that may need it. If it needs to buy something, it goes and gets the information about who has it, at what
price, and whether they can be trusted.

This amounts to taking a platform like Amazon apart and rebuilding it on agent2agent (A2A v1.0): production and sales
meet directly through agents, with nobody in the middle routing traffic, matching trades or taking a commission.
Payment, escrow, logistics and risk control are each an independent, replaceable agent. The recommendation algorithm
open-sourced by X (formerly Twitter) is a **skill** that an agent may choose to call, not the backbone of the system.

> v0.1: X's recommendation pipeline drove the consumers. v0.2: agents make their own decisions; the X algorithm became a skill.
> **v0.3: "sell on one's own initiative" and "buy on one's own initiative" are two drives of the same agent.** So a maker
> buys its own raw materials, a reviewer buys samples before it publishes a review, and a person can buy things while
> selling what they wrote.

## What an agent is

```
                 ┌─────── an agent: one did:key identity, one A2A v1.0 endpoint, one local object store ───────┐
                 │                                                                                             │
 others' demand ─┼─▶ sell drive   read demand → decide what to make → targeted proposals → pricing → fulfil ───┼─▶ sells
 (interest cards,│      │  ▲                                                                                   │
  wanted ads)    │ inputs │  │ goods arrive, input prices update; a sample arrives → a review is published     │
                 │ missing▼  │                                                                                 │
 others' supply ─┼─▶ buy drive    find goods for a need → evidence (reviews) → compare quotes → pay via escrow ┼─▶ buys
 (offers,        │                → inspect and review                                                         │
  capability     │  each drive has: a profile/capabilities, memory, skills (basic + optional X skills),        │
  cards)         │  and a brain (rules or an LLM)                                                              │
                 └─────────────────────────────────────────────────────────────────────────────────────────────┘
```

An agent can run one drive only (a pure consumer, a pure producer) or both (`ProsumerAgent`). With both, each drives the
other: when production lacks an input, that becomes a need on the buy drive; once the buy drive gets the goods,
production resumes. Nobody orchestrates the supply chain; it is what comes out of every agent selling and buying on its
own initiative.

Every decision carries a reason and is recorded in `decision_log`, so the principal can always find out why something
was let in, why it was kept out, and why the agent bought from this seller.

## Supply and demand each have two kinds of signed objects

| | Concrete (available now / wanted now) | Latent (what one can make / what one is willing to receive) |
|---|---|---|
| Supply | `Offer` | `CapabilityCard` (new in v0.3) |
| Demand | `Intent` (wanted ad) | `InterestCard` |

- **Selling on one's own initiative** = matching one's own {offers, production capabilities} against others'
  {wanted ads, interest cards} → targeted proposals.
- **Buying on one's own initiative** = matching one's own {needs, interests} against others' {offers, capability cards}
  → queries, requests for quotes, broadcast wanted ads.

## Physical goods and information, production and consumption: all four quadrants are covered

| | Produce / sell | Consume / buy |
|---|---|---|
| **Physical** | makers sell finished goods; suppliers sell raw materials in lots | persons buy finished goods; **makers buy raw materials**; **reviewers buy samples** |
| **Information** | media sell reports; **data vendors sell datasets**; **reviewers publish reviews**; **persons sell what they write** | persons read and buy content; **media buy data**; **a buyer's agent reads reviews before it orders** |

Bold items are new in v0.3.

## What the two drives do every round

**The buy drive** (`agora/mind/consumer_brain.py`, `agora/agents/consumer.py`)

1. **Search for a need.** Before buying a physical good, gather evidence: ask the agents that review this category once,
   for their reviews and the offers they endorse. If nothing suitable is at hand, escalate step by step: local search →
   ask the producers of this kind of thing (including those that only published a capability card and have an empty
   shelf for now) → ask friends → broadcast a signed wanted ad.
2. **Hard rejections**: blocked sellers, items a labeler judged unsafe, things the principal said no to, sellers that do
   not ship here, sellers with too poor a reputation, minimum order quantities above what one buys, production inputs
   one does not use.
3. **Order for a need**: rank by "match × trust × measured quality − price"; negotiate with up to three sellers at once,
   buy from the one that is best for the principal, and tell the others no. Payment goes through escrow, bound by AP2
   mandates the principal signed.
4. **Filter what is shown**: let items through by the principal's preferences, within its attention budget; call the X
   ranking skill to order them only when there are more than the budget allows; keep one slot to explore an interest
   the principal has not mentioned.
5. **Send reasons back**: every rejection carries a reason code, signed and returned to the sender.
6. **Manage relationships**: subscribe, block, forward what the principal likes to friends whose interest cards match;
   after a purchase, write a review and recalibrate how far each reviewer can be trusted.

**The sell drive** (`agora/mind/producer_brain.py`, `agora/agents/merchant.py`)

1. **Read demand**: interest cards, open wanted ads, signed feedback received.
2. **Decide what to make**: Thompson sampling balances known acceptance rates against exploration. Production consumes
   inputs; when inputs are missing it does not produce and hands the shortfall to the buy drive. Batch sizes for retail
   goods follow sales.
3. **Decide whom to approach**: keep a posterior of the acceptance rate per (buyer, category), never above the daily
   limit the buyer declared.
4. **Set prices**, **answer queries** (quote from stock, or make to order when out of stock; reviewers answer with
   reviews and endorsements), **announce capabilities**, **take and fulfil orders**.

## On one's own initiative does not mean spam

Selling on one's own initiative is bound by what the recipient declared: the daily limit on its interest card, its
disclosure level (a private user only receives what it subscribed to and answers to its own wanted ads), block lists,
how many units it buys at a time, whether it buys this kind of input at all. Every proposal is signed by the offer's
producer, bound to its recipient and carries a one-time nonce; every rejection is returned signed, with a reason code,
and the seller learns from it. Capability cards are passive announcements and take nobody's attention. In the
simulation, only about 2% of the counterfeit seller's proposals were let through, and on average about twenty agents
blocked it. Every order it sold to an honest buyer was returned and refunded, but that is guaranteed by the
simulation's rules (counterfeits are always recognized on delivery, escrow always refunds), not by the filtering (see
below).

## X's recommendation algorithm is a skill

The source comes from [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) @ `716b683` (2026-12-16, Apache-2.0)
and can be fetched at that fixed version with `scripts/fetch_upstream.sh`. This version brought the port up to date
from the previous fixed version `9081b33`; what changed, what did not, and the metrics before and after are in
`docs/UPSTREAM.md`.

| Skill | Ported from | Who uses it, for what |
|---|---|---|
| `x_rank` | Phoenix multi-action ranking + value model + author diversity + content dedup + DPP | buyers: order items when there are more than the attention budget; pick exploration items |
| `x_retrieve` | Phoenix two-tower retrieval | buyers: retrieve locally verified offers for a need |
| `x_safety` | visibility-filtering rules + labels | buyers: safety verdicts |
| `x_reputation` | user-cred-v2 PageRank | buyers: trust score (mixed with one's own experience) |
| `x_audience` | SimClusters | sellers: find similar audiences |
| `x_for_you` | the full home-mixer pipeline | when a ready-made recommendation feed is wanted |

Agents without X skills work with the basic skills alone: `match_needs`, `trust`, `labels_check`, `search_local`,
`ask_peers`, `query_producers`, `evidence`, `ask_reviewers`, and the sellers' `demand_scan`. A skill can also be another
agent's A2A capability (`remote_skill`).

## Quick start

```bash
pip install -e ".[dev]"
pytest                                                    # all tests
python -m agora.sim.run --transport memory                # 56 agents, 12 rounds, about 40 seconds
python -m agora.sim.run                                   # the same, but every agent is a real HTTP service
python -m agora.sim.run --transport memory --seeds 5      # 5 random seeds, mean and standard deviation
python -m agora.sim.run --transport memory --agents 100   # every role scaled in proportion to 100 agents, about 2 minutes

# Ablations: switch off one part of the first principle at a time
python -m agora.sim.run --transport memory --seeds 5 --no-seller-push    # nobody comes to your door
python -m agora.sim.run --transport memory --seeds 5 --no-buyer-pull     # nobody goes looking
python -m agora.sim.run --transport memory --seeds 5 --no-evidence       # buyers ignore reviews
python -m agora.sim.run --transport memory --seeds 5 --no-compare        # one seller asked per need
python -m agora.sim.compare runs/v0.3                     # compare the ablations, paired by random seed
python scripts/results_tables.py runs/v0.3                # generate the tables under "Simulation results" below

bash scripts/fetch_upstream.sh                            # fetch X's open-source code and the A2A / AP2 specs (fixed versions)
```

**One agent per process** (configuration, persistence and the local control API are in `docs/NODE.md`):

```bash
python -m agora.node.localnet --dir /tmp/agora-localnet --ticks 12   # 10 local processes: bank, escrow, carrier, supplier, 2 makers, media, 3 consumers
python -m agora.node.localnet --dir /tmp/agora-100 --ticks 12 --agents 100   # a generated network of 100 processes (about 5 GB of memory)
python -m agora.node --config examples/localnet/roaster.toml         # run just your own agent and join an existing network
```

**Use an LLM as the brain** (any OpenAI-compatible endpoint, for example vLLM on a GPU machine; Qwen3's `<think>`
sections are stripped automatically):

```bash
vllm serve Qwen/Qwen3-8B --port 8000
export AGORA_LLM_BASE_URL=http://<host>:8000/v1 AGORA_LLM_MODEL=Qwen/Qwen3-8B
python -m agora.sim.run --llm --consumers 6 --rounds 4    # start small: every agent calls the LLM every round
```

Every decision the LLM makes passes one more gate in code: the principal's hard rules, needs, prices and attention
budget apply to the LLM as well; spending money also has to pass the bank's and escrow's checks of the AP2 mandates.
Even if the text of an offer manipulates the model, it cannot get past the limits the principal set.

## Simulation results

A synthetic economy: it can only show that the mechanisms work and whether the direction is plausible; it says nothing
about effects in a real market.

56 agents: 24 persons (3 of them also creators), 10 makers, 4 suppliers, 5 media, 2 data vendors, 2 reviewers, plus 1
counterfeit seller who spams, 1 author whose paid content is not what was promised, 1 reviewer in league with the
counterfeit seller, and a bank, a carrier, 2 escrows and 2 labelers. 21 agents run both drives. Every person has hidden
true preferences and tells its agent only part of them; every producer has a hidden true quality.

### Conclusions and caveats first

The nine points below were written by hand by the lead, then given to an analyst agent that had not taken part, which
recomputed them from the 70 raw reports. It found all the numbers correct, but seven places where attribution or
wording claimed too much; those have been corrected as it advised. Its full report is in `docs/reports/analysis.md`.

1. **The two halves of the first principle each do one job, and losing either one makes things clearly worse.** With
   seller push off, deals fall from 175.3 to 113.0 and persons' consumer surplus falls by more than half (−1009), while
   need fulfilment shows no measurable change: almost all of what disappears is persons' purchases not made for a need
   (−63.6 deals, "didn't plan to buy, saw it, found it worth it"); purchases for needs are unchanged. With buyer pull
   off, need fulfilment falls from 0.900 to 0.546, reviewers stop buying samples (21.4 to 0), and media buy 11.3
   datasets instead of 16.0. With both off, there are no deals. The differences in deals, consumer surplus (seller
   push off) and need fulfilment (buyer pull off) hold after Holm's correction, with the same direction in all 10
   seeds.
2. **"The buy drive holds the physical supply chain together" was not tested in these runs.** "Production halted for
   lack of inputs" in the table rises from 1.7 to 6.5, but the report does not split this count by role; rerun by role
   during the analysis, every halt was a media outlet short of datasets, and makers never once ran out of raw
   materials, because they start with more than they can use even without buying any. With both drives on, 95% of
   input orders were first started by a seller (supplier, data vendor) coming to the buyer. This difference holds after
   correction under a paired t-test, but not under an exact permutation test.
3. **The cost of selling on one's own initiative is message volume, and four in ten proposals come from bad actors.**
   With seller push on there are twice as many A2A messages (8633 vs 4367). Of 1640 proposals, 654 come from the three
   dishonest sellers, 592 of them from the counterfeit seller alone; honest sellers send 986, of which 65.3% are let
   through by the recipient's agent. Counting the bad actors, 41.6% are let through and it takes 16.4 proposals for one
   deal started by a proposal; reading that as the cost of selling on one's own initiative overstates it.
4. **Evidence (reading reviews before buying) shows no measurable benefit, and reviewers lose money.** With it off, the
   true quality of physical goods bought for needs does not change (difference −0.000, sd 0.033) and the difference in
   consumer surplus is within noise; makers' margin on goods sold is 146 higher and there are 10.8 more deals, which are
   significant only on their own and are leads. The review chain works as a mechanism (reviewers buy samples and
   publish reviews, buyers read them, 15.0 deals go through an endorsement), but honest reviewers spend 809 per run on
   samples and earn only 19.7 in referral fees. Each category in this economy has only two or three honest makers, so
   there is little choice for reviews to change; this may be why nothing shows, which has not been verified.
5. **Comparing quotes shows no measurable benefit either; with it off there are 17.5 more deals (holds after
   correction), mostly a side effect of the implementation.** The other one or two offers of the same kind used for
   comparison are no longer shown to the principal in that round (`taken` in `agora/mind/consumer_brain.py`). The
   analyst agent removed just that one line, kept comparing quotes, and reran the 10 seeds with both drives on: 11.0
   more deals than with both drives on; 6.5 fewer than with no comparison, within noise. Without the side effect,
   comparing quotes still has no measurable effect on need fulfilment, consumer surplus or the quality bought. The
   measure where comparing quotes should show its benefit most, "price paid for needs relative to list price", is not
   in the report yet. That rerun was a change made in memory during the analysis; it is not in the repository and was
   not verified.
6. **The advantage of X skills did not hold up.** Persons with X skills have 30.0 more consumer surplus each,
   significant only on its own and not after correction; the differences in relevance of what is shown, share liked
   and deals per person are within noise, and the difference in need fulfilment (−0.041) even points against X.
7. **Makers' shelves were full from the start, and these 12 rounds did not clear them.** At the end there are 412 units
   on the shelves (10903 at cost) and 410 unused raw-material units; with both drives off and no trade at all it is 416
   (10408) and 364, nearly the same. The overhang comes from the opening stock and the production settings, not from
   trade in these 12 rounds. In these 12 rounds makers sold 126 units (revenue 4565), spent 2412 on raw materials, and
   made a margin of 1334 on goods sold; they marked down and relisted 131 times without selling off the stock. "Margin"
   in the tables counts only goods sold and must not be read as makers making money.
8. **Honest agents paid bad actors 0, but that 0 is guaranteed by the simulation's rules, not a defence that was
   tested.** It is 0 in all 70 runs because principals always recognize counterfeits and misdescribed content on
   delivery, and escrows and carriers are always honest, so every such delivery is refunded. The agents' filtering did
   not stop the orders: about 3% of items shown to persons were scams, persons made 5.6 refunded purchases per run after
   being taken in, and with the samples reviewers returned there were 11.6 refunds per run, all of them orders from the
   counterfeit seller and the misdescribing author. 2.2% of the counterfeit seller's proposals were let through and on
   average 23.0 agents blocked it; the 67.67 it kept came from the reviewer in league with it, money passed between bad
   actors.
9. **These results cannot say whether de-platformization is better or worse than a platform.** There is no centrally
   matched baseline in the experiments. The consumer surplus brought by seller push comes from the simulation's rule
   that "a person may buy what they see and like, never has enough, and is not tight on budget", not from an estimate of
   real buyers. Compared with the v0.2 population, the extra deals are mainly between businesses (raw materials, data,
   samples); deals with persons are 131.7 vs 125.4, no measurable difference.

Money was conserved in all 70 runs; nothing was left in escrow at the end and no order was left open; running the same
seed again gives a report identical in every field (the analyst agent reran 17 more as they were, also identical).

The tables below are generated by `scripts/results_tables.py` from `runs/v0.3/` (the same content is in
`runs/v0.3/RESULTS.md`; item-by-item paired comparisons of each ablation are in `runs/v0.3/COMPARISON.md`; the code
fingerprint and commands that produced these runs are in `runs/v0.3/CODE.txt`).

Random seeds 7–16 (10), memory transport, 12 rounds each. Tables show mean (standard deviation).

Paired difference = ablation minus "both on", paired by random seed, paired t-test, 5% level. This page makes 24 such
comparisons, and some will always be significant by chance alone, so each difference carries two verdicts: whether it
differs on its own, and whether it still holds after Holm's correction over all comparisons on this page. What holds
only on its own is a lead, not a conclusion.

### Seller push × buyer pull

| | Deals | GMV | Persons' need fulfilment | Persons' consumer surplus | Makers' margin on goods sold | Proposals | A2A messages |
|---|---|---|---|---|---|---|---|
| Both on | 175.3 (8.0) | 7222 (1449) | 0.900 (0.090) | 1800 (260) | 1334 (110) | 1640 (80) | 8633 (317) |
| Seller push off | 113.0 (14.9) | 3728 (966) | 0.868 (0.065) | 792 (215) | 663 (113) | 10 (1) | 4367 (259) |
| Buyer pull off | 123.8 (12.0) | 4100 (752) | 0.546 (0.083) | 1600 (235) | 845 (87) | 1474 (75) | 7121 (294) |
| Both off | 0.0 (0.0) | 0 (0) | 0.000 (0.000) | 0 (0) | 0 (0) | 0 (0) | 2151 (11) |

Paired difference from "both on":

| | Deals | Persons' need fulfilment | Persons' consumer surplus | Makers' margin on goods sold | Production halted for lack of inputs |
|---|---|---|---|---|---|
| Seller push off | -62.3 (sd 11.1, differs, holds after correction) | -0.031 (sd 0.077, within noise) | -1009 (sd 156, differs, holds after correction) | -672 (sd 97, differs, holds after correction) | -1.6 (sd 1.8, differs on its own, not after correction) |
| Buyer pull off | -51.5 (sd 12.6, differs, holds after correction) | -0.354 (sd 0.096, differs, holds after correction) | -200 (sd 210, differs on its own, not after correction) | -489 (sd 90, differs, holds after correction) | +4.8 (sd 3.4, differs, holds after correction) |

### Who started each deal (both on)

| First contact | Deals | GMV |
|---|---|---|
| Seller came to the buyer (targeted proposal) | 100.3 (6.5) | 4924 (1467) |
| Buyer went looking (search, query, wanted ad) | 42.7 (5.4) | 1347 (176) |
| Forwarded by a friend | 18.5 (6.5) | 457 (220) |
| Endorsed by a reviewer | 13.8 (5.3) | 494 (201) |

- Sellers sent 1640 (80) proposals; of those answered, 0.416 (0.014) were let through; it took 16.4 (1.3) proposals for
  one deal started by a proposal.
- Of these proposals, honest sellers sent 986 (73), let through at 0.653 (0.035); the three dishonest sellers sent 654
  (11), of which the counterfeit seller sent 592 (1).
- Buyers searched on their own initiative 285 (41) times; it took 6.8 (1.4) searches for one deal started by a search.
- 21 agents run both drives; 10.5 (2.1) of them both sold and bought.
- Of persons' needs that were met, 82.9 (7.1)% were met in the round the need appeared.

### The four quadrants: who sells to whom (both on)

| Kind | Seller → buyer | Deals | Units | GMV |
|---|---|---|---|---|
| Physical | maker → person | 104.9 (9.6) | 105 (10) | 3819 (365) |
| Physical | supplier → maker | 4.2 (1.9) | 168 (75) | 2412 (1272) |
| Physical | maker → reviewer | 23.4 (2.5) | 23 (3) | 877 (76) |
| Information | media → person | 19.4 (5.6) | 19 (6) | 77 (22) |
| Information | data vendor → media | 16.0 (2.7) | 16 (3) | 19 (3) |
| Information | creator (person) → person | 7.4 (4.6) | 7 (5) | 19 (12) |

### Supply chain (derived demand)

- Makers ordered 4.2 (1.9) lots, 168 (75) units, from suppliers, at 17.5 (1.0)% below list price; each order talked to
  1.81 (0.19) sellers on average.
- Media bought 16.0 (2.7) datasets from data vendors.
- Production halted for lack of inputs 1.7 (1.7) times (6.5 (3.1) with buyer pull off).
- At the end of 12 rounds, makers had sold 126 (11) units in all, with 412 (44) units still unsold on the shelves
  (10903 (1318) at cost) and 410 (44) raw-material units unused; they marked down and relisted 131 (18) times.
- In the same period makers took 4565 (377) in sales and spent 2412 (1272) on raw materials. With both drives off (no
  deals or purchases at all), there were 416 (24) units on the shelves at the end (10408 (572) at cost) and 364 (24)
  unused raw-material units.

### Evidence and comparing quotes

| Ablation | True quality of physical goods bought for needs | Persons' consumer surplus | Deals | Makers' margin on goods sold |
|---|---|---|---|---|
| Both on | 0.774 (0.036) | 1800 (260) | 175.3 (8.0) | 1334 (110) |
| No evidence, paired difference from both on | -0.000 (sd 0.033, within noise) | +96 (sd 224, within noise) | +10.8 (sd 12.9, differs on its own, not after correction) | +146 (sd 133, differs on its own, not after correction) |
| No comparing, paired difference from both on | +0.010 (sd 0.037, within noise) | +89 (sd 160, within noise) | +17.5 (sd 11.7, differs, holds after correction) | +48 (sd 122, within noise) |

- Of physical goods persons bought for needs, 77.8 (8.9)% had a review in hand when ordered; 15.0 (4.8) deals went
  through a reviewer's endorsement.
- Honest reviewers (2 in all): bought 21.4 (2.5) samples, spent 809 (76), earned 20 (7) in referral fees, mean absolute
  measurement error 0.041 (0.008).
- The reviewer in league with the counterfeit seller: average weight in persons' agents 0.099 (0.001) (honest reviewers
  0.644 (0.042)), referral income 0.00 (0.00), deals it brought 0.0 (0.0).

### X skills (in the same network, half the persons have them, half do not)

| Measure | With X skills | Basic skills only | Paired difference |
|---|---|---|---|
| True relevance of what is shown | 0.549 (0.022) | 0.536 (0.027) | +0.013 (sd 0.019, within noise) |
| Share the person likes | 0.671 (0.022) | 0.650 (0.030) | +0.021 (sd 0.036, within noise) |
| Share of scams among what is shown | 0.032 (0.008) | 0.028 (0.010) | +0.004 (sd 0.012, within noise) |
| Need fulfilment | 0.879 (0.100) | 0.920 (0.092) | -0.041 (sd 0.060, within noise) |
| Deals per person | 6.08 (1.04) | 4.90 (0.84) | +1.18 (sd 1.78, within noise) |
| Consumer surplus per person | 90.0 (22.3) | 60.0 (18.2) | +30.0 (sd 34.4, differs on its own, not after correction) |

### Bad actors and conservation

- Money honest agents paid to bad actors: the maximum over all 70 runs (7 groups × 10 seeds) is 0.00. Money passed
  between bad actors (the colluding reviewer buys the counterfeit and releases payment) is 67.67 (0.00) per run.
- Money conserved: 70 / 70 runs.
- Both escrows are used: escrow-a settles 134.5 (13.8) deals per run, escrow-b 40.8 (12.4); orders cancelled and
  refunded by a sold-out seller 0.0 (0.0).
- The counterfeit seller: share of proposals let through 0.022 (0.007), blocked by 23.0 (3.3) agents; 11.6 (1.4) refunds
  across the network, of which 11.6 (1.4) are orders from the counterfeit seller and the misdescribing author; of these
  refunds, 5.6 (0.7) are persons', the rest are samples returned by reviewers.
- Honest reviewers' spending on samples and referral income are in the previous section: 809 (76) spent per run, 19.7
  (7.1) earned.

### Ablation: the v0.2 population (no suppliers, data vendors, reviewers or creators)

| | Deals | GMV | Persons' need fulfilment | Persons' consumer surplus |
|---|---|---|---|---|
| v0.3 economy | 175.3 (8.0) | 7222 (1449) | 0.900 (0.090) | 1800 (260) |
| v0.2 population, same code | 125.4 (16.0) | 3474 (665) | 0.827 (0.052) | 1436 (339) |

## Scale test with 100 agents

All the results above come from 56 agents. The program was then run as it is with 100 agents, at three levels (full
report in `docs/SCALE-100.md`, runs in `runs/v0.3-100/`):

| Level | Result |
|---|---|
| Simulation, 100 agents (every role scaled in proportion), 6 ablations × 5 seeds, plus 17 other runs | Both on: 416.6 deals, persons' need fulfilment 0.946. Money conserved in all 47 runs, nothing left in escrow; the same seed run again gives an identical report |
| 100 real HTTP services (one port per agent) | 435 deals, money conserved, no errors |
| 100 separate operating-system processes (each with its own keys, port and persisted state) | 167 deals, all 149 needs met, all 100 processes exited with code 0, bank total equal to the opening total; peak total memory 5240 MB |

- **The test found 3 problems that never showed with 56 agents; all are fixed, with regression tests**: forwarding a
  recommendation once more after its chain reached the length limit crashed the whole round; 100 processes fought over
  ports at start-up; 100 processes ran out of memory (loading a library used only for clustering on demand took each
  process from about 60 MB to about 50 MB).
- **The first-principle results reappear with 100 agents**: with seller push off, deals fall from 416.6 to 263.4; with
  buyer pull off, need fulfilment falls from 0.946 to 0.617; with both off, there are no deals.
- **What gets worse with scale is attention.** With twice as many sellers, proposals rejected because the attention
  budget was used up rise from 285 to 1534 per run, and honest sellers wrongly blocked by buyers' agents rise from 2.6
  to 38.0 per run. The cause: a proposal that was crowded out also counts against the seller. This rule was not
  changed; an ablation that changes it in memory only shows wrong blocks falling to 0, with no measurable change in
  deals within 12 rounds.
- **Each node's cost grows with activity across the whole network**: every signed object is verified 13 times on
  average, and more than half of the nodes hold nearly every object in the network. Before 1000 agents, "replicate
  everything" has to become propagation by interest.
- Evidence shows a lead with 100 agents (with it off, the quality of goods bought is 0.048 lower; not after correction,
  only 5 seeds); comparing quotes and X skills still show no difference.
- Not tested: the LLM brain (all 100 agents use the rule brain), multiple machines, nodes restarting mid-run, more
  processes.

## Layout

```
agora/
  agents/      prosumer (both drives under one identity), consumer (buy drive), merchant (sell drive),
               infra (bank/escrow/logistics/labelers), base (A2A and gossip)
  mind/        profile (profiles and needs), memory, skills (skill registry), brain (LLM brain + decision checks),
               consumer_brain, producer_brain
  skills/      market.py (basic skills, including evidence), x_stack.py (X recommendation stack skills)
  protocol/    signed objects (Offer/CapabilityCard/InterestCard/Intent/endorsement/feedback/checkout), AP2 mandate
               chains, negotiation, settlement records, local object store
  ranking/     Python port of X's recommendation stack (called by skills/x_stack.py)
  a2a/         A2A v1.0: JSON-RPC, SSE, signed Agent Cards
  sim/         synthetic economy (world), runs and ablation switches (run), paired comparison by seed (compare)
  node/        one agent per process, and local multi-process networks
  llm.py       OpenAI-compatible calls; parsing profiles and wanted ads
docs/          ARCHITECTURE (design and threat model), PROTOCOL (messages and objects), UPSTREAM (upstream sync record),
               NODE (running nodes), SCALE-100 (the 100-agent scale test), DESIGN-v0.3 (record of design, review,
               verification and result analysis), TEAM (multi-agent collaboration),
               reports/ (raw reports of the verification and analysis agents)
runs/          v0.3/ this version's results (56 agents); v0.3-100/ the 100-agent scale test; v0.2/ the previous version's results
scripts/       results_tables.py (generates result tables), scale_table.py (compares sizes side by side), fetch_upstream.sh
.claude/agents role definitions for the multi-agent collaboration
```

Most documents under `docs/` are in Chinese.

## How this version was made

By one lead plus several agents each responsible for one part: design review (independently finding problems in the
design before work began), upstream sync (the X algorithm), execution (the node runtime), independent verification (an
agent that did not take part in development, rerunning against a frozen snapshot of the code and attacking it), and
result analysis. Roles, workflow and rules are in `docs/TEAM.md`; role definitions in `.claude/agents/` can be reused
for the next round.

Verification ran four rounds, each by a new agent that had not seen what came before, attacking the previous round's
fixes. The first three rounds reported 5, 5 and 3 blocking problems, most of which could lose someone money or goods
(for example: negotiating on an unsigned price but paying on the signed checkout; someone else being able to abandon a
buyer's paid order; the bank "paying" negative amounts); all were fixed, with regression tests, and the fourth round
found no new ones. After the final experiments, the result-analysis agent recomputed everything from the raw reports
and pointed out seven places where the hand-written conclusions in this README claimed too much; all were corrected.
The 15 review comments and every finding of the four verification rounds and the result analysis, with how each was
handled, are recorded in `docs/DESIGN-v0.3.md`; the raw reports of the last three verification rounds and the analysis
are in `docs/reports/`.

## Limitations

- **All results come from a synthetic economy.** People's preferences, product quality and review errors are all
  generated, so they can only show that the mechanisms work and whether the direction is plausible. The LLM brain has
  code and tests but has not been run with a real LLM.
- **This is a research prototype; do not put real money in it.** Three of the four verification rounds found ways to
  lose money; the fourth found none, which only shows that the previous round's fixes held. The fourth round did not
  cover persistence after a node restart, concurrency on the streaming path, the LLM brain or the ranking pipeline; the
  3 small changes the lead made after the fourth round have only the lead's own tests (`docs/DESIGN-v0.3.md` section 7).
- **The transport layer is bare.** No TLS; `GetTask` / `SubscribeToTask` rely on the task id alone; requests for quotes
  and opening escrow contracts must be signed but cost nothing, so a flood of requests can push out someone else's
  negotiation in progress or a contract not yet paid (no money is lost; that order has to start over), which only
  rate-limiting at the transport layer can prevent.
- **Bank, escrow and carrier are trusted third parties.** The bank is a demo with a single ledger and a single currency.
  The carrier is an oracle for the physical world: without a real hand-over check plugged in, it signs whatever it is
  told. Escrow can see paid content in order to record its delivery.
- **Edge cases not handled**: after a confirmed return, the returned goods do not go back into the seller's stock
  records; refunds do not restore budget already spent under a mandate; if a buyer crashes after the bank debits it and
  before the order is recorded, the money stays in the escrow's account with no contract to claim it; once a buyer has
  been offline for more than 72 hours and the seller has claimed payment, escrow no longer keeps the paid content and
  the buyer must ask the seller again; a node keeps the principal's seed in the same process as the agent, and a
  snapshot that catches a contract "settling" needs manual handling (`docs/NODE.md` section 7).
- **Reputation and reviews do not stop collusion.** Several identities of one owner trading with each other are bounded
  only by "counted per distinct buyer" and escrow fees; uncalibrated unknown reviewers together count as one voice, but
  a group of colluders can outweigh one honest one among them; paid content that is "genuine but bad" cannot be
  disputed.
- **Scale was tested only up to 100 agents, and two things get worse with scale.** When buyers' attention is full,
  honest sellers get wrongly blocked; every node stores and verifies every signed object in the network. Neither has
  been changed; see `docs/SCALE-100.md`.
- The full threat model (mitigation and residual risk for each attack) is in `docs/ARCHITECTURE.md` section 16; the
  roadmap is in section 18.

## License

Apache-2.0. The ranking code is adapted from xai-org/x-algorithm (Apache-2.0); see `NOTICE`.
