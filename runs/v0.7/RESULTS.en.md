# v0.7: the numbers

Made by `python scripts/results_v07.py runs/v0.7` from the runs in this folder. Every difference is paired by seed; 95% is a Student t interval, and p comes from an exact permutation test over the signs of the paired differences.

Two things to know before reading the tables (the fifteenth verification): **the interval and the p come from two different tests** - the interval is the normal approximation, the p is exact. In a few rows the interval excludes zero while p is above 0.05 (counts, being discrete, do this more easily); there the p is the one to believe. **Over ten seeds the smallest p the test can give is 0.002** (the identity and its mirror are always counted among the 1024 sign patterns), so "p = 0.002" reads as "all ten seeds went the same way", not as anything finer.

## 1. Ten seeds (a week of the market, 56 agents)

### 1.1 Made to order, every maker can make everything (a stand-in reads)

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | made to order | nothing to order | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.864 | 0.786 | +0.078 | +0.048 … +0.107 | 0.004 |
| requests met (of) | 75.0 | 68.1 | +6.9 | +4.2 … +9.6 | 0.004 |
| requests made | 86.9 | 86.6 | +0.3 | -3.0 … +3.6 | 0.891 |
|   of them called as described and not wanted | 0.2 | 0.2 | +0.0 | -0.3 … +0.3 | 1.000 |
| honest goods sent back | 2.7 | 4.1 | -1.4 | -2.9 … +0.1 | 0.070 |
| bad sellers labelled | 6.4 | 6.3 | +0.1 | -0.4 … +0.6 | 1.000 |
| counterfeits paid for | 4.7 | 5.5 | -0.8 | -3.0 … +1.4 | 0.488 |
| made to order | 27.6 | 0.0 | +27.6 | +23.8 … +31.4 | 0.002 |
|   of them bought | 20.0 | 0.0 | +20.0 | +16.9 … +23.1 | 0.002 |
|   of them bought by who asked | 12.3 | 0.0 | +12.3 | +10.0 … +14.6 | 0.002 |
| honest makers' batches at a guess | 1.0 | 0.0 | +1.0 | +0.3 … +1.7 | 0.031 |
| value created | 1899.1 | 1912.0 | -12.9 | -147.9 … +122.1 | 0.838 |
|   to persons | 726.4 | 781.2 | -54.8 | -178.9 … +69.3 | 0.328 |
|   to sellers | 1138.4 | 1096.9 | +41.5 | -10.8 … +93.9 | 0.105 |
| made and not sold, at cost | 3227.7 | 3471.1 | -243.4 | -618.7 … +131.9 | 0.174 |
| questions, buyers | 153.8 | 163.3 | -9.5 | -21.4 … +2.4 | 0.113 |
| questions, sellers | 119.6 | 73.1 | +46.5 | +35.9 … +57.1 | 0.002 |

### 1.2 ... each maker has half of the choices

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | half the choices | nothing to order | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.822 | 0.786 | +0.036 | +0.010 … +0.062 | 0.012 |
| requests met (of) | 73.3 | 68.1 | +5.2 | +2.3 … +8.1 | 0.006 |
| requests made | 89.3 | 86.6 | +2.7 | +0.3 … +5.1 | 0.047 |
|   of them called as described and not wanted | 0.3 | 0.2 | +0.1 | -0.3 … +0.5 | 1.000 |
| honest goods sent back | 4.1 | 4.1 | +0.0 | -2.1 … +2.1 | 1.000 |
| bad sellers labelled | 6.0 | 6.3 | -0.3 | -0.8 … +0.2 | 0.375 |
| counterfeits paid for | 5.5 | 5.5 | +0.0 | -1.8 … +1.8 | 1.000 |
| made to order | 11.6 | 0.0 | +11.6 | +8.4 … +14.8 | 0.002 |
|   of them bought | 8.1 | 0.0 | +8.1 | +5.6 … +10.6 | 0.002 |
|   of them bought by who asked | 5.2 | 0.0 | +5.2 | +3.3 … +7.1 | 0.002 |
| honest makers' batches at a guess | 1.2 | 0.0 | +1.2 | +0.6 … +1.8 | 0.008 |
| value created | 1875.5 | 1912.0 | -36.5 | -127.1 … +54.1 | 0.379 |
|   to persons | 723.9 | 781.2 | -57.4 | -157.1 … +42.3 | 0.221 |
|   to sellers | 1116.9 | 1096.9 | +20.1 | -16.1 … +56.3 | 0.236 |
| made and not sold, at cost | 3261.7 | 3471.1 | -209.4 | -620.8 … +202.0 | 0.275 |
| questions, buyers | 157.7 | 163.3 | -5.6 | -20.7 … +9.5 | 0.422 |
| questions, sellers | 125.9 | 73.1 | +52.8 | +36.0 … +69.6 | 0.002 |

