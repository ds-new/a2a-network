# A2A Agora: production and sales meet through agents, without a platform

[中文](README.md) | English

**First principle: every agent can be an active seller and an active buyer at the same time.**
With something to sell (goods or information), it takes the news of it to the agents that may want it; with something to
buy, it goes and finds out who has it, what it costs and whether they can be trusted.

It is what you get when you take a platform like Amazon apart and rebuild it on agent2agent (A2A v1.0): nobody hands out
traffic, matches buyers with sellers, or takes a commission. Payment, escrow, delivery and labelling are agents of their
own that can be replaced. The recommendation algorithm that X (formerly Twitter) published is a set of skills an agent
may use, not the skeleton. The same network carries information, produced and consumed, and lets people meet.

## Sit in it first

```bash
pip install -e ".[dev]"
python -m agora.node.localnet --dir /tmp/agora-me --with-me
```

This starts 11 separate processes on your machine: a bank, an escrow, a carrier, a supplier, a few shops, a few people,
and **your agent**. The terminal prints an address; open it and you have your page. You buy and sell on it:

![The principal's page: tea that has arrived and waits for a yes, people you may get along with, things found for you; below them what was bought and what was sold](docs/img/page.en.png)

**Buying.** Say what you want and what you would pay at most (try: oolong tea leaves, category tea, up to 22). Your agent looks
for it, asks several sellers for a price, pays into escrow, and when the parcel is there you say whether you keep it or send it
back. It also looks for a few things you did not ask for and may like; what does not suit you is turned away, with the reason.

**Selling.** It watches out for you as well: **what others ask for and you do not have on offer** is listed at the bottom of the
page. In the demo bob looks for a coffee grinder and alice for a hiking route. Press "I have this", say what it is and what it
costs, and your agent takes it to the one who asked, at once; a few seconds later it is sold.

<img src="docs/img/sell.en.png" alt="The selling side of the page: three things people ask for, and the form to put something on offer for one of them" width="330">

Ctrl-C ends it and checks the books.

To see whether business goes on when one of them stops, add `--spare --down escrow`: two banks, two escrows and two carriers are started, the first escrow is
stopped half way, and the orders after that go through the second.

## Connect Claude

People say "a frying pan for an induction hob, no Teflon". A program that cannot read sees "pan". Put your API key into the
environment variable `ANTHROPIC_API_KEY`, and try it in the demo first; ask for something in words of your own:

```bash
python -m agora.node.localnet --dir /tmp/agora-claude --claude
```

It asks Claude one question before it starts anything: if the key is wrong, the credit used up or the way there closed, it says so at once.
For a node of your own, put two lines into its configuration:

```toml
[model]
provider = "anthropic"        # claude-sonnet-5-5, unless you say another name
```

It has one job: to read every offer and say which of them is what you asked for; and if you sell, which of your things is what
others ask for. Price limits, whom to trust and whether to pay stay with the code and with you. It sees your own words, not
what you would pay at most and not what you like. A model on your own machine (vLLM and others) can be connected too, see
[docs/NODE.md](docs/NODE.md) (Chinese). It also works without one: then it puts before you what
comes closest, and you decide.

If you sell, it can also **make to order**: say in your configuration what kind of thing you make, which choices there are and how many
days it takes (`[[sell.line]]`). When somebody asks for something that is not on your shelf, it reads the request, picks from your choices
the one thing that is asked for, and goes to their door with an offer; work begins when the money is in escrow, and the thing is sent when
it is ready. If it cannot be put together from your choices, nothing is offered. For Opus, write `name = "claude-opus-5-6"`.

### Check it with your own key

Every "real model" result in this repository was answered by sub-agents in batches, not over the API. To check it yourself, with your own key:

```bash
export ANTHROPIC_API_KEY=your-key
python -m agora.ask_again runs/v0.6/final/week-reads-to-order/seed28
```

Without `--yes` it **sends nothing at all**: it prints how many cases there are and what they would cost. Then:

```bash
python -m agora.ask_again runs/v0.6/final/week-reads-to-order/seed28 --yes --model claude-opus-5-6
```

It sends the recorded cases to the API as they were and compares the answer of the time with the answer now: how many agree, how many do
not, and each one that does not. Answers are kept in the file given by `--out`, so a stopped run goes on from where it was. The records that
can be checked: `runs/v0.6/final/*/seed*` (v0.6's two weeks and the made-to-order cases), `runs/v0.7/week-reads`, `runs/v0.7/week-decides`,
`runs/v0.8/week-reads`.
Cases that go on from another are left out (their answer depends on the one before, so asking them alone means nothing); the command says how
many it skipped.

## v0.8: a market that lasts four weeks

The owner's request was "do not build a training environment, go on improving the a2a network". The numbers are in
[runs/v0.8/RESULTS.en.md](runs/v0.8/RESULTS.en.md), the record is in [docs/DESIGN-v0.8.md](docs/DESIGN-v0.8.md) (Chinese), and the reports of the independent
verifications are in [docs/reports/](docs/reports/), as they were written.

**1. Every number published before was from the first week, and in the simulation of the time the market had stopped by the fourth.** Run v0.7 on as it
was, and the share of requests that are met falls from nine in ten in the first week to one in four in the fourth. Most of that was the simulation's
fault: persons were paid once, when their account was opened; cards ran out after three days and nobody renewed them; what was said to take three days
was there the moment it was paid. With that put right, v0.7's ways last four weeks as well. So all comparisons were made again, each in the
same corrected simulation, on seeds that were not used during development.

**2. Against the ways of v0.7: 12% more value created, 70% less money for cheats, 40% less stock lying on shelves; as many requests met.**

<!-- table: v08-main -->
(10 seeds: 201, 202, 203, 204, 205, 206, 207, 208, 209, 210)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.781 | 0.782 | -0.000 | -0.013 … +0.013 | 0.941 |
|   week 1 | 0.837 | 0.834 | +0.002 | -0.026 … +0.030 | 0.861 |
|   week 4 | 0.726 | 0.726 | +0.000 | -0.052 … +0.052 | 1.000 |
|   goods only (all weeks) | 0.673 | 0.655 | +0.018 | -0.019 … +0.055 | 0.293 |
| value created (all weeks) | 5822.9 | 5217.4 | +605.6 | +390.5 … +820.6 | 0.002 |
|   to persons (all weeks) | 2436.1 | 1839.3 | +596.9 | +373.9 … +819.9 | 0.002 |
|   to sellers (all weeks) | 3291.9 | 3287.9 | +4.0 | -85.7 … +93.7 | 0.926 |
|     honest sellers' margin | 3286.2 | 3003.3 | +282.9 | +201.6 … +364.3 | 0.002 |
|     cheats' margin | 100.6 | 374.8 | -274.3 | -338.2 … -210.4 | 0.002 |
| on the shelves at the end, at cost | 1835.7 | 3050.8 | -1215.1 | -1395.8 … -1034.3 | 0.002 |
| counterfeits paid for | 6.6 | 23.8 | -17.2 | -20.7 … -13.7 | 0.002 |
| share of what persons spend that goes to cheats | 0.025 | 0.091 | -0.067 | -0.080 … -0.053 | 0.002 |
<!-- /table -->

All of the additional value goes to those who buy. Six tenths of it comes from 26 more things bought from honest sellers, all of them seen while looking
around, because what lies on a shelf is no longer five of a kind; three tenths come from 17 fewer fakes that are kept. What was changed in makers and what was changed in
buyers each account for about half; the makers' half rests on an assumption, that a batch of five different ones costs no more than five of a kind. If it does, the advantage is
gone (see "What these results do not show"). Sellers in all get the same, but not the same ones: cheats earn 274 less, honest sellers 283 more.

It has two costs. Every agent sends 5% more messages; and who buys more while looking around gets more things that are broken on arrival: honest sellers are
blocked by somebody 7 times in the four weeks, and were 3 times before.

No more requests are met. In two of the seeds the 60 requests for goods that were not met were looked at one by one: 55 of them nobody could have met, more than half
because no maker sends such things to that place; those that the agents should have managed are 5, and 13 with the ways of v0.7.

**3. What was changed:**

- **An agent knows what it can still spend.** It used to bargain and to order when the budget was gone, and the bank turned it down in the end; now it
  keeps its own ledger, leaves alone what it cannot pay, and looks again when there is money. To others it only names round sums, from which nobody can tell
  how much its principal has left.
- **A request does not get stuck in one place.** An offer whose price would not come down, a seller who was away, one who took the money and cancelled: each
  used to stand in the way of all others. Now the next one is asked in the same round, and if there is none, the request goes out again. When
  somebody has cost a buyer time and brought nothing, sellers with customers of their own come first after that, and strangers later.
- **What comes from somebody new is tried for two and a half days before it is paid out.** The protocol always had that time; the agents just said "all is well"
  at once. If it turns out to be a counterfeit in these days, it goes back and the money comes back.
- **Whoever is sold out says so, and so does whoever cannot make it any more.** Until now an offer stayed on the network for a week after the last piece was gone.
- **A maker makes a batch of one line in which all sizes and colours are different.** Five different things sell better than five of a kind (and are taken here to
  cost the same); the shelf is filled up when there is less than a week's sale on it.
- **Time is real.** What has been paid is "being made" first and is sent when it is ready; a request can say by when; and waiting takes something off what it is
  worth.

**4. One stops, and business goes on.** Escrow, bank and carrier used to be single points of failure. Now there can be several of each, and if one is away
another is used. Two weeks of the market with two of each; in the second week one after the other is away for two days:

<!-- table: v08-away -->
(sums over 5 seeds: 201, 202, 203, 204, 205)

|  | all there | three were away; others are used | three were away; they are waited for (as in v0.7) |
|---|---|---|---|
| an escrow away (days 8 and 9): things ordered by persons, and kept | 263 | 259 | 61 |
|   requests met within a day | 89 / 139 (64%) | 85 / 136 (62%) | 39 / 149 (26%) |
| a bank away (days 10 and 11): things ordered by persons, and kept | 241 | 261 | 49 |
|   requests met within a day | 95 / 139 (68%) | 94 / 141 (67%) | 48 / 167 (29%) |
| a carrier away (days 12 and 13), goods only: things ordered by persons, and kept | 76 | 83 | 37 |
|   requests met within a day | 21 / 49 (43%) | 22 / 48 (46%) | 6 / 48 (12%) |
| value created in the two weeks (mean of the seeds) | 2971 | 3005 | 2489 |
<!-- /table -->

With another way to go, two weeks in which three of them were away cannot be told from two weeks in which none was; for those who wait, business in these days falls by half to four
fifths, and the value of the two weeks by 16%. An order that has been paid does not change over: it waits for its own to come back, or it might be paid twice.

**5. Against a platform that takes 15%, over four weeks.** The same people, goods and cheats; all that is different is who distributes (here and in the next
point a request names a category only, so nobody has to read):

<!-- table: v08-platform -->
(10 seeds: 201, 202, 203, 204, 205, 206, 207, 208, 209, 210)

|  | the network | a platform that takes 15% | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.912 | 0.863 | +0.049 | +0.033 … +0.065 | 0.002 |
| value created (all weeks) | 5739.6 | 4946.8 | +792.8 | +524.5 … +1061.1 | 0.002 |
|   to persons (all weeks) | 2819.5 | 2013.8 | +805.7 | +514.2 … +1097.2 | 0.002 |
|   to sellers (all weeks) | 2799.8 | 1803.3 | +996.5 | +860.6 … +1132.4 | 0.002 |
|   to the platform (all weeks) | 0.0 | 1084.2 | -1084.2 | -1213.2 … -955.2 | 0.002 |
| share of what persons spend that goes to cheats | 0.038 | 0.027 | +0.011 | -0.001 … +0.022 | 0.072 |
| messages per agent and round | 29.1 | 14.8 | +14.4 | +14.2 … +14.6 | 0.002 |
<!-- /table -->

The network meets 5 more in a hundred requests and creates 16% more value, on every one of the ten seeds; those who buy have 806 more and sellers 997 more, where 1,084 went
to the platform. **In two things the platform is better:** 5.3 fakes are paid for there and 9.6 in the network; and an agent needs only half as many messages.

**6. The first principle, measured again over four weeks: it takes the initiative of both sides.** With sellers who wait to be asked, as many requests are met, but 37% less value is created: most of what is seen while looking
around is gone, and that is nearly half of what persons gain. With buyers who only look at what is brought to them, 39% of the requests are met and 68% less value is
created. Five seeds, four weeks:

<!-- table: v08-both -->
(5 seeds: 201, 202, 203, 204, 205; in brackets the difference from the first column, paired by seed, and its 95% interval)

|  | both take the initiative | sellers wait to be asked | buyers wait for what is brought |
|---|---|---|---|
| requests met, share (all weeks) | 0.889 | 0.902 (+0.013; -0.010 … +0.036) | 0.390 (-0.499; -0.540 … -0.458) |
| value created (all weeks) | 5820.3 | 3691.8 (-2128.5; -2700.3 … -1556.7) | 1884.6 (-3935.6; -4772.3 … -3098.9) |
|   to persons (all weeks) | 2957.9 | 2330.2 (-627.7; -1044.5 … -210.9) | 571.4 (-2386.5; -3116.4 … -1656.7) |
|     from what they had asked for | 1535.9 | 2032.7 (+496.8; +309.7 … +683.9) | 135.5 (-1400.4; -1682.7 … -1118.0) |
|     from what they saw while looking around | 1422.0 | 297.5 (-1124.5; -1688.3 … -560.7) | 435.8 (-986.1; -1445.1 … -527.2) |
|   to sellers (all weeks) | 2739.6 | 1300.2 (-1439.3; -1671.2 … -1207.5) | 1284.8 (-1454.8; -1605.7 … -1303.9) |
<!-- /table -->

**7. Read by Opus 5.6: 1,619 comparisons in two weeks, and not one of them wrong.** A seed not used before, all 56 agents with the model, 452 questions. Of 428 things that met the
request it recognized 420 and said of the other 8 "a point is left open, ask" (nearly always "nothing from animals" against "no egg, no milk"); of 1,191 that did not,
it took none for the right one. Of 45 requests that nobody could meet, shown to a maker's model, it put together the right thing 45 times. The two weeks created a value
of 4,005; with the stand-in on the same seed it was 3,784; with agents that cannot read and go by category and price 3,198, and 159 things bought that were not what was
asked for. One seed and two weeks tell whether it reads well, not small differences. Its answers were brought in batches by sub-agents, not over the API.

**8. Verified five times, and something was found every time.** Agents that had taken no part in the development found 80 faults (8 severe ones the first
time, none the last); all but one, which is by design, were reproduced with their own scripts, repaired, and given a test. Every time some of them were in the repairs of the time before, so do not assume that there are none left.

## What an agent is

```
                ┌──────── an agent: one did:key identity, one A2A v1.0 endpoint, one local store of objects ───────┐
                │                                                                                                  │
 others' demand ┼─▶ sell drive   read demand → decide what to make → approach with grounds → price → fill orders  ─┼─▶ sells
 (interest cards│      │  ▲                                                                                        │
  and requests) │ input│  │ goods arrive in stock; a sample arrives → a test report                                │
                │ short▼  │                                                                                        │
 others' supply ┼─▶ buy drive    look for what is needed, and with time to spare for what may please → evidence   ─┼─▶ buys
 (offers and    │                → compare prices → pay into escrow → inspect and review                           │
  supply cards) │  each drive has a profile or capabilities, a memory and skills; a language model can do the reading│
                └──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

An agent can have one drive or both. With both they set each other going: when production lacks an input, that becomes a
need of the buy drive; when it has been bought, production goes on. Nobody has to arrange the supply chain.

Supply and demand each come in two forms, all of them signed objects:

| | to be had now / wanted now | could be made / would be welcome |
|---|---|---|
| supply | `Offer` | `CapabilityCard` |
| demand | `Intent` | `InterestCard` |

- **Active does not mean spam.** A proposal has to name something that its recipient has signed: an interest card with
  that category, a request that is still open, or a subscription to this seller. And it has to bring something they do not
  know: nobody knocks with what everybody can have, unless they do not look for themselves. Strangers together can have at most half of the attention.
- **A price for you alone, next to what everybody pays.** A seller may go lower for one person, but has to send the public price
  along, and the page shows both. It is never higher than the public one.

<img src="docs/img/alone.en.png" alt="A price for you alone: 24.50, others pay 36.00" width="560">

- **Every decision has a reason**, and the principal can look it up: why something was let in, turned away, or bought
  from this seller. Each refusal goes back to the seller, signed, and the seller changes its price or whom it approaches.
- **The principal authorizes the money** (AP2). The agent does not hold the principal's key; what it may buy and how
  much it may spend in any 30 days is enforced by the bank and the escrow. Money goes into escrow first and is released
  when the goods are there; if they are not what was promised, it comes back against the carrier's receipt for the return. From a
  seller it has never dealt with, an agent takes two and a half days to try the thing before the money is released.
- **It knows what it has spent.** One ledger over all its banks: it does not bargain for what it cannot pay, and to others it only
  names round sums, from which nobody can tell how much is left.
- **Bank, escrow and carrier can be exchanged.** There can be several of each; both sides name those they trust and agree on one with
  the deal, and if one does not answer, the next is asked.
- **Meeting people works the same way.** Contact details are exchanged, end-to-end encrypted, only when both principals
  have said yes, and nobody can tell that they were turned down.

What happens at each step is in the [architecture](docs/ARCHITECTURE.md), every message in the
[protocol](docs/PROTOCOL.md) (both in Chinese).

## X's recommendation algorithm as skills

Ported from [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) @ `7e15606` (2026-12-23, Apache-2.0);
`scripts/fetch_upstream.sh` fetches the pinned version. What was ported and what was not:
[docs/UPSTREAM.md](docs/UPSTREAM.md).

| Skill | Ported from | What it is for |
|---|---|---|
| `x_rank` | Phoenix multi-action ranking, value model, author diversity, content dedup, DPP | what comes first when attention is short |
| `x_retrieve` | Phoenix two-tower retrieval | searching the offers at hand |
| `x_safety` | visibility-filtering rules and labels | safety verdicts |
| `x_reputation` | user-cred-v2 (PageRank) | trust scores |
| `x_audience` | SimClusters | sellers: similar audiences |

Agents without them work with the basic skills.

## Earlier versions

All of these numbers come from **one week** of the market, in a simulation in which persons were paid only once and a thing that takes days to
make was there at once. They are what that code did in its first week; they do not show that a market goes on like that (see point 1 of v0.8 above).

**v0.7: v0.6 was verified first, and then changed accordingly.** Two agents that had taken no part in the work found 22 faults in the code and
overturned four published claims. The worst was an order that was wrong: v0.6 made a thing as soon as its model had read the request, whether or
not anybody bought it; since then it is offered first, and made when the money is in escrow. Whoever sends something back can say why: in a market
where nobody can read, the honest sellers wronged by the labelers went from 9 a week to none (ten seeds, p = 0.002). Letting the model decide what
to buy is not recommended: it asks four to five times as often as reading alone, and no week showed it to be better.
[Results](runs/v0.7/RESULTS.en.md), [design and record](docs/DESIGN-v0.7.md) (Chinese).

**v0.6: Opus 5.6 as the agents.** It got 206 of 208 reading cases right and bought nothing wrong. The bottleneck was not reading but makers who
start work without looking at what is wanted: when they read the requests that nobody could meet and made just that, all 144 cases came out right,
and over ten seeds the share of requests met was 3.6 to 7.8 points higher (depending on how much each can make; nobody had to wait for it then).
Letting the model decide what to buy, what to make and whom to approach was worse than letting it read, in both weeks.
[Results](runs/v0.6/RESULTS.en.md), [design and record](docs/DESIGN-v0.6.md) (Chinese).

**v0.5: against three kinds of platform, and with a model that reads.** 100 agents, ten seeds: the network created a value of 3,854, a platform that
takes 15% created 3,624, and an ideal one that sees everything and takes nothing 3,810, no measurable difference from the network. People ask for "a
frying pan for an induction hob, no Teflon": an agent that goes by category and price bought the wrong thing in 61 of 96 cases; with Claude (Sonnet
5.6 was tested) 94 came out right and nothing wrong was bought. 1000 agents went through a week and not a cent was missing; with ten times the agents,
each has 4.0 times the traffic. Every process was killed once at every step: 5,794 audits, and all of them balanced.
[Results, with a comment on each](docs/RESULTS-v0.5.en.md), [design and record](docs/DESIGN-v0.5.md) (Chinese).

## Commands

| Command | What it does |
|---|---|
| `pytest` | all tests, about 15 minutes on one core |
| `python -m agora.sim.run --weeks 4 --words --stand-in 0.005 0.005 0.024 --to-order` | the market above: 56 agents, four weeks, read by a stand-in; about 5 minutes |
| … with `--as-before all` | the same market, the way v0.7 did it |
| … with `--banks 2 --carriers 2 --down escrow-a:168-216` | an escrow is away for two days of the second week; with `--no-failover` too, everybody just waits for it |
| `python -m agora.sim.run --weeks 4 --platform` | a platform distributes |
| `python -m agora.sim.run --weeks 4 --no-buyer-pull` | buyers take no initiative, they only look at what comes |
| `python -m agora.sim.run --weeks 4 --no-seller-push --no-publishing` | sellers take none, they answer when they are asked |
| `python scripts/results_v08.py runs/v0.8 en --into README.en.md` | write the tables above and the page of results again, from the records |
| `python scripts/where_it_stops.py --seed 27 --weeks 4` | where the requests stopped that were not met |
| `python -m agora.sim.words --cases 200` | how often an agent that cannot read buys the wrong thing |
| `AGORA_LLM_PROVIDER=anthropic python -m agora.sim.words --cases 40 --llm` | Claude reads (key in ANTHROPIC_API_KEY) |
| `AGORA_LLM_PROVIDER=anthropic python -m agora.sim.run --words --llm` | a week of such a market, read by Claude |
| `python -m agora.node.localnet --dir /tmp/agora-claude --claude` | the demo network, and Claude reads for your agent |
| `python -m agora.node.localnet --dir /tmp/net --spare --down escrow --ticks 18` | real processes, and the first escrow is stopped half way |
| `python -m agora.node.localnet --dir /tmp/net --ticks 20 --kill 15` | real processes, kill -9 at random, then an audit |
| `python -m agora.node.crashtest` | every process dies once at every step, then an audit |
| `python -m agora.node --config examples/localnet/mei.toml` | only your own agent, joining a network that is there |

How to put a node on the public Internet (HTTPS, limits, nothing inside your network can be reached through it) is in
[docs/NODE.md](docs/NODE.md) (Chinese), with an example in `examples/public/`.

## What these results do not show

- **This is a research prototype. Do not put real money into it.** Agents that took no part in the development have verified it twenty
  times and found something every time, also in the repairs of the time before. What was changed after the last of them has not been
  looked at by anybody independent; section 9 of the [design of v0.8](docs/DESIGN-v0.8.md) says what that is.
- **The economy is synthetic.** Tastes and qualities are generated; the numbers are no estimate of a real market. That a thing takes three
  days to make, costs a tenth more alone than in a batch, loses 2% of its worth for every day of waiting, and that a third of the goods
  are wanted within two days, are assumptions, not measurements. Section 3 of the [results](runs/v0.8/RESULTS.en.md) tries others: how long one
  has to wait does not matter much; **what matters is whether a batch of five different ones costs more than five of a kind**. By default it does not. If
  each cost as much as one that is made alone, v0.8 would be no better than the ways of v0.7 (a little worse on all three seeds).
- **Four weeks at most, and 56 agents.** What happens later was not measured. Sellers that earn a good name for months before they cheat,
  and escrows and labelers in league with them, are not in it.
- **There are three bad actors, and they are not very clever.** Escrows, carriers and banks are honest. The demo carrier signs for what it
  is told; a real one has to connect its own scans.
- **In all comparisons with statistics behind them, a stand-in reads.** It knows the truth and errs as often as v0.6's batch of Opus 5.6
  was measured to. The real model's answers were brought in batches by sub-agents, not over the API, and the texts are put together from
  templates and tidier than what real shops write.
- **How small a difference ten seeds can see is bounded.** "No difference was measured" means that this design cannot see one as small as
  that, not that there is none; every table has the 95% interval.
- **The platform baseline has no advertising, no goods of its own, no warehouses**, and no recommendations between friends. It answers how
  much is gained by distributing from one place instead of everybody looking for themselves. Sellers do not raise prices because of the
  commission, so on the platform "to persons" is too high and "to sellers" too low.
- **While an escrow is away, the money it already holds waits for it**; going to another one is for new orders. The bank's balances are
  still a file for demonstration. A node keeps the principal's key in the same process as the agent.

The longer list is in section 17 of the [architecture](docs/ARCHITECTURE.md), what comes next in section 18 (Chinese).

## Documents

| | |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | the design, what each drive does each round, threat model, limits of the conclusions, roadmap (Chinese) |
| [Protocol](docs/PROTOCOL.md) | every message and signed object, and how old and new versions get along (Chinese) |
| [Node](docs/NODE.md) | running your own agent: configuration, files, the public Internet, the page, connecting a model (Chinese) |
| [Scale](docs/SCALE.md) | 56 to 1000 agents (Chinese) |
| [Results of v0.8](runs/v0.8/RESULTS.en.md) | all tables, made from the records |
| [Design and record of v0.8](docs/DESIGN-v0.8.md) | why the market stopped, what was changed, what was tried and dropped, what five verifications found (Chinese) |
| Design and record of earlier versions | [v0.7](docs/DESIGN-v0.7.md), [v0.6](docs/DESIGN-v0.6.md), [v0.5](docs/DESIGN-v0.5.md) (Chinese) |
| [Verification reports](docs/reports/) | what agents that took no part in the development found, in their own words (partly English) |
| [Upstream](docs/UPSTREAM.md) | X's algorithm, A2A, AP2 (Chinese) |
| [Changelog](CHANGELOG.md) | the versions (Chinese) |

The code is in `agora/`: `agents/` (the two drives, bank, escrow, carrier, labeler, meeting people), `mind/` (profile,
memory, brains, reading), `skills/`, `protocol/` (signed objects, mandates, settlements, packing), `ranking/` (the port of X's stack),
`a2a/`, `node/` (one process per agent), `sim/` (the synthetic economy and the platform baseline).

## How it was made

By a group of agents: a lead that designs and builds; agents that took no part in it and verify it, whose job is to find
fault, and whose reports are kept as they were written; and, for the tests with a real model, agents that answer and see nothing but
the questions. Roles, process and what each version taught are in [docs/TEAM.md](docs/TEAM.md) (Chinese), the role definitions in
`.claude/agents/`, ready to be used again.

## License

Apache-2.0. Third-party sources are listed in `NOTICE`.
