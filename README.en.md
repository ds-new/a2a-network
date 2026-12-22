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
and **your agent**. The terminal prints an address; open it and you have your page:

![The principal's page: what waits for you, what has arrived, people you may get along with, what was turned away](docs/img/page.en.png)

Say what you want and what you would pay at most. Your agent looks for it, asks several sellers for a price, pays into
escrow, and when the parcel is there you say whether you keep it or send it back. It also looks for a few things you did
not ask for and may like; what does not suit you is turned away, with the reason. Ctrl-C ends it and checks the books.

## Four questions v0.4 answers

**1. Is the market smaller without a platform? Not measurably, and if so, not by much.** A hundred agents trade for a week, with ten
random seeds. The network creates a value of 3533, a platform that takes 15% creates 3593. An ideal platform that sees
everything and takes nothing creates 3672; the network is 4% below it, within the noise (95% interval: 8% less to 1%
more). What changes is who gets it: the 876 that the platform took, almost a quarter, go back to the two sides. Persons
get 42% more, sellers 20% more.

**2. Both sides take the initiative. Is that of use? Neither can be left out, but nothing has to be done twice.** When sellers take none
and only answer, 36% of the value is gone. When buyers take none and only look at what comes, 41% is. Sellers have two
ways: to put the word out and let it travel by itself, or to go from door to door. One of them is enough:
with the word alone nothing is lost, with the visits alone 7% is. When they do both, 60% of what they bring to
a person's door is something that person's agent knew already.

**3. Do the books balance wherever it breaks? They do.** Every process is killed once at every step, every answer lost once, every
request late once; then several faults at random, parcels that go back, buyers that vanish right after paying, and
everybody acting at once without waiting for anybody: 5920 runs, and the books were right after every one.

**4. How large can it get? A thousand agents got through a week.** Not a cent was missing, and 99% of requests were met. In 8 hours
an agent sends and receives 50 messages and 2.9 MB. Its load is not independent of the size of the network yet: with ten
times the agents, each of them stores eight times as much.

## Results

<!-- table: intro -->
100 agents (46 of them persons), 21 rounds of 8 hours, random seeds 7–16 (10). Numbers are means (standard deviations); differences are paired by seed, and so is the deviation behind them. "holds": significant at 5%, also after Holm's correction over every comparison on this page; "alone only": significant only when tested by itself, a lead and not a finding; "noise": no difference was measured.
<!-- /table -->

"Value created" is what things are worth to those who bought them, less what it cost to make them. It does not depend on
prices: a discount only moves money from the seller to the buyer. So to compare two ways of organizing the same market,
look first at how large it is, and then at who gets it.

### Against a platform

The same people, the same goods, the same hidden tastes and qualities, the same payment and escrow code, the same
decision rules. What changes is distribution: a platform decides who is shown what. It sees everything (all that is on
sale and in stock, every reaction of every person, every settlement), trains its ranking on all of it, and shows nothing
that is sold out. On the platform everybody has the use of X's skills and of the strict labeler (in the network, half and
six in ten of the people have); in the network friends pass things on, on the platform they do not. On platform A deals
are made at the label price and it takes 15%, which is
[what Amazon takes in most categories](https://sellercentral.amazon.com/gp/help/external/200336920); on B agents may
bargain; C takes nothing, an ideal platform that earns no money.

<!-- table: platform -->
|  | agent network | platform A: label prices, takes 15% | platform B: bargaining, takes 15% | platform C: bargaining, takes nothing |
|---|---|---|---|---|
| value created | 3533 (285) | 3593 (235) | 3682 (328) | 3672 (311) |
| &emsp;to persons | 1579 (279) | 1110 (228) | 1681 (364) | 1647 (277) |
| &emsp;to sellers | 1884 (60) | 1572 (68) | 1115 (102) | 1991 (59) |
| &emsp;to the platform | 0 (0) | 876 (47) | 852 (37) | 0 (0) |
| &emsp;to those who passed it on | 37 (7) | 0 (0) | 0 (0) | 0 (0) |
| persons' requests met | 0.976 (0.018) | 0.951 (0.020) | 0.959 (0.017) | 0.961 (0.019) |
| &emsp;of these, in the same round | 0.786 (0.034) | 0.746 (0.034) | 0.784 (0.027) | 0.784 (0.035) |
| price paid for requests ÷ label | 0.874 (0.006) | 1.000 (0.000) | 0.876 (0.009) | 0.873 (0.007) |
| true quality of goods bought for requests | 0.612 (0.038) | 0.621 (0.042) | 0.604 (0.060) | 0.611 (0.049) |
| deals (all) | 479.5 (22.9) | 458.8 (19.5) | 470.5 (20.9) | 477.6 (15.2) |
| made and not sold (at cost) | 5284 (196) | 5235 (194) | 5202 (188) | 5196 (222) |
| paid to bad actors | 152.7 (81.2) | 125.5 (53.0) | 150.1 (80.7) | 113.8 (44.0) |
| counterfeits paid for | 4.5 (2.6) | 3.3 (1.8) | 5.0 (2.9) | 3.8 (2.0) |
| honest sellers blocked by someone | 3.1 (1.9) | 0.0 (0.0) | 0.0 (0.0) | 0.0 (0.0) |
| messages per agent and round | 31.3 (0.4) | 13.1 (0.2) | 13.7 (0.2) | 13.7 (0.2) |
| traffic per agent and round (KB) | 349 (5) | 83 (2) | 85 (1) | 84 (2) |
<!-- /table -->

The differences, paired by seed:

<!-- table: platform-diff -->
|  | network less platform A | network less platform B | network less platform C |
|---|---|---|---|
| value created | -60 (210) noise | -149 (192) alone only | -140 (225) noise |
| &emsp;to persons | +469 (153) holds | -102 (207) noise | -68 (195) noise |
| &emsp;to sellers | +312 (90) holds | +769 (112) holds | -107 (75) alone only |
| persons' requests met | +0.025 (0.017) alone only | +0.017 (0.016) alone only | +0.015 (0.011) alone only |
| price paid for requests ÷ label | -0.126 (0.006) holds | -0.002 (0.010) noise | +0.001 (0.009) noise |
| true quality of goods bought for requests | -0.008 (0.034) noise | +0.008 (0.051) noise | +0.002 (0.031) noise |
| deals (all) | +20.7 (29.6) noise | +9.0 (30.2) noise | +1.9 (32.6) noise |
| paid to bad actors | +27.2 (91.6) noise | +2.6 (121.4) noise | +38.9 (91.5) noise |
<!-- /table -->

- **Value created: no difference was measured against any of the three platforms** (the one against B is significant only when tested
  alone).
- **Against a platform as they are today (A), persons and sellers both get more.** The platform takes its 15%, and people buy at
  the label price; in the network their agents bargain and pay 87% of the label on average.
- **Let agents bargain on the platform (B), and what persons get can no longer be told from the network.** The sellers pay for that:
  they still owe the commission and give way on the price as well. They are left with 1115, against 1884 in the network.
- **A platform that takes nothing and allows bargaining (C): no difference was measured in the total or in what persons get.** But
  nobody opens a platform that earns nothing. The network does not need anybody to open it.
- **What the network costs is traffic**: more than twice the messages per agent, and four times the bytes. It also hits the wrong ones
  at times: in a week about 3 honest sellers were blocked by some buyer.

Most of the 140 by which platform C is ahead seems to go with its tools: when everybody in the network has them too (X's skills, the
strict labeler), the gap is 21. With news that travels six times slower it is no wider. All of these are within the
noise and show a direction at most.

### The first principle: taking part of the initiative away

Sellers have two ways of taking the initiative: to put the word out and let it travel by topic, or to go from door to door.
Buyers have two as well: to look for what their principal asked for, and to look around for what he or she may like. Each
row takes some of that away and leaves the rest as it is.

<!-- table: principle -->
|  | value created | to persons | to sellers | persons' requests met | deals (all) | messages per agent and round |
|---|---|---|---|---|---|---|
| both sides take the initiative (the network) | 3533 (285) | 1579 (279) | 1884 (60) | 0.976 (0.018) | 479.5 (22.9) | 31.3 (0.4) |
| sellers approach nobody, word of their goods still travels | 3714 (199) | 1762 (208) | 1865 (56) | 0.971 (0.011) | 514.2 (24.0) | 26.6 (0.4) |
| sellers only go from door to door, word does not travel | 3293 (317) | 1421 (277) | 1805 (107) | 0.974 (0.014) | 443.7 (17.3) | 28.6 (0.4) |
| sellers take no initiative, they only answer | 2257 (285) | 1034 (266) | 1176 (130) | 0.957 (0.022) | 320.9 (24.3) | 20.9 (0.3) |
| buyers look only for what was asked for | 3300 (178) | 1564 (222) | 1655 (150) | 0.973 (0.008) | 422.9 (16.1) | 30.4 (0.3) |
| buyers look only for what was asked for, and sellers approach nobody | 2627 (128) | 1369 (122) | 1174 (57) | 0.979 (0.006) | 356.3 (13.3) | 23.2 (0.4) |
| buyers take no initiative, they only look at what comes | 2097 (277) | 863 (238) | 1178 (93) | 0.540 (0.025) | 255.7 (17.9) | 25.7 (0.3) |
| sellers approach nobody and buyers do not look | 0 (0) | 0 (0) | 0 (0) | 0.000 (0.000) | 0.0 (0.0) | 15.2 (0.1) |
<!-- /table -->

<!-- table: principle-diff -->
| less the network with both | value created | to persons | to sellers | persons' requests met | deals (all) |
|---|---|---|---|---|---|
| sellers approach nobody, word of their goods still travels | +182 (205) alone only | +184 (207) alone only | -19 (52) noise | -0.005 (0.016) noise | +34.7 (29.2) alone only |
| sellers only go from door to door, word does not travel | -240 (139) holds | -158 (129) alone only | -79 (115) noise | -0.002 (0.012) noise | -35.8 (33.6) alone only |
| sellers take no initiative, they only answer | -1276 (247) holds | -545 (213) holds | -708 (150) holds | -0.019 (0.025) alone only | -158.6 (38.0) holds |
| buyers look only for what was asked for | -233 (206) alone only | -15 (191) noise | -229 (143) alone only | -0.003 (0.014) noise | -56.6 (30.5) holds |
| buyers look only for what was asked for, and sellers approach nobody | -905 (291) holds | -210 (284) alone only | -710 (75) holds | +0.003 (0.014) noise | -123.2 (25.8) holds |
| buyers take no initiative, they only look at what comes | -1436 (195) holds | -716 (190) holds | -706 (101) holds | -0.435 (0.031) holds | -223.8 (33.6) holds |
<!-- /table -->

- **When sellers take no initiative, more than a third of the business is gone.** Requests are still met, because buyers go and ask;
  what is missing is everything that nobody asked for and nobody told them about. Sellers themselves lose 38%.
- **When buyers take none, the loss is larger**, and only half of the requests are met: sellers do not know what you want today.
- **Letting the word travel and going from door to door are two ways of doing the same thing.** With the second alone, 7% is lost; with
  the first alone, nothing is (there was even 182 more, but only when tested alone: a lead, not a finding).
- **Somebody has to bring up what was not asked for.** When sellers approach nobody and buyers do not look around either, 26%
  is gone; when one of the two does, 7% at most.
- **Going to the door should become something else.** Of the proposals brought to a person's door, 60% were for something that person's agent knew already. Such a proposal takes up attention and brings no news. What has to come
  next is an approach that brings what no catalogue has: a price for this person, a set, something made to their request;
  and where the other side knows already, no knock at all.

Goods and information are both produced and bought:

<!-- table: quadrants -->
| kind | seller → buyer | deals | value |
|---|---|---|---|
| goods | supplier → maker | 26.6 (1.2) | 4507 (178) |
| goods | maker → person | 126.2 (8.5) | 4070 (243) |
| goods | maker → reviewer | 57.6 (4.3) | 2170 (187) |
| goods | reviewer → person | 30.2 (5.6) | 749 (139) |
| information | media → person | 78.0 (21.6) | 324 (86) |
| information | creator (a person) → person | 89.9 (13.2) | 251 (41) |
| information | data vendor → media | 71.0 (6.1) | 96 (10) |
<!-- /table -->

### Evidence, comparing, staged customers, X's skills

- **Those who read test reports buy better things** (true quality 0.025 higher, also after correction), though not so much better that
  it shows in the total.
- **Asking several sellers per request showed no benefit**: with one, neither the price paid nor the value was different, and the
  quality was a little higher (only when tested alone).
- **Staged customers still pay**: a counterfeiter that invents four of them cheats people out of 94 more in a week (only when tested
  alone).
- **Going by the strict labeler helps**: when everybody does, and has X's skills, bad actors get half as much (only when tested alone).
- **X's recommendation skills brought no measurable benefit here.** Within one network half of the persons have them and half do not,
  and on all five measures the difference is noise. A person sees a hundred-odd things a week. From their own reactions
  alone a ranking does not learn more than "which categories do they like, can this seller be trusted, is it too dear".
  Whether it does better when it is trained on everybody's data, as a platform would, was not tested separately.

The numbers one by one, with what set each deal in motion and how much the speed of news matters, are in
[runs/v0.4/RESULTS.en.md](runs/v0.4/RESULTS.en.md), written by `scripts/results_tables.py` from the report of every run.

### Also

<!-- table: facts -->
- **Conservation**: the bank's total was unchanged in 160 of all 160 runs; at most 0.00 was left in escrow at the end.
- **Sellers' initiative**: 7046 (169) proposals; of those answered, 48 (1)% were let through (63 (2)% of honest sellers').
- **Both drives**: 40 agents have both; 38.5 (0.8) of them both sold and bought.
- **Supply chain**: makers ordered 26.6 (1.2) lots of inputs, 16.9 (0.3)% below the label price; production stood still for lack of them 0.1 (0.3) times; 220 (8) finished units were unsold at the end of the week (172 (9) sold).
- **Reviewers**: the honest ones together spent 1923 (174) on samples, got 745 (138) back by selling them on, and earned 15 (5) in referrals.
- **Bad actors**: 14.4 (4.8) counterfeits were ordered in the week, 9.9 (4.0) recognized on arrival, 4.5 (2.6) paid for; bad actors got 2.8 (1.4)% of what persons spent; the counterfeiter went through 6.0 (0.0) names.
- **Meeting people**: 25.2 (4.8) persons were open to it, their agents showed them 56.6 (29.8) candidates and sent 31.3 (15.7) requests, and 7.2 (4.2) pairs said yes on both sides. How alike the true tastes of such a pair are: 0.79 (0.03); of any two who could have met: 0.58 (0.02).
<!-- /table -->