### 1.3 The difference between the two

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | every choice | half | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.864 | 0.822 | +0.042 | +0.009 … +0.075 | 0.020 |
| requests met (of) | 75.0 | 73.3 | +1.7 | -1.9 … +5.3 | 0.336 |
| requests made | 86.9 | 89.3 | -2.4 | -4.6 … -0.2 | 0.055 |
|   of them called as described and not wanted | 0.2 | 0.3 | -0.1 | -0.3 … +0.1 | 1.000 |
| honest goods sent back | 2.7 | 4.1 | -1.4 | -3.2 … +0.4 | 0.141 |
| bad sellers labelled | 6.4 | 6.0 | +0.4 | -0.1 … +0.9 | 0.219 |
| counterfeits paid for | 4.7 | 5.5 | -0.8 | -2.4 … +0.8 | 0.406 |
| made to order | 27.6 | 11.6 | +16.0 | +12.6 … +19.4 | 0.002 |
|   of them bought | 20.0 | 8.1 | +11.9 | +10.0 … +13.8 | 0.002 |
|   of them bought by who asked | 12.3 | 5.2 | +7.1 | +5.2 … +9.0 | 0.002 |
| honest makers' batches at a guess | 1.0 | 1.2 | -0.2 | -0.7 … +0.3 | 0.625 |
| value created | 1899.1 | 1875.5 | +23.6 | -84.3 … +131.5 | 0.627 |
|   to persons | 726.4 | 723.9 | +2.6 | -94.2 … +99.3 | 0.955 |
|   to sellers | 1138.4 | 1116.9 | +21.5 | -29.6 … +72.6 | 0.342 |
| made and not sold, at cost | 3227.7 | 3261.7 | -34.0 | -160.2 … +92.2 | 0.545 |
| questions, buyers | 153.8 | 157.7 | -3.9 | -10.8 … +3.0 | 0.252 |
| questions, sellers | 119.6 | 125.9 | -6.3 | -19.2 … +6.6 | 0.309 |

### 1.4 Returns that say why, in a market where nobody reads

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | says why | says nothing | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.731 | 0.641 | +0.091 | +0.052 … +0.129 | 0.002 |
| requests met (of) | 64.7 | 60.3 | +4.4 | +0.9 … +7.9 | 0.016 |
| requests made | 88.3 | 94.3 | -6.0 | -9.4 … -2.6 | 0.008 |
| sent back: not what was asked for | 73.0 | 53.2 | +19.8 | +4.7 … +34.9 | 0.021 |
| paid for, and not what was asked for | 7.4 | 8.0 | -0.6 | -2.5 … +1.3 | 0.559 |
|   of them called as described and not wanted | 73.0 | 0.0 | +73.0 | +59.1 … +86.9 | 0.002 |
| honest goods sent back | 61.3 | 40.7 | +20.6 | +8.5 … +32.7 | 0.006 |
| honest sellers labelled | 0.0 | 9.0 | -9.0 | -9.7 … -8.3 | 0.002 |
| bad sellers labelled | 6.5 | 6.9 | -0.4 | -0.8 … -0.0 | 0.125 |
| counterfeits paid for | 6.0 | 5.8 | +0.2 | -2.0 … +2.4 | 0.930 |
| value created | 1694.6 | 1461.2 | +233.4 | +139.6 … +327.2 | 0.002 |
|   to persons | 598.4 | 521.8 | +76.6 | -41.7 … +194.9 | 0.174 |
|   to sellers | 1064.3 | 913.8 | +150.5 | +86.4 … +214.6 | 0.002 |
| made and not sold, at cost | 3006.1 | 3359.3 | -353.3 | -594.8 … -111.7 | 0.023 |

