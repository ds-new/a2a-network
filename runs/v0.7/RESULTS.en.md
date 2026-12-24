# v0.7: the numbers

Made by `python scripts/results_v07.py runs/v0.7` from the runs in this folder. Every difference is paired by seed; 95% is a Student t interval, and p comes from an exact permutation test over the signs of the paired differences.

## 1. Ten seeds (a week of the market, 56 agents)

### 1.1 Made to order, every maker can make everything (a stand-in reads)

(8 seeds: 27, 28, 29, 30, 31, 32, 33, 34)

|  | made to order | nothing to order | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.864 | 0.779 | +0.084 | +0.054 … +0.115 | 0.008 |
| requests met (of) | 73.8 | 67.1 | +6.6 | +2.7 … +10.5 | 0.016 |
| requests made | 85.4 | 86.1 | -0.8 | -3.5 … +2.0 | 0.641 |
| sent back though as described | 0.1 | 0.2 | -0.1 | -0.4 … +0.2 | 1.000 |
| honest goods sent back | 3.4 | 4.1 | -0.8 | -3.1 … +1.6 | 0.594 |
| honest sellers labelled | 0.1 | 0.0 | +0.1 | -0.2 … +0.4 | 1.000 |
| bad sellers labelled | 6.5 | 6.2 | +0.2 | -0.3 … +0.8 | 0.625 |
| counterfeits paid for | 4.6 | 5.2 | -0.6 | -2.6 … +1.4 | 0.562 |
| value created | 1920.3 | 1965.1 | -44.7 | -191.3 … +101.8 | 0.500 |
|   to persons | 751.0 | 832.4 | -81.4 | -206.2 … +43.4 | 0.156 |
|   to sellers | 1134.9 | 1097.8 | +37.1 | -22.7 … +96.9 | 0.180 |
| made and not sold, at cost | 3229.6 | 3602.9 | -373.3 | -829.5 … +83.0 | 0.117 |
| questions, buyers | 152.2 | 164.4 | -12.1 | -25.5 … +1.3 | 0.086 |
| questions, sellers | 117.9 | 73.1 | +44.8 | +33.1 … +56.4 | 0.008 |

### 1.2 ... each maker has half of the choices

(7 seeds: 27, 28, 29, 30, 31, 32, 33)

|  | half the choices | nothing to order | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.819 | 0.780 | +0.040 | -0.001 … +0.080 | 0.062 |
| requests met (of) | 71.1 | 66.3 | +4.9 | +0.2 … +9.5 | 0.062 |
| requests made | 87.0 | 85.0 | +2.0 | -0.7 … +4.7 | 0.156 |
| sent back though as described | 0.1 | 0.3 | -0.1 | -0.5 … +0.2 | 1.000 |
| honest goods sent back | 4.0 | 3.9 | +0.1 | -2.5 … +2.8 | 1.000 |
| bad sellers labelled | 6.0 | 6.1 | -0.1 | -0.5 … +0.2 | 1.000 |
| counterfeits paid for | 5.0 | 5.6 | -0.6 | -2.6 … +1.5 | 0.750 |
| value created | 1930.1 | 2016.3 | -86.2 | -203.6 … +31.2 | 0.125 |
|   to persons | 779.1 | 883.9 | -104.8 | -199.3 … -10.3 | 0.062 |
|   to sellers | 1116.8 | 1098.0 | +18.8 | -27.1 … +64.7 | 0.344 |
| made and not sold, at cost | 3292.9 | 3515.0 | -222.1 | -703.3 … +259.1 | 0.312 |
| questions, buyers | 159.3 | 165.7 | -6.4 | -25.9 … +13.0 | 0.438 |
| questions, sellers | 129.0 | 72.9 | +56.1 | +33.5 … +78.8 | 0.016 |

### 1.3 The difference between the two

(7 seeds: 27, 28, 29, 30, 31, 32, 33)