### Size

The same code and the same seed, from 56 agents to 1000: every size got through the week without a cent missing, and all but the
smallest met more than 98% of requests. From 100 to 1000 agents, each agent has 60% more messages, stores 8 times as
much and has 8.5 times the traffic. What it stores is bounded, because only so much is kept per topic; at 1000 agents the
persons' side has used up almost nine tenths of that. The numbers for each size, where the traffic goes and what is still
open are in [docs/SCALE.md](docs/SCALE.md).

### Do the books balance?

`python -m agora.node.crashtest` has six agents trade for a few days and breaks off every write to disk, every request and
every answer, one after the other; whoever died starts again from its files, and at the end the bank's statement is held
against the escrow's contracts. No money too much or too little; no request paid for twice; everything that was paid for has
been shipped, and nothing else; no order left hanging. In the last few kinds everybody acts at the same time and waits for
nobody. 5920 runs, and none in which the books were wrong; section 5 of [docs/NODE.md](docs/NODE.md) says how many of which kind.

The same with real processes: a hundred agents, one process each, 30 rounds each, took 228 seconds and made 170 deals. The
second time there were 25 random `kill -9` on the way, and 168 deals. No round failed either time; at the end the bank had the
same money as at the beginning, nothing was stuck in escrow, and bank and escrow agreed on every order.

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
  supply cards) │  each drive has a profile or capabilities, a memory, skills (basic ones, X's if wanted), a brain │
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
  that category, a request that is still open, or a subscription to this seller. Without it, it does not get into the
  queue. Strangers together can have at most half of the attention.
- **Every decision has a reason**, and the principal can look it up: why something was let in, turned away, or bought
  from this seller. Each refusal goes back to the seller, signed, and the seller changes its price or whom it approaches.
- **The principal authorizes the money** (AP2). The agent does not hold the principal's key; what it may buy and how
  much it may spend in any 30 days is enforced by the bank and the escrow. Money goes into escrow first and is released
  when the goods are there; if they are not what was promised, it comes back against the carrier's receipt for the return.
- **Meeting people works the same way.** Contact details are exchanged, end-to-end encrypted, only when both principals
  have said yes, and nobody can tell that they were turned down.

What happens at each step is in the [architecture](docs/ARCHITECTURE.md), every message in the
[protocol](docs/PROTOCOL.md) (both in Chinese).

## X's recommendation algorithm as skills

Ported from [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) @ `706805e` (2026-12-18, Apache-2.0);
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

## Letting a language model decide

Any OpenAI-compatible server will do, for example vLLM on a GPU machine:

```bash
vllm serve Qwen/Qwen3-8B --port 8000
export AGORA_LLM_BASE_URL=http://<host>:8000/v1 AGORA_LLM_MODEL=Qwen/Qwen3-8B
python -m agora.sim.run --agents 30 --rounds 6 --llm 0.5 --trajectories runs/llm/decisions.jsonl
```

Half of the persons and makers decide with the model and the rest by rules, in one network. Every decision of the model
passes the same checks as the rules' decisions; talking the model into something does not get anyone past the limits the
principal has set. The decisions are written down as JSON lines together with their rewards (computed from signed
settlements and the principal's reactions), ready to train on. **It has not been evaluated with a real model yet.**

## Commands

```bash
pytest                                                          # all tests, about 5 minutes
python -m agora.sim.run --agents 100                            # a week of 100 agents, about two minutes
python -m agora.sim.run --agents 100 --platform                 # the same with a platform that distributes
python -m agora.sim.run --agents 100 --no-seller-push           # sellers approach nobody, word still travels
python -m agora.sim.run --agents 100 --no-seller-push --no-publishing      # sellers take no initiative, they only answer
python -m agora.sim.run --agents 100 --no-buyer-pull            # buyers take none, they only look at what comes
python -m agora.sim.run --agents 100 --gossip 1                 # news travels six times slower
python -m agora.sim.compare runs/v0.4                           # compare the arms, paired by seed
python scripts/results_tables.py runs/v0.4 --into README.md README.en.md   # write the tables above again

python -m agora.node.localnet --dir /tmp/net --ticks 20 --kill 15          # real processes, kill -9 at random, then an audit
python -m agora.node.crashtest                                  # every process dies once at every step
python -m agora.node.crashtest --busy 400                       # everybody acts at once and waits for nobody
python -m agora.node --config examples/localnet/mei.toml        # only your own agent, joining a network that is there
```

How to put a node on the public Internet (HTTPS, limits, nothing inside your network can be reached through it) is in
[docs/NODE.md](docs/NODE.md), with an example in `examples/public/`.

## What these results do not show

- **This is a research prototype. Do not put real money into it.** Four rounds of independent verification each found ways
  to lose money, and one more came to light in three error lines in the logs of a hundred real processes. What was found
  is fixed; that does not mean nothing is left.
- **The economy is synthetic.** Tastes and qualities are generated; the numbers are no estimate of a real market.
- **The platform baseline has no advertising, no goods of its own, no warehouses**, and no recommendations between
  friends. It answers how much is gained by distributing from one place instead of everybody looking for themselves.
  Sellers do not raise prices because of the commission, so on platforms A and B "to persons" is too high and "to
  sellers" too low.
- **One week.** For the first two days the news is still on its way through a new network, and that counts. Longer
  periods have not been measured.
- **There are three bad actors, and they are not very clever.** Escrows, carrier and bank are honest. The demo carrier
  signs for what it is told; a real one has to connect its own scans.
- **Bank and escrow are single points of failure**, and a node keeps the principal's key in the same process as the agent.

The longer list is in section 17 of the [architecture](docs/ARCHITECTURE.md), what comes next in section 18.

## Documents

| | |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | the design, what each drive does each round, threat model, limits of the conclusions, roadmap (Chinese) |
| [Protocol](docs/PROTOCOL.md) | every message and signed object (Chinese) |
| [Node](docs/NODE.md) | running your own agent: configuration, files, the public Internet, the page (Chinese) |
| [Scale](docs/SCALE.md) | 56 to 1000 agents (Chinese) |
| [Design and record of v0.4](docs/DESIGN-v0.4.md) | why it is the way it is, what changed on the way (Chinese) |
| [Verification reports](docs/reports/) | what agents that took no part in the development found (partly English) |
| [Upstream](docs/UPSTREAM.md) | X's algorithm, A2A, AP2 (Chinese) |
| [Changelog](CHANGELOG.md) | the versions (Chinese) |

The code is in `agora/`: `agents/` (the two drives, bank, escrow, carrier, labeler, meeting people), `mind/` (profile,
memory, brains), `skills/`, `protocol/` (signed objects, mandates, settlements), `ranking/` (the port of X's stack),
`a2a/`, `node/` (one process per agent), `sim/` (the synthetic economy and the platform baseline).

## How it was made

By a group of agents: a lead that designs and builds, and agents that took no part in it and verify it, whose job is to
find fault. In this version four rounds of verification found 95 problems, 27 of them severe; each was dealt with and has a test. Roles, process and rules are in [docs/TEAM.md](docs/TEAM.md) (Chinese), the role definitions in
`.claude/agents/`, ready to be used again.

## License

Apache-2.0. Third-party sources are listed in `NOTICE`.