### 1.5 ... in a market where everybody reads (a stand-in)

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | says why | says nothing | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.786 | 0.806 | -0.020 | -0.045 … +0.005 | 0.102 |
| requests met (of) | 68.1 | 70.3 | -2.2 | -4.9 … +0.5 | 0.117 |
| requests made | 86.6 | 87.2 | -0.6 | -2.5 … +1.3 | 0.562 |
|   of them called as described and not wanted | 0.2 | 0.0 | +0.2 | -0.3 … +0.7 | 1.000 |
| honest goods sent back | 4.1 | 5.0 | -0.9 | -2.3 … +0.5 | 0.258 |
| honest sellers labelled | 0.0 | 0.1 | -0.1 | -0.3 … +0.1 | 1.000 |
| bad sellers labelled | 6.3 | 6.2 | +0.1 | -0.3 … +0.5 | 1.000 |
| counterfeits paid for | 5.5 | 6.1 | -0.6 | -1.6 … +0.4 | 0.305 |
| value created | 1912.0 | 1886.4 | +25.6 | -60.8 … +111.9 | 0.547 |
|   to persons | 781.2 | 747.8 | +33.4 | -25.6 … +92.3 | 0.246 |
|   to sellers | 1096.9 | 1103.1 | -6.2 | -46.4 … +33.9 | 0.715 |
| made and not sold, at cost | 3471.1 | 3453.9 | +17.2 | -157.1 … +191.5 | 0.828 |
| questions, buyers | 163.3 | 163.2 | +0.1 | -5.3 … +5.5 | 1.000 |
| questions, sellers | 73.1 | 75.1 | -2.0 | -6.4 … +2.4 | 0.438 |

### 1.6 ... with makers also making batches at a guess (the fifteenth verification: recorded all along, in no table until now)

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | made to order | and batches at a guess too | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.864 | 0.859 | +0.005 | -0.031 … +0.042 | 0.740 |
| requests met (of) | 75.0 | 74.1 | +0.9 | -2.9 … +4.7 | 0.637 |
| requests made | 86.9 | 86.5 | +0.4 | -2.6 … +3.4 | 0.844 |
| paid for, and not what was asked for | 0.1 | 0.0 | +0.1 | -0.1 … +0.3 | 1.000 |
|   of them called as described and not wanted | 0.2 | 0.3 | -0.1 | -0.3 … +0.1 | 1.000 |
| honest goods sent back | 2.7 | 3.4 | -0.7 | -2.4 … +1.0 | 0.430 |
| honest sellers labelled | 0.0 | 0.1 | -0.1 | -0.3 … +0.1 | 1.000 |
| bad sellers labelled | 6.4 | 6.5 | -0.1 | -0.5 … +0.3 | 1.000 |
| counterfeits paid for | 4.7 | 5.5 | -0.8 | -2.2 … +0.6 | 0.289 |
| made to order | 27.6 | 26.1 | +1.5 | -4.0 … +7.0 | 0.586 |
|   of them bought | 20.0 | 18.4 | +1.6 | -1.5 … +4.7 | 0.312 |
|   of them bought by who asked | 12.3 | 11.7 | +0.6 | -2.3 … +3.5 | 0.719 |
| honest makers' batches at a guess | 1.0 | 8.2 | -7.2 | -11.5 … -2.9 | 0.002 |
| value created | 1899.1 | 1830.5 | +68.6 | -63.0 … +200.1 | 0.260 |
|   to persons | 726.4 | 687.5 | +39.0 | -75.1 … +153.0 | 0.453 |
|   to sellers | 1138.4 | 1113.0 | +25.4 | -38.1 … +88.9 | 0.379 |
| made and not sold, at cost | 3227.7 | 3469.3 | -241.6 | -496.2 … +12.9 | 0.066 |
| questions, buyers | 153.8 | 156.9 | -3.1 | -13.9 … +7.7 | 0.535 |
| questions, sellers | 119.6 | 110.1 | +9.5 | -4.4 … +23.4 | 0.160 |

## 2. A week with Opus (seed 41, not used before; a quarter of the agents have the model)

Each of the twelve sub-agents that answered reported its own model as `claude-opus-5` (v0.6's reported `claude-opus-5-6`); every answer line carries what was reported.

These two weeks were run before the version that writes those two numbers down (`needs_met_of`, added here). The fifteenth verification replayed both weeks with a probe of its own and measured: **9/10 reading and 8/11 deciding** for the three persons with the model, and 69/92 and 68/88 for the other 21. So "0.9 to 0.727" is **one need fewer met and one need more raised**: Fisher's exact test on those two gives p = 0.59.

|  | reads, the rules decide | it decides |
|---|---|---|
| the whole market: requests made | 98 | 95 |
| the whole market: met | 71 | 71 |
| the whole market: share met | 0.724 | 0.747 |
| value created | 1898.46 | 2009.57 |
| to persons | 623.97 | 898.34 |
| persons with the model: surplus each | 14.06 | 56.29 |
| persons with the model: needs met | 0.9 | 0.727 |
|   (met / raised) | - | - |
| the others: surplus each | 27.71 | 34.74 |
| the others: needs met | 0.75 | 0.773 |
|   (met / raised) | - | - |
| made to order / of them bought | 11 / 4 | 13 / 9 |
| questions to the model | 43 | 211 |
| decisions the code stopped | 0 | 2 |
| made and not sold, at cost | 2933.03 | 3074.36 |