|  | every choice | half | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.866 | 0.819 | +0.046 | -0.001 … +0.093 | 0.062 |
| requests met (of) | 72.9 | 71.1 | +1.7 | -3.7 … +7.2 | 0.500 |
| requests made | 84.1 | 87.0 | -2.9 | -4.9 … -0.8 | 0.031 |
| sent back though as described | 0.1 | 0.1 | +0.0 | +0.0 … +0.0 | 1.000 |
| honest goods sent back | 3.9 | 4.0 | -0.1 | -2.7 … +2.4 | 1.000 |
| honest sellers labelled | 0.1 | 0.0 | +0.1 | -0.2 … +0.5 | 1.000 |
| bad sellers labelled | 6.6 | 6.0 | +0.6 | +0.1 … +1.1 | 0.125 |
| counterfeits paid for | 4.7 | 5.0 | -0.3 | -3.1 … +2.6 | 0.875 |
| made to order | 27.3 | 11.4 | +15.9 | +13.1 … +18.7 | 0.016 |
|   of them bought | 19.6 | 8.1 | +11.4 | +9.7 … +13.2 | 0.016 |
|   of them bought by who asked | 3.9 | 2.3 | +1.6 | -1.2 … +4.3 | 0.250 |
| honest makers' batches at a guess | 1.1 | 1.3 | -0.1 | -0.8 … +0.5 | 1.000 |
| value created | 1958.4 | 1930.1 | +28.3 | -151.9 … +208.5 | 0.703 |
|   to persons | 785.5 | 779.1 | +6.4 | -142.8 … +155.6 | 0.922 |
|   to sellers | 1138.4 | 1116.8 | +21.6 | -56.1 … +99.2 | 0.484 |
| made and not sold, at cost | 3222.8 | 3292.9 | -70.2 | -335.8 … +195.5 | 0.594 |
| questions, buyers | 153.1 | 159.3 | -6.1 | -11.3 … -1.0 | 0.047 |
| questions, sellers | 117.0 | 129.0 | -12.0 | -29.8 … +5.8 | 0.156 |

### 1.5 ... in a market where everybody reads (a stand-in)

(8 seeds: 27, 28, 29, 30, 31, 32, 33, 34)

|  | says why | says nothing | difference | 95% | p |
|---|---|---|---|---|---|
| requests met | 0.779 | 0.806 | -0.027 | -0.053 … -0.001 | 0.031 |
| requests met (of) | 67.1 | 70.1 | -3.0 | -5.9 … -0.1 | 0.031 |
| requests made | 86.1 | 86.9 | -0.8 | -3.2 … +1.7 | 0.562 |
| sent back though as described | 0.2 | 0.0 | +0.2 | -0.3 … +0.8 | 1.000 |
| honest goods sent back | 4.1 | 4.8 | -0.6 | -1.8 … +0.6 | 0.375 |
| honest sellers labelled | 0.0 | 0.1 | -0.1 | -0.4 … +0.2 | 1.000 |
| bad sellers labelled | 6.2 | 6.2 | +0.0 | -0.4 … +0.4 | 1.000 |
| counterfeits paid for | 5.2 | 5.9 | -0.6 | -1.8 … +0.6 | 0.375 |
| value created | 1965.1 | 1908.9 | +56.1 | -40.4 … +152.7 | 0.203 |
|   to persons | 832.4 | 782.1 | +50.3 | -12.3 … +112.9 | 0.062 |
|   to sellers | 1097.8 | 1091.0 | +6.9 | -32.9 … +46.6 | 0.750 |
| made and not sold, at cost | 3602.9 | 3557.6 | +45.3 | -178.7 … +269.3 | 0.656 |
| questions, buyers | 164.4 | 164.2 | +0.1 | -6.9 … +7.1 | 1.000 |
| questions, sellers | 73.1 | 75.4 | -2.2 | -8.0 … +3.5 | 0.500 |

## 2. A week with Opus 5.6 (seed 41, not used before; a quarter of the agents have the model)

|  | reads, the rules decide |
|---|---|
| the whole market: requests made | 98 |
| the whole market: met | 71 |
| the whole market: share met | 0.724 |
| value created | 1898.46 |
| to persons | 623.97 |
| persons with the model: surplus each | 14.06 |
| persons with the model: needs met | 0.9 |
| the others: surplus each | 27.71 |
| the others: needs met | 0.75 |
| made to order / of them bought | 11 / 4 |
| questions to the model | 43 |
| decisions the code stopped | 0 |
| made and not sold, at cost | 2933.03 |
