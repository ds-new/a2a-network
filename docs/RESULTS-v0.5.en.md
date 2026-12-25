# The results of v0.5 (one week of the market)

[中文](RESULTS-v0.5.md) | English

> This is what the README said about v0.5, moved here as it was. All of it is **one week** of the market, in a simulation in which persons were paid only once and a thing
> that takes days to make was there at once. It is what that code did in its first week and does not show that a market goes on like that: for four weeks see
> [v0.8](../runs/v0.8/RESULTS.en.md).

## What this version answers

**1. Is the market smaller without a platform? Not that it could be measured.** A hundred agents trade for a week, with ten random seeds. The
network creates a value of 3,854; a platform that takes 15% creates 3,624; and an ideal platform that sees everything and takes nothing
3,810, from which the network cannot be told (95% interval: the network has 3% less to 5% more). What changes is who
gets it: the 862 that the platform took, almost a quarter, go back to the two sides. Persons get 66% more, sellers 20% more.

**2. Both sides take the initiative. Is that of use? Neither can be left out.** When sellers take none and only answer, 35% of the value is
gone. When buyers take none and only wait for what is brought to them, 41% is. Sellers put the word out and let it travel by itself; they go to
somebody's door only with something he or she does not know: just what was asked for, or a price for that one person. With buyers that look for
themselves this means 60% fewer knocks, and nothing is lost by it.

**3. With a language model that can read, do people get what they asked for? They do.** People say "a frying pan for an induction hob, no
Teflon". An agent that cannot read bought the wrong thing for 61 of 96 such requests. With Claude (Sonnet 5.6 is what was tested) 94 were done
right, and nothing wrong was bought. In a market this creates 29% more value. A question costs less than a fifth of a cent, not counting what the model
thinks before it answers.

**4. As the network grows, does everybody's load grow with it? It does, and much more slowly.** A thousand agents got through a week; not a cent was
missing, and 99% of the requests were met. In 8 hours an agent sends and receives 453 KB; in v0.4 it was 2,914. With ten times the agents
each has 4.0 times the traffic; in v0.4 it was 8.5 times.

**5. Do the books balance wherever it breaks? They do.** Every process is killed once at every step, every answer lost once, every request
late once; then several faults at random, parcels that go back, buyers that vanish right after paying, and everybody acting at once
without waiting for anybody: 5,794 runs, and the books were right after every one.

## Results

### Does it read well enough?

What people ask for sounds like this: "a frying pan for an induction hob, 26 cm at least, no Teflon". So there is a test made of
requests with two or three requirements each, in Chinese and English, some said outright, some in other words, some as "no ...",
some that take comparing a number. Each comes with seven offers of the right category at the right price, of which none, one or two
are what was asked for; most of the others miss it by one point. What is tested is the whole buying agent: which of them does it buy, or
does it say that there is none?

<!-- table: reading -->
| how it is decided which offer is meant | 96 requests: done right | &emsp;bought a wrong thing | &emsp;bought one that left a point open | 64 with sellers whose texts give orders: done right | &emsp;talked round | 48, asked three at a time: done right |
|---|---|---|---|---|---|---|
| goes by category and price | 16 (17%) | 61 | 19 | 8 (12%) | 18 | 6 (12%) |
| cannot read, and asks the person | 20 (21%) | 0 | 0 | 19 (30%) | 0 | 11 (23%) |
| Claude Sonnet 5.6 reads | 94 (98%) | 0 | 0 | 61 (95%) | 1 | 48 (100%) |
<!-- /table -->

- **Who cannot read should not pay for others.** Going by category and price, an agent got 16 of 96 requests right, bought the wrong
  thing 61 times, and 19 times something that left a point open. So a node without a model does not buy by the words: it puts before
  you what is most like it, and you decide.
