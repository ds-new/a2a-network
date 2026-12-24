# v0.7: the numbers

Made by `python scripts/results_v07.py runs/v0.7` from the runs in this folder. Every difference is paired by seed; 95% is a Student t interval, and p comes from an exact permutation test over the signs of the paired differences.

## 1. Ten seeds (a week of the market, 56 agents)

### 1.1 Made to order, every maker can make everything (a stand-in reads)

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | made to order | nothing to order | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.861 | 0.786 | +0.075 | +0.045 … +0.105 | 0.004 |
| requests met (of) | 75.2 | 68.1 | +7.1 | +4.0 … +10.2 | 0.004 |
| requests made | 87.4 | 86.6 | +0.8 | -2.5 … +4.1 | 0.645 |
| sent back though as described | 0.2 | 0.2 | +0.0 | -0.3 … +0.3 | 1.000 |
| honest goods sent back | 3.1 | 4.1 | -1.0 | -2.8 … +0.8 | 0.301 |
| honest sellers labelled | 0.1 | 0.0 | +0.1 | -0.1 … +0.3 | 1.000 |
| bad sellers labelled | 6.5 | 6.3 | +0.2 | -0.4 … +0.8 | 0.688 |
| counterfeits paid for | 4.9 | 5.5 | -0.6 | -3.0 … +1.8 | 0.641 |
| made to order | 27.7 | 0.0 | +27.7 | +23.9 … +31.5 | 0.002 |
|   of them bought | 19.8 | 0.0 | +19.8 | +16.7 … +22.9 | 0.002 |
|   of them bought by who asked | 11.1 | 0.0 | +11.1 | +7.7 … +14.5 | 0.002 |
| honest makers' batches at a guess | 1.0 | 0.0 | +1.0 | +0.3 … +1.7 | 0.031 |
| value created | 1905.8 | 1912.0 | -6.2 | -142.3 … +130.0 | 0.926 |
|   to persons | 722.0 | 781.2 | -59.2 | -182.0 … +63.6 | 0.285 |
|   to sellers | 1149.4 | 1096.9 | +52.5 | -1.2 … +106.3 | 0.061 |
| made and not sold, at cost | 3212.3 | 3471.1 | -258.8 | -644.0 … +126.5 | 0.162 |
| questions, buyers | 153.5 | 163.3 | -9.8 | -21.7 … +2.1 | 0.105 |
| questions, sellers | 121.1 | 73.1 | +48.0 | +37.3 … +58.7 | 0.002 |

### 1.2 ... each maker has half of the choices

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | half the choices | nothing to order | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.823 | 0.786 | +0.037 | +0.010 … +0.064 | 0.014 |
| requests met (of) | 73.3 | 68.1 | +5.2 | +2.1 … +8.3 | 0.008 |
| requests made | 89.2 | 86.6 | +2.6 | +0.2 … +5.0 | 0.051 |
| sent back though as described | 0.2 | 0.2 | +0.0 | -0.3 … +0.3 | 1.000 |
| honest goods sent back | 4.0 | 4.1 | -0.1 | -2.0 … +1.8 | 1.000 |
| bad sellers labelled | 6.0 | 6.3 | -0.3 | -0.6 … +0.0 | 0.250 |
| counterfeits paid for | 5.1 | 5.5 | -0.4 | -2.2 … +1.4 | 0.703 |
| made to order | 11.5 | 0.0 | +11.5 | +8.4 … +14.6 | 0.002 |
|   of them bought | 8.0 | 0.0 | +8.0 | +5.5 … +10.5 | 0.002 |
|   of them bought by who asked | 4.9 | 0.0 | +4.9 | +2.5 … +7.3 | 0.004 |
| honest makers' batches at a guess | 1.2 | 0.0 | +1.2 | +0.6 … +1.8 | 0.008 |
| value created | 1881.8 | 1912.0 | -30.2 | -134.4 … +74.0 | 0.516 |
|   to persons | 732.0 | 781.2 | -49.3 | -151.8 … +53.2 | 0.299 |
|   to sellers | 1115.0 | 1096.9 | +18.2 | -17.3 … +53.7 | 0.270 |
| made and not sold, at cost | 3257.7 | 3471.1 | -213.4 | -607.6 … +180.9 | 0.260 |
| questions, buyers | 159.2 | 163.3 | -4.1 | -18.6 … +10.4 | 0.539 |
| questions, sellers | 129.0 | 73.1 | +55.9 | +39.6 … +72.2 | 0.002 |

