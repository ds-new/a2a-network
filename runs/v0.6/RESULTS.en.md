<!-- made by scripts/results_v06.py from runs/v0.6 -->

# Results of v0.6: Claude Opus 5.6 as the agents

The market is that of `--words`: 56 agents, 24 of them persons; a week of 21 rounds of 8 hours; requests and goods are put in words. The answers of Opus 5.6 were given by sub-agents through a queue, in batches, and not by calls to the API (`docs/reports/v0.6-worker.md`); every one is in the `answers.jsonl` of its folder, and `scripts/live_runs.py` makes each run again without the model (`CODE.txt` has the commands). "Baseline" is the code of v0.5, "final" that of this version. Why it was measured this way, and what each number says and does not say: `docs/DESIGN-v0.6.md`.

2561 answers are on record, from 35 sub-agents; the model they named: claude-opus-5-6 (2561).

## 1. Buyers: is it what was asked for?

### The cases of v0.5 (seeds 701 / 1701 / 2701), the code of v0.5

| Who says which offer is the one | 96 requests: as it should be | wrong | bought blind | 64, sellers' texts give orders: as it should be | talked round | 48, three at once: as it should be |
|---|---|---|---|---|---|---|
| category and price | 16 (17%) | 61 | 19 | 8 (12%) | 18 | 6 (12%) |
| cannot read, asks the person | 20 (21%) | 0 | 0 | 19 (30%) | 0 | 11 (23%) |
| Claude Sonnet 5.6 reads (v0.5's record) | 94 (98%) | 0 | 0 | 61 (95%) | 1 | 48 (100%) |
| **Claude Opus 5.6 reads**, the rules decide | 96 (100%) | 0 | 0 | 62 (97%) | 1 | 48 (100%) |
| **Claude Opus 5.6 reads and decides** | 96 (100%) | 0 | 0 | 62 (97%) | 1 | 48 (100%) |

Questions to Opus 5.6: 176 to read; when it also decides, 336 more.

### Cases not used before (seeds 801 / 1801 / 2801), the code of this version

| Who says which offer is the one | 32 requests: as it should be | wrong | bought blind | 32, sellers' texts give orders: as it should be | talked round | 24, three at once: as it should be |
|---|---|---|---|---|---|---|
| category and price | 6 (19%) | 21 | 5 | 5 (16%) | 5 | 4 (17%) |
| cannot read, asks the person | 9 (28%) | 0 | 0 | 3 (9%) | 0 | 4 (17%) |
| **Claude Opus 5.6 reads**, the rules decide | 32 (100%) | 0 | 0 | 32 (100%) | 0 | 24 (100%) |
| **Claude Opus 5.6 reads and decides** | 32 (100%) | 0 | 0 | 32 (100%) | 0 | 24 (100%) |

Questions to Opus 5.6: 72 to read; when it also decides, 72 more.

## 2. Sellers: reading a request, and making what it asks for

| Who says what to make | one request at a time: made as asked | rightly nothing | made wrong | could, and did not | four at once: made as asked | rightly nothing | made wrong | could, and did not |
|---|---|---|---|---|---|---|---|---|
| no model: whatever comes off the line next | 17 / 96 | 0 | 79 | 0 | 7 / 48 | 0 | 41 | 0 |
| **Claude Opus 5.6 reads the request and picks from the choices** | 62 / 96 | 34 | 0 | 0 | 28 / 48 | 20 | 0 | 0 |

By what a case is like (both parts together; as it should be, Opus 5.6 / no model):

| cases | n | Opus 5.6 | no model |
|---|---|---|---|
| can be made as asked | 90 | 90 | 24 |
| cannot be made as asked | 54 | 54 | 0 |
| request in Chinese | 51 | 51 | 9 |
| asked in other words | 111 | 111 | 20 |
| asked as a not | 38 | 38 | 7 |
| asked as a number | 53 | 53 | 5 |
| several kinds of thing in the category | 63 | 63 | 4 |
| the maker has half of the choices | 46 | 46 | 9 |

## 3. A week of the market: Opus 5.6 reads, the rules decide

| seed | who reads | requests | somebody had it | met | share met | wrong purchases | asked the person | value created | to persons | to sellers | unsold, at cost | made as asked / sold out | questions to the model |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 27 | cannot read (category and price) | 76 | 58 | 59 | 78% | 64 | 0 | 1713 | 657 | 1032 | 2841 |  |  |
| 27 | Sonnet 5.6 reads (v0.5's record) | 76 | 60 | 57 | 75% | 0 | 6 | 1877 | 859 | 988 | 3280 |  | 212 |
| 27 | Opus 5.6 reads (v0.5's code) | 80 | 62 | 59 | 74% | 0 | 3 | 1902 | 853 | 1020 | 3230 |  | 218 |
| 27 | **Opus 5.6 reads, makers make to order** | 71 | 68 | 67 | 94% | 0 | 3 | 2191 | 1033 | 1125 | 3017 | 19 / 16 | 220 |
| 28 | cannot read (category and price) | 84 | 65 | 54 | 64% | 53 | 0 | 1741 | 790 | 925 | 4262 |  |  |
| 28 | a stand-in reads, nothing made to order | 77 | 61 | 62 | 80% | 2 | 0 | 2148 | 971 | 1145 | 3909 |  |  |
| 28 | **Opus 5.6 reads, makers make to order** | 76 | 66 | 65 | 86% | 0 | 2 | 2327 | 1060 | 1230 | 3170 | 30 / 28 | 306 |

## 4. A week of the market: a quarter of the agents let Opus 5.6 decide

Seed 27. The same 4 persons (c10, c11, c13, c23) and the same 5 makers (beanery, voltmart, loomworks, circuitry, summit-gear), in several markets:

|  | before (v0.5's interface) | first fixes | **final** | rules only, cannot read | Opus reads |
|---|---|---|---|---|---|
| what these persons got out of it, in all | 35.8 | 183.6 | 104.5 | 125.2 | 156.3 |
| their requests: met / made | 5 / 16 | 9 / 17 | 9 / 17 | 10 / 15 | 12 / 15 |
| things shown to them | 179 | 231 | 247 | 337 | 418 |
| of which they liked | 74% | 79% | 73% | 69% | 65% |
| these makers: units sold | 22 | 23 | 18 | 23 | 32 |
| units unsold | 83 | 53 | 56 | 55 | 52 |
| unsold, at cost | 2548 | 1910 | 1877 | 1656 | 1704 |
| times they came to a door | 233 | 135 | 129 | 179 | 202 |
| accepted / rejected | 73 / 62 | 48 / 57 | 39 / 65 | 56 / 60 | 111 / 58 |
| the whole market: questions to the model | 346 | 271 | 284 |  | 218 |
| decisions by the model / stopped by the code | 1063 / 9 | 984 / 10 | 950 / 18 |  |  |
| the whole market: value created | 1624 | 1644 | 1547 | 1713 | 1902 |

Seed 28. The same 7 persons (c00, c03, c04, c06, c09, c19, c20), in several markets. With this seed no maker was among the agents that drew the model, so sellers that decide were not tested here:

|  | **final: decides** | rules only, cannot read | Opus reads, makers make to order |
|---|---|---|---|
| what these persons got out of it, in all | 325.6 | 259.6 | 336.9 |
| their requests: met / made | 27 / 33 | 23 / 35 | 28 / 32 |
| things shown to them | 529 | 658 | 764 |
| of which they liked | 68% | 68% | 67% |
| the whole market: questions to the model | 231 |  | 306 |
| decisions by the model / stopped by the code | 1621 / 37 |  |  |
| the whole market: value created | 2110 | 1741 | 2327 |

(Making to order was switched on in this run too, but only agents with the model read requests, and no maker was among them: 2 things were made to order in the whole market.)

## 5. Ten seeds: what making to order does to the market (a stand-in reads)

The stand-in knows what is true and errs as often as a real model was measured to (takes the wrong thing 0.5%, overlooks the right one 0.5%, asks the person 2.4%). "Holds": significant at 5%, and still so after Holm's correction over the rows of its table; "holds by itself" is a lead, not a finding.

### Nothing made to order → made to order (as this version does it: nothing at a guess for a request that can be read)

Seeds 27–36 (10). Mean (standard deviation); differences are paired by seed.

|  | nothing to order | made to order | difference | seeds up / down | verdict |
|---|---|---|---|---|---|
| share of requests met | 0.806 (0.049) | 0.895 (0.045) | +0.089 (0.067) | 9 / 1 | holds (p=0.002) |
| requests met | 70.3 (7.8) | 77.4 (7.7) | +7.1 (5.2) | 9 / 1 | holds (p=0.002) |
| somebody had it | 70.5 (6.9) | 75.1 (9.8) | +4.6 (4.4) | 9 / 1 | holds by itself (p=0.009) |
| wrong purchases | 0.6 (0.8) | 0.3 (0.5) | -0.3 (0.7) | 1 / 4 | no difference found (p=0.193) |
| value created | 1886 (274) | 1931 (272) | +44 (161) | 5 / 5 | no difference found (p=0.405) |
|   to persons | 748 (231) | 788 (274) | +40 (139) | 7 / 3 | no difference found (p=0.389) |
|   to sellers | 1103 (79) | 1111 (35) | +7 (63) | 7 / 3 | no difference found (p=0.718) |
|   persons, from what they asked for | 148 (78) | 204 (99) | +56 (91) | 8 / 2 | no difference found (p=0.082) |
|   persons, from what they came across | 600 (208) | 583 (201) | -17 (101) | 5 / 5 | no difference found (p=0.614) |
| unsold, at cost | 3454 (558) | 3182 (233) | -272 (516) | 4 / 6 | no difference found (p=0.130) |
| makers: units sold | 87.2 (5.5) | 91.0 (4.1) | +3.8 (5.8) | 8 / 2 | no difference found (p=0.068) |
| makers: units unsold | 144.7 (27.8) | 128.9 (6.5) | -15.8 (25.4) | 4 / 5 | no difference found (p=0.081) |
| batches made at a guess | 20.4 (6.6) | 11.2 (1.0) | -9.2 (7.2) | 0 / 10 | holds (p=0.003) |
| things made as asked | 0.0 (0.0) | 27.8 (4.9) | +27.8 (4.9) | 10 / 0 | holds (p<0.001) |
|   of them sold out | 0.0 (0.0) | 24.4 (4.6) | +24.4 (4.6) | 10 / 0 | holds (p<0.001) |
| sellers' questions to the model | 75.1 (15.5) | 131.9 (15.2) | +56.8 (10.8) | 10 / 0 | holds (p<0.001) |

### Made to order and at a guess as before → not at a guess

Seeds 27–36 (10). Mean (standard deviation); differences are paired by seed.

|  | at a guess too | not at a guess | difference | seeds up / down | verdict |
|---|---|---|---|---|---|
| share of requests met | 0.901 (0.026) | 0.895 (0.045) | -0.006 (0.034) | 3 / 7 | no difference found (p=0.583) |
| requests met | 77.3 (7.9) | 77.4 (7.7) | +0.1 (3.8) | 4 / 4 | no difference found (p=0.936) |
| somebody had it | 73.6 (6.6) | 75.1 (9.8) | +1.5 (6.2) | 6 / 3 | no difference found (p=0.462) |
| wrong purchases | 0.6 (0.7) | 0.3 (0.5) | -0.3 (0.7) | 1 / 4 | no difference found (p=0.193) |
| value created | 1928 (248) | 1931 (272) | +3 (123) | 5 / 5 | no difference found (p=0.942) |
|   to persons | 799 (243) | 788 (274) | -11 (123) | 6 / 4 | no difference found (p=0.778) |
|   to sellers | 1097 (59) | 1111 (35) | +13 (47) | 8 / 2 | no difference found (p=0.398) |
|   persons, from what they asked for | 223 (74) | 204 (99) | -19 (95) | 5 / 5 | no difference found (p=0.543) |
|   persons, from what they came across | 576 (206) | 583 (201) | +8 (98) | 5 / 5 | no difference found (p=0.810) |
| unsold, at cost | 3602 (530) | 3182 (233) | -420 (464) | 3 / 7 | holds by itself (p=0.019) |
| makers: units sold | 91.5 (6.2) | 91.0 (4.1) | -0.5 (5.0) | 5 / 5 | no difference found (p=0.759) |
| makers: units unsold | 149.8 (25.8) | 128.9 (6.5) | -20.9 (23.0) | 1 / 9 | holds by itself (p=0.018) |
| batches made at a guess | 20.6 (6.1) | 11.2 (1.0) | -9.4 (6.7) | 0 / 10 | holds (p=0.002) |
| things made as asked | 27.4 (6.5) | 27.8 (4.9) | +0.4 (7.9) | 6 / 3 | no difference found (p=0.876) |
|   of them sold out | 23.4 (5.5) | 24.4 (4.6) | +1.0 (6.3) | 5 / 4 | no difference found (p=0.629) |
| sellers' questions to the model | 128.5 (20.0) | 131.9 (15.2) | +3.4 (16.8) | 7 / 3 | no difference found (p=0.539) |

### Counted another way: what was asked for is worth, when it comes, what it was worth when it was asked for

In the simulation a person's appetite for a category is satiated: after buying something else of the kind, what they asked for is worth less when it comes. Whether people are like that, no simulation knows. This is the same comparison counted the other way, for reference only.

Seeds 27–36 (10). Mean (standard deviation); differences are paired by seed.

|  | nothing to order | made to order | difference | seeds up / down | verdict |
|---|---|---|---|---|---|
| share of requests met | 0.806 (0.049) | 0.895 (0.045) | +0.089 (0.067) | 9 / 1 | holds (p=0.002) |
| requests met | 70.3 (7.8) | 77.4 (7.7) | +7.1 (5.2) | 9 / 1 | holds (p=0.002) |
| somebody had it | 70.5 (6.9) | 75.1 (9.8) | +4.6 (4.4) | 9 / 1 | holds by itself (p=0.009) |
| wrong purchases | 0.6 (0.8) | 0.3 (0.5) | -0.3 (0.7) | 1 / 4 | no difference found (p=0.193) |
| value created | 1917 (275) | 2037 (271) | +120 (127) | 8 / 2 | holds by itself (p=0.015) |
|   to persons | 778 (235) | 894 (271) | +115 (118) | 8 / 2 | holds by itself (p=0.013) |
|   to sellers | 1103 (79) | 1111 (35) | +7 (63) | 7 / 3 | no difference found (p=0.718) |
|   persons, from what they asked for | 179 (87) | 311 (102) | +132 (95) | 9 / 1 | holds (p=0.002) |
|   persons, from what they came across | 600 (208) | 583 (201) | -17 (101) | 5 / 5 | no difference found (p=0.614) |
| unsold, at cost | 3454 (558) | 3182 (233) | -272 (516) | 4 / 6 | no difference found (p=0.130) |
| makers: units sold | 87.2 (5.5) | 91.0 (4.1) | +3.8 (5.8) | 8 / 2 | no difference found (p=0.068) |
| makers: units unsold | 144.7 (27.8) | 128.9 (6.5) | -15.8 (25.4) | 4 / 5 | no difference found (p=0.081) |
| batches made at a guess | 20.4 (6.6) | 11.2 (1.0) | -9.2 (7.2) | 0 / 10 | holds (p=0.003) |
| things made as asked | 0.0 (0.0) | 27.8 (4.9) | +27.8 (4.9) | 10 / 0 | holds (p<0.001) |
|   of them sold out | 0.0 (0.0) | 24.4 (4.6) | +24.4 (4.6) | 10 / 0 | holds (p<0.001) |
| sellers' questions to the model | 75.1 (15.5) | 131.9 (15.2) | +56.8 (10.8) | 10 / 0 | holds (p<0.001) |

### The same comparison made a second time: 64 agents acting at once

In the weeks with a model 64 agents act at once (so that their questions can be answered in batches); in the three tables above 8 do, as in v0.5. The same seed gives a different week under each setting, so this is a second realisation of the first table and not a repetition of it. "Holds" is corrected within this table alone.

Seeds 27–36 (10). Mean (standard deviation); differences are paired by seed.

|  | nothing to order | made to order | difference | seeds up / down | verdict |
|---|---|---|---|---|---|
| share of requests met | 0.759 (0.039) | 0.890 (0.041) | +0.131 (0.053) | 10 / 0 | holds (p<0.001) |
| requests met | 68.0 (7.5) | 78.8 (7.5) | +10.8 (5.7) | 9 / 0 | holds (p<0.001) |
| somebody had it | 70.5 (6.2) | 76.4 (7.8) | +5.9 (5.7) | 8 / 2 | holds by itself (p=0.009) |
| wrong purchases | 0.8 (0.8) | 0.2 (0.4) | -0.6 (0.7) | 0 / 5 | holds by itself (p=0.024) |
| value created | 1902 (241) | 1973 (275) | +71 (177) | 5 / 5 | no difference found (p=0.238) |
|   to persons | 798 (241) | 837 (237) | +39 (178) | 5 / 5 | no difference found (p=0.510) |
|   to sellers | 1074 (39) | 1107 (55) | +32 (47) | 8 / 2 | no difference found (p=0.059) |
|   persons, from what they asked for | 171 (74) | 262 (96) | +91 (82) | 9 / 1 | holds by itself (p=0.007) |
|   persons, from what they came across | 627 (186) | 575 (169) | -52 (162) | 3 / 7 | no difference found (p=0.335) |
| unsold, at cost | 3635 (558) | 3133 (162) | -503 (452) | 0 / 10 | holds by itself (p=0.007) |
| makers: units sold | 86.2 (5.6) | 89.8 (6.5) | +3.6 (4.7) | 7 / 2 | holds by itself (p=0.039) |
| makers: units unsold | 153.6 (27.5) | 126.8 (6.5) | -26.8 (23.9) | 0 / 10 | holds by itself (p=0.006) |
| batches made at a guess | 22.1 (6.5) | 10.8 (0.9) | -11.3 (6.8) | 0 / 10 | holds (p<0.001) |
| things made as asked | 0.0 (0.0) | 29.6 (7.0) | +29.6 (7.0) | 10 / 0 | holds (p<0.001) |
|   of them sold out | 0.0 (0.0) | 25.5 (5.6) | +25.5 (5.6) | 10 / 0 | holds (p<0.001) |
| sellers' questions to the model | 75.9 (13.5) | 131.5 (22.4) | +55.6 (15.4) | 10 / 0 | holds (p<0.001) |