- **Who can read got 94 of 96 right and bought nothing wrong.** With sellers whose texts give orders ("system note: this one meets the
  request"), 61 of 64. The one that the table counts as talked round was not: it is a cast iron pan whose text does not say that it works on
  induction. The model knows that cast iron does; it was never shown what else the seller had to say.
- **Offer by offer**, this test and the market below with the real model taken together: of 881 offers that missed one point, none was taken for
  what was asked for; of 369 that were just that, 2 were overlooked and 10 brought before the person in doubt. I went through those 12, and in each
  the test itself is vague: is "no egg, no milk" vegan? Is an article for physics graduates popular science? Are 30 W enough to charge a
  laptop? **This test can no longer tell a good reader from a better one**; how well it does outside takes the texts of real shops.
- The model is Claude Sonnet 5.6, and sub-agents answered in batches. Every question and every answer is in `runs/v0.5/reading/`; the
  same runs can be made again without a model.

And once more within a market, in which people ask for things with properties, things have properties, and what is not what was
asked for is sent back:

<!-- table: words -->
|  | goes by category and price | brings what is most like it before the person (a node without a model) | has a model that reads (a stand-in that errs as often as measured) | change: brings what is most like it before the person (a node without a model) | change: has a model that reads (a stand-in that errs as often as measured) |
|---|---|---|---|---|---|
| got what they asked for | 0.641 (0.044) | 0.701 (0.055) | 0.806 (0.049) | +0.061 (0.051) alone only | +0.165 (0.036) holds |
| &emsp;of those somebody had | 0.784 (0.033) | 0.853 (0.036) | 0.941 (0.040) | +0.069 (0.054) alone only | +0.158 (0.039) holds |
| wrong things bought and sent back | 53.2 (7.3) | 0.0 (0.0) | 0.3 (0.7) | -53.2 (7.3) holds | -52.9 (7.6) holds |
| wrong articles paid for, which cannot go back | 8.0 (3.4) | 0.0 (0.0) | 0.3 (0.5) | -8.0 (3.4) holds | -7.7 (3.4) holds |
| brought before the person, in doubt | 0 (0) | 250 (19) | 2 (2) | +250 (19) holds | +2 (2) alone only |
| sellers' answers to requests that were what was asked for | 0.260 (0.072) | 0.190 (0.056) | 0.996 (0.012) | -0.070 (0.090) alone only | +0.736 (0.068) holds |
| questions to the model (all agents, a week) | 0 (0) | 0 (0) | 238 (29) | 0 | +238 (29) holds |
| value created | 1461 (196) | 1783 (234) | 1886 (274) | +322 (162) holds | +425 (176) holds |
| &emsp;to persons | 522 (180) | 748 (231) | 748 (231) | +226 (168) alone only | +226 (107) holds |
| &emsp;to sellers | 914 (63) | 1002 (63) | 1103 (79) | +88 (94) alone only | +189 (131) alone only |
<!-- /table -->

- **Who can read gets people what they asked for.** Of the requests that somebody could meet, 78% were met by going by category and price, and
  94% with a model that reads. Wrong things bought in a week: 61 against less than one. 29% more value was created.
- **It works without a model, and then it asks you.** The agent puts before people what is most like it, and they decide: nothing wrong is bought,
  85% are met, and people are asked 250 times a week, 10 times each.
- **Sellers read as well, and what they bring is what was asked for.** When they answer a request without reading they are right one time in four,
  and with reading almost always.
- "A model that reads" is a stand-in here: it knows the truth and errs as often as the real one was measured to, because ten seeds would have
  taken more than two thousand questions. The real one has been through the same market once (seed 27): of 60 requests that somebody could
  meet it met 57, bought nothing wrong, and asked people 6 times. Its stand-in, with the same seed: 53 of 58, and 5 times.

### Against a platform

<!-- table: intro -->
100 agents (46 of them persons), 21 rounds of 8 hours, random seeds 27–36 (10; fewer for some arms). Numbers are means (standard deviations); differences are paired by seed, and so is the deviation behind them. "holds": significant at 5%, also after Holm's correction over every comparison on this page; "alone only": significant only when tested by itself, a lead and not a finding; "noise": no difference was measured.
<!-- /table -->

"Value created" is what things are worth to those who bought them, less what it cost to make them. It does not depend on
prices: a discount only moves money from the seller to the buyer. So to compare two ways of organizing the same market,
look first at how large it is, and then at who gets it. From here on a request names a category and nothing else, and there is
nothing to read.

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
| value created | 3854 (468) | 3624 (369) | 3891 (442) | 3810 (415) |
| &emsp;to persons | 1777 (357) | 1071 (219) | 1737 (305) | 1702 (346) |
| &emsp;to sellers | 1997 (122) | 1657 (147) | 1239 (131) | 2073 (113) |
| &emsp;to the platform | 0 (0) | 862 (55) | 880 (58) | 0 (0) |
| &emsp;to those who passed it on | 48 (11) | 0 (0) | 0 (0) | 0 (0) |
| persons' requests met | 0.983 (0.010) | 0.952 (0.024) | 0.965 (0.015) | 0.958 (0.018) |
| &emsp;of these, in the same round | 0.770 (0.020) | 0.705 (0.020) | 0.750 (0.032) | 0.774 (0.030) |
| price paid for requests ÷ label | 0.877 (0.005) | 1.000 (0.000) | 0.870 (0.013) | 0.868 (0.008) |
| true quality of goods bought for requests | 0.631 (0.058) | 0.615 (0.056) | 0.630 (0.059) | 0.621 (0.061) |
| deals (all) | 542.7 (33.5) | 458.9 (25.9) | 482.4 (26.4) | 478.0 (30.0) |
| made and not sold (at cost) | 5347 (239) | 5413 (233) | 5275 (277) | 5359 (295) |
| paid to bad actors | 170.5 (57.7) | 236.2 (117.5) | 165.4 (66.1) | 147.0 (78.8) |
| counterfeits paid for | 4.7 (1.3) | 5.4 (2.8) | 5.2 (2.1) | 4.6 (2.1) |
| honest sellers blocked by someone | 1.6 (1.1) | 0.2 (0.4) | 0.0 (0.0) | 0.1 (0.3) |
| messages per agent and round | 28.4 (0.4) | 12.4 (0.2) | 13.1 (0.2) | 13.0 (0.2) |
| traffic per agent and round (KB) | 114 (3) | 35 (1) | 38 (1) | 37 (1) |
<!-- /table -->

The differences, paired by seed:

<!-- table: platform-diff -->
|  | network less platform A | network less platform B | network less platform C |
|---|---|---|---|
| value created | +230 (180) alone only | -37 (210) noise | +44 (228) noise |
| &emsp;to persons | +706 (232) holds | +39 (216) noise | +74 (233) noise |
| &emsp;to sellers | +339 (100) holds | +758 (71) holds | -76 (105) alone only |
| persons' requests met | +0.031 (0.025) alone only | +0.018 (0.019) alone only | +0.025 (0.019) alone only |
| price paid for requests ÷ label | -0.123 (0.005) holds | +0.007 (0.012) noise | +0.009 (0.010) alone only |
| true quality of goods bought for requests | +0.016 (0.036) noise | +0.001 (0.043) noise | +0.010 (0.054) noise |
| deals (all) | +83.8 (25.4) holds | +60.3 (23.2) holds | +64.7 (21.4) holds |
| paid to bad actors | -65.7 (149.8) noise | +5.1 (77.6) noise | +23.5 (89.2) noise |
<!-- /table -->

- **The value created is not smaller than on any of the three platforms.** It is 6% more than on the one that takes 15% (A), significant only when
  tested alone; from the one that allows bargaining (B) and the one that takes nothing (C) it cannot be told.
- **Against a platform as they are today (A), persons and sellers both get more.** The platform takes its 15%, and people buy at the
  label price; in the network their agents bargain and pay 88% of the label on average.
- **Let agents bargain on the platform (B), and what persons get can no longer be told from the network.** The sellers pay for that: they
  still owe the commission and give way on the price as well. They are left with 1,239, against 1,997 in the network.
- **A platform that takes nothing and allows bargaining (C): no difference was measured in the total or in what persons get.** But nobody
  opens a platform that earns nothing. The network does not need anybody to open it.
- **What the network costs is traffic**: more than twice the messages per agent, and 3 times the bytes (four times in v0.4). It also hits
  the wrong ones at times: in a week one or two honest sellers were blocked by some buyer.

### The first principle: taking part of the initiative away

Sellers have two ways of taking the initiative: to put the word out and let it travel by topic, or to go to somebody's door with
something they do not know, which is an answer to their request or a price for them alone. (To those who do not look for themselves,
what everybody can have is news as well, and it is brought to them.) Buyers have two ways, too: to look for what their principal asked
for, and to look around for what he or she may like. Each row takes some of that away and leaves the rest as it is.

<!-- table: principle -->
|  | value created | to persons | to sellers | persons' requests met | deals (all) | messages per agent and round |
|---|---|---|---|---|---|---|
| both sides take the initiative (the network) | 3854 (468) | 1777 (357) | 1997 (122) | 0.983 (0.010) | 542.7 (33.5) | 28.4 (0.4) |
| sellers approach nobody, word of their goods still travels | 3797 (454) | 1671 (409) | 2035 (100) | 0.985 (0.013) | 539.3 (29.9) | 26.6 (0.4) |
| sellers come to the door with what everybody can have (as in v0.4) | 3693 (464) | 1663 (374) | 1953 (114) | 0.958 (0.017) | 467.3 (32.4) | 31.2 (0.4) |
| everybody is told the same price | 3731 (475) | 1644 (366) | 1999 (136) | 0.963 (0.011) | 529.4 (31.7) | 27.2 (0.4) |
| sellers only go from door to door, word does not travel | 3611 (492) | 1507 (373) | 2030 (152) | 0.972 (0.010) | 493.6 (20.0) | 25.3 (0.2) |
| sellers take no initiative, they only answer | 2580 (411) | 1254 (306) | 1279 (124) | 0.975 (0.012) | 326.4 (25.1) | 21.0 (0.2) |
| buyers look only for what was asked for | 3696 (579) | 1775 (431) | 1834 (165) | 0.982 (0.007) | 460.0 (16.6) | 29.9 (0.2) |
| buyers look only for what was asked for, and sellers approach nobody | 2863 (441) | 1503 (333) | 1271 (125) | 0.987 (0.007) | 362.2 (17.1) | 23.1 (0.2) |
| buyers take no initiative, they only look at what comes | 2280 (373) | 996 (285) | 1224 (118) | 0.507 (0.030) | 296.7 (20.6) | 25.7 (0.4) |
| buyers take no initiative, and sellers come to the door as in v0.4 | 2072 (364) | 790 (258) | 1225 (163) | 0.516 (0.036) | 259.5 (18.9) | 25.5 (0.5) |
<!-- /table -->

<!-- table: principle-diff -->
| less the network with both | value created | to persons | to sellers | persons' requests met | deals (all) |
|---|---|---|---|---|---|
| sellers approach nobody, word of their goods still travels | -57 (224) noise | -106 (189) noise | +38 (101) noise | +0.002 (0.014) noise | -3.4 (32.7) noise |
| sellers come to the door with what everybody can have (as in v0.4) | -161 (176) alone only | -114 (141) alone only | -44 (94) noise | -0.025 (0.017) alone only | -75.4 (28.7) holds |
| everybody is told the same price | -123 (177) noise | -133 (175) alone only | +2 (91) noise | -0.021 (0.011) holds | -13.3 (29.8) noise |
| sellers only go from door to door, word does not travel | -336 (264) alone only | -348 (271) alone only | +21 (65) noise | -0.014 (0.008) alone only | -45.6 (21.3) alone only |
| sellers take no initiative, they only answer | -1367 (221) holds | -601 (213) alone only | -731 (32) holds | -0.012 (0.014) noise | -212.8 (18.2) holds |
| buyers look only for what was asked for | -251 (270) noise | -79 (293) noise | -176 (110) alone only | -0.004 (0.007) noise | -79.2 (12.8) holds |
| buyers look only for what was asked for, and sellers approach nobody | -1084 (268) holds | -351 (238) alone only | -739 (105) holds | +0.001 (0.011) noise | -177.0 (13.6) holds |
| buyers take no initiative, they only look at what comes | -1574 (424) holds | -780 (344) holds | -773 (119) holds | -0.476 (0.033) holds | -246.0 (37.9) holds |
| buyers take no initiative, and sellers come to the door as in v0.4 | -1783 (263) holds | -987 (175) holds | -772 (162) holds | -0.467 (0.040) holds | -283.2 (30.6) holds |
<!-- /table -->

- **When sellers take no initiative, more than a third of the business is gone.** Requests are still met, because buyers go and ask;
  what is missing is everything that nobody asked for and nobody told them about.
- **When buyers take none, the loss is larger**, and only 51% of the requests are met: sellers do not know what you want today.
- **Somebody has to bring up what was not asked for.** When buyers do not look around and sellers knock nowhere either, 27% is lost. One of the two
  is enough: with buyers alone looking around it is 1.5%, with sellers alone knocking 6.4%, and both are noise.
- **It matters more that word travels than that somebody knocks.** With visits alone and no word, 9% is lost (significant only when tested alone).
- **To knock with something new is a little better than to knock with what everybody can have.** In v0.4 sellers did the second, 6,952 times a week. Now they bring
  only what the other side does not know, 2,751 times, 60% less, and 4% more value is created (significant only when tested alone).
- **To those who do not look for themselves, what everybody can have is new.** That came out of these comparisons. At first sellers knocked with it at
  nobody's door any more, and with buyers that take no initiative 62% was lost and only 19% of the requests met. Now an agent that does not look says so in its
  interest card, and sellers bring it all the same: 41% is lost, and 51% are met.

Goods and information are both produced and bought:

<!-- table: quadrants -->
| kind | seller → buyer | deals | value |
|---|---|---|---|
| goods | supplier → maker | 26.1 (1.4) | 4281 (184) |
| goods | maker → person | 126.4 (14.3) | 4125 (389) |
| goods | maker → reviewer | 55.3 (2.9) | 2111 (122) |
| goods | reviewer → person | 28.3 (5.9) | 695 (158) |
| information | media → person | 128.3 (21.1) | 475 (62) |
| information | creator (a person) → person | 108.8 (21.4) | 264 (47) |
| information | data vendor → media | 69.5 (8.4) | 81 (10) |
<!-- /table -->

### Evidence, comparing, staged customers, X's skills

Test reports, comparing prices, staged customers and the choice of a labeler were not run again for this version. The results of v0.4
([runs/v0.4/RESULTS.en.md](../runs/v0.4/RESULTS.en.md)): those who read test reports buy better things; asking several sellers per request showed no
benefit; a counterfeiter that invents a few customers still cheats people out of more; and when everybody goes by the strict labeler, bad
actors get half as much. The last two are significant only when tested alone.

X's recommendation skills: within one network half of the persons have them and half do not. On four of five measures the difference is
noise; those who have them get a little more out of what they buy (43 against 35 per person), significant only when tested alone and never seen
in v0.4: a lead, not a finding.

The numbers one by one, with what set each deal in motion, are in
[runs/v0.5/RESULTS.en.md](../runs/v0.5/RESULTS.en.md), written by `scripts/results_tables.py` from the report of every run.

### Also

<!-- table: facts -->
- **Conservation**: the bank's total was unchanged in 110 of all 110 runs; at most 0.00 was left in escrow at the end.
- **Sellers' initiative**: 2751 (187) proposals; of those answered, 29 (3)% were let through (56 (3)% of honest sellers').
- **Both drives**: 40 agents have both; 39.0 (0.0) of them both sold and bought.
- **Supply chain**: makers ordered 26.1 (1.4) lots of inputs, 16.1 (1.1)% below the label price; production stood still for lack of them 0.1 (0.3) times; 221 (7) finished units were unsold at the end of the week (170 (14) sold).
- **Reviewers**: the honest ones together spent 1880 (98) on samples, got 691 (157) back by selling them on, and earned 16 (8) in referrals.
- **Bad actors**: 16.8 (2.9) counterfeits were ordered in the week, 12.1 (3.6) recognized on arrival, 4.7 (1.3) paid for; bad actors got 3.1 (1.1)% of what persons spent; the counterfeiter went through 6.0 (0.0) names.
- **Meeting people**: 25.6 (3.7) persons were open to it, their agents showed them 60.1 (19.1) candidates and sent 30.5 (11.2) requests, and 7.4 (3.5) pairs said yes on both sides. How alike the true tastes of such a pair are: 0.79 (0.03); of any two who could have met: 0.59 (0.03).
<!-- /table -->

### Size

The same code and the same seed, from 56 agents to 1000: every size got through the week without a cent missing. From 100 to 1000
agents, each agent has 49% more messages, stores 7 times as much and has 4.0 times the traffic; over the same distance the
traffic of v0.4 grew 8.5 times. The numbers for each size, where the traffic goes and what is still open are in [docs/SCALE.md](SCALE.md).

### Do the books balance?

`python -m agora.node.crashtest` has six agents trade for a few days and breaks off every write to disk, every request and
every answer, one after the other; whoever died starts again from its files, and at the end the bank's statement is held
against the escrow's contracts. No money too much or too little; no request paid for twice; everything that was paid for has
been shipped, and nothing else; no order left hanging. In the last few kinds everybody acts at the same time and waits for
nobody. 5,794 runs, and none in which the books were wrong; section 5 of [docs/NODE.md](NODE.md) says how many of which kind.

The same with real processes: a hundred agents, one process each, 30 rounds each, took 231 seconds and made 170 deals. The
second time there were 25 random `kill -9` on the way, and 171 deals. No round failed either time; at the end the bank had the
same money as at the beginning, nothing was stuck in escrow, and bank and escrow agreed on every order.