### 1.3 The difference between the two

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | every choice | half | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.861 | 0.823 | +0.038 | +0.006 … +0.070 | 0.020 |
| requests met (of) | 75.2 | 73.3 | +1.9 | -1.6 … +5.4 | 0.277 |
| requests made | 87.4 | 89.2 | -1.8 | -3.6 … +0.0 | 0.074 |
| sent back though as described | 0.2 | 0.2 | +0.0 | +0.0 … +0.0 | 1.000 |
| honest goods sent back | 3.1 | 4.0 | -0.9 | -2.8 … +1.0 | 0.361 |
| honest sellers labelled | 0.1 | 0.0 | +0.1 | -0.1 … +0.3 | 1.000 |
| bad sellers labelled | 6.5 | 6.0 | +0.5 | +0.1 … +0.9 | 0.062 |
| counterfeits paid for | 4.9 | 5.1 | -0.2 | -2.1 … +1.7 | 0.906 |
| made to order | 27.7 | 11.5 | +16.2 | +13.1 … +19.3 | 0.002 |
|   of them bought | 19.8 | 8.0 | +11.8 | +10.0 … +13.6 | 0.002 |
|   of them bought by who asked | 11.1 | 4.9 | +6.2 | +3.7 … +8.7 | 0.002 |
| honest makers' batches at a guess | 1.0 | 1.2 | -0.2 | -0.7 … +0.3 | 0.625 |
| value created | 1905.8 | 1881.8 | +24.0 | -92.1 … +140.2 | 0.645 |
|   to persons | 722.0 | 732.0 | -9.9 | -108.0 … +88.1 | 0.840 |
|   to sellers | 1149.4 | 1115.0 | +34.4 | -19.1 … +87.8 | 0.152 |
| made and not sold, at cost | 3212.3 | 3257.7 | -45.4 | -222.7 … +131.9 | 0.586 |
| questions, buyers | 153.5 | 159.2 | -5.7 | -12.5 … +1.1 | 0.098 |
| questions, sellers | 121.1 | 129.0 | -7.9 | -20.7 … +4.9 | 0.199 |

### 1.4 Returns that say why, in a market where nobody reads

(10 seeds: 27, 28, 29, 30, 31, 32, 33, 34, 35, 36)

|  | says why | says nothing | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.731 | 0.641 | +0.091 | +0.052 … +0.129 | 0.002 |
| requests met (of) | 64.7 | 60.3 | +4.4 | +0.9 … +7.9 | 0.016 |
| requests made | 88.3 | 94.3 | -6.0 | -9.4 … -2.6 | 0.008 |
| sent back: not what was asked for | 73.0 | 53.2 | +19.8 | +4.7 … +34.9 | 0.021 |
| paid for, and not what was asked for | 7.4 | 8.0 | -0.6 | -2.5 … +1.3 | 0.559 |
| sent back though as described | 73.0 | 0.0 | +73.0 | +59.1 … +86.9 | 0.002 |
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
| sent back though as described | 0.2 | 0.0 | +0.2 | -0.3 … +0.7 | 1.000 |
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

## 2. A week with Opus (seed 41, not used before; a quarter of the agents have the model)

Each of the twelve sub-agents that answered reported its own model as `claude-opus-5` (v0.6's reported `claude-opus-5-6`); every answer line carries what was reported.

|  | reads, the rules decide | it decides |
|---|---|---|
| the whole market: requests made | 98 | 95 |
| the whole market: met | 71 | 71 |
| the whole market: share met | 0.724 | 0.747 |
| value created | 1898.46 | 2009.57 |
| to persons | 623.97 | 898.34 |
| persons with the model: surplus each | 14.06 | 56.29 |
| persons with the model: needs met | 0.9 | 0.727 |
| the others: surplus each | 27.71 | 34.74 |
| the others: needs met | 0.75 | 0.773 |
| made to order / of them bought | 11 / 4 | 13 / 9 |
| questions to the model | 43 | 211 |
| decisions the code stopped | 0 | 2 |
| made and not sold, at cost | 2933.03 | 3074.36 |
