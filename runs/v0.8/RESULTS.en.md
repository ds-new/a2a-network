# The results of v0.8

Written by `python scripts/results_v08.py runs/v0.8` from the runs in this folder. Every difference is paired by seed; 95% is Student's t, and p an exact permutation test over the signs of the paired differences (with ten seeds it cannot be less than 0.002: all ten on one side).

Every market has 56 agents and lasts four weeks (84 rounds of 8 hours); what the words say matters, a stand-in reads, and makers make to order. Persons are paid every week; making one to order takes 3 days and costs a tenth more than in a batch; a day of waiting takes 2% off a thing's worth; a third of the requests for goods are for the next two days. Seeds 27 and 28 were used while developing and are in none of the comparisons below.

## 1. Four weeks of the market

### 1.1 v0.8 against the ways of v0.7, in the same corrected economy

(10 seeds: 201, 202, 203, 204, 205, 206, 207, 208, 209, 210)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.781 | 0.782 | -0.000 | -0.013 … +0.013 | 0.941 |
|   week 1 | 0.837 | 0.834 | +0.002 | -0.026 … +0.030 | 0.861 |
|   week 2 | 0.793 | 0.780 | +0.013 | -0.020 … +0.045 | 0.396 |
|   week 3 | 0.753 | 0.770 | -0.017 | -0.057 … +0.022 | 0.314 |
|   week 4 | 0.726 | 0.726 | +0.000 | -0.052 … +0.052 | 1.000 |
|   goods only (all weeks) | 0.673 | 0.655 | +0.018 | -0.019 … +0.055 | 0.293 |
| requests made | 373.1 | 380.4 | -7.3 | -15.8 … +1.2 | 0.090 |
| value created (all weeks) | 5822.9 | 5217.4 | +605.6 | +390.5 … +820.6 | 0.002 |
|   a week, from the second on | 1342.4 | 1151.2 | +191.2 | +124.9 … +257.4 | 0.002 |
|   to persons (all weeks) | 2436.1 | 1839.3 | +596.9 | +373.9 … +819.9 | 0.002 |
|   to sellers (all weeks) | 3291.9 | 3287.9 | +4.0 | -85.7 … +93.7 | 0.926 |
|     honest sellers' margin | 3286.2 | 3003.3 | +282.9 | +201.6 … +364.3 | 0.002 |
|     cheats' margin | 100.6 | 374.8 | -274.3 | -338.2 … -210.4 | 0.002 |
| on the shelves at the end, at cost | 1835.7 | 3050.8 | -1215.1 | -1395.8 … -1034.3 | 0.002 |
| value created less what is on the shelves | 3987.2 | 2166.6 | +1820.6 | +1622.2 … +2019.0 | 0.002 |
| goods made, at cost | 7485.0 | 8051.2 | -566.1 | -901.4 … -230.9 | 0.002 |
| no money for it, and known before asking | 0.6 | 0.0 | +0.6 | -0.3 … +1.5 | 0.500 |
| orders the bank refused to pay | 1.7 | 11.5 | -9.8 | -15.9 … -3.7 | 0.006 |
| counterfeits paid for | 6.6 | 23.8 | -17.2 | -20.7 … -13.7 | 0.002 |
| share of what persons spend that goes to cheats | 0.025 | 0.091 | -0.067 | -0.080 … -0.053 | 0.002 |
| messages per agent and round | 32.3 | 30.8 | +1.5 | +1.4 … +1.6 | 0.002 |

#### Where the additional value comes from

(10 seeds: 201, 202, 203, 204, 205, 206, 207, 208, 209, 210)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| honest goods that were kept | 244.8 | 218.6 | +26.2 | +16.1 … +36.3 | 0.004 |
|   bought for a request | 97.9 | 100.6 | -2.7 | -9.7 … +4.3 | 0.406 |
|   seen while looking around | 146.9 | 118.0 | +28.9 | +18.1 … +39.7 | 0.002 |
|   the value they created | 3393.7 | 3035.0 | +358.8 | +150.1 … +567.4 | 0.008 |
| fakes that were paid for and kept | 6.6 | 23.8 | -17.2 | -20.7 … -13.7 | 0.002 |
|   the value they "created" (what they are worth less what they cost to make) | -65.3 | -238.9 | +173.6 | +134.9 … +212.3 | 0.002 |
| texts | 462.5 | 449.1 | +13.4 | -14.3 … +41.1 | 0.297 |
|   the value they created | 2494.5 | 2421.3 | +73.2 | -59.1 … +205.5 | 0.248 |
| paid by persons for honest goods | 6921.8 | 6091.6 | +830.3 | +561.0 … +1099.5 | 0.002 |
| paid by persons for fakes | 207.4 | 767.4 | -560.0 | -688.7 … -431.3 | 0.002 |

#### Fakes, and the honest sellers who suffer from them

(10 seeds: 201, 202, 203, 204, 205, 206, 207, 208, 209, 210)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| fakes ordered | 77.6 | 78.4 | -0.8 | -11.4 … +9.8 | 0.893 |
|   recognized on arrival, and sent back | 53.3 | 54.6 | -1.3 | -7.2 … +4.6 | 0.652 |
|   found out within the two and a half days, and sent back | 17.7 | 0.0 | +17.7 | +12.2 … +23.2 | 0.002 |
|   paid for | 6.6 | 23.8 | -17.2 | -20.7 … -13.7 | 0.002 |
|     of these, found out later | 2.7 | 20.8 | -18.1 | -21.3 … -14.9 | 0.002 |
| honest goods that were sent back | 11.7 | 9.2 | +2.5 | -0.6 … +5.6 | 0.076 |
|   of these, bought while looking around | 7.1 | 4.0 | +3.1 | +1.0 … +5.2 | 0.016 |
| honest sellers blocked by somebody (times) | 7.0 | 3.0 | +4.0 | +1.3 … +6.7 | 0.004 |
| honest sellers that a labeler warned of | 0.4 | 0.1 | +0.3 | -0.2 … +0.8 | 0.375 |

### 1.2 The buyers' part of it

(5 seeds: 201, 202, 203, 204, 205)

|  | only the buyers are v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.769 | 0.782 | -0.013 | -0.046 … +0.021 | 0.375 |
|   week 1 | 0.833 | 0.829 | +0.004 | -0.044 … +0.053 | 0.750 |
|   week 2 | 0.750 | 0.771 | -0.021 | -0.063 … +0.022 | 0.250 |
|   week 3 | 0.768 | 0.767 | +0.001 | -0.053 … +0.055 | 1.000 |
|   week 4 | 0.715 | 0.753 | -0.038 | -0.107 … +0.031 | 0.250 |
|   goods only (all weeks) | 0.636 | 0.633 | +0.004 | -0.065 … +0.073 | 0.875 |
| requests made | 380.6 | 378.4 | +2.2 | -8.8 … +13.2 | 0.812 |
| value created (all weeks) | 5480.4 | 5146.7 | +333.8 | +171.7 … +495.8 | 0.062 |
|   a week, from the second on | 1223.9 | 1145.3 | +78.6 | +59.2 … +98.0 | 0.062 |
|   to persons (all weeks) | 2365.7 | 1791.4 | +574.3 | +382.0 … +766.6 | 0.062 |
|   to sellers (all weeks) | 3033.1 | 3267.6 | -234.5 | -313.0 … -155.9 | 0.062 |
|     honest sellers' margin | 3001.9 | 2930.5 | +71.3 | +5.4 … +137.3 | 0.062 |
|     cheats' margin | 112.8 | 424.7 | -311.9 | -392.1 … -231.6 | 0.062 |
| on the shelves at the end, at cost | 3396.5 | 3076.7 | +319.8 | +41.9 … +597.7 | 0.062 |
| value created less what is on the shelves | 2083.9 | 2069.9 | +14.0 | -147.7 … +175.6 | 0.875 |
| goods made, at cost | 8318.5 | 7844.8 | +473.7 | +108.6 … +838.9 | 0.062 |
| no money for it, and known before asking | 0.6 | 0.0 | +0.6 | -1.1 … +2.3 | 1.000 |
| orders the bank refused to pay | 1.2 | 6.4 | -5.2 | -9.4 … -1.0 | 0.125 |
| counterfeits paid for | 8.6 | 28.0 | -19.4 | -25.4 … -13.4 | 0.062 |
| share of what persons spend that goes to cheats | 0.032 | 0.107 | -0.076 | -0.093 … -0.058 | 0.062 |
| messages per agent and round | 31.7 | 30.5 | +1.2 | +0.8 … +1.6 | 0.062 |

### 1.3 The makers' part of it

(5 seeds: 201, 202, 203, 204, 205)

|  | v0.8 | only the buyers are v0.8 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.774 | 0.769 | +0.004 | -0.026 … +0.034 | 0.562 |
|   week 1 | 0.825 | 0.833 | -0.008 | -0.045 … +0.028 | 0.562 |
|   week 2 | 0.785 | 0.750 | +0.035 | -0.023 … +0.093 | 0.188 |
|   week 3 | 0.771 | 0.768 | +0.003 | -0.071 … +0.077 | 0.938 |
|   week 4 | 0.696 | 0.715 | -0.019 | -0.108 … +0.070 | 0.562 |
|   goods only (all weeks) | 0.640 | 0.636 | +0.004 | -0.055 … +0.064 | 0.938 |
| requests made | 373.6 | 380.6 | -7.0 | -16.2 … +2.2 | 0.125 |
| value created (all weeks) | 5884.9 | 5480.4 | +404.5 | +118.0 … +690.9 | 0.062 |
|   a week, from the second on | 1367.0 | 1223.9 | +143.1 | +7.6 … +278.7 | 0.062 |
|   to persons (all weeks) | 2587.1 | 2365.7 | +221.4 | -22.3 … +465.1 | 0.062 |
|   to sellers (all weeks) | 3207.4 | 3033.1 | +174.2 | +76.9 … +271.6 | 0.062 |
|     honest sellers' margin | 3183.7 | 3001.9 | +181.8 | +82.1 … +281.6 | 0.062 |
|     cheats' margin | 114.1 | 112.8 | +1.2 | -74.9 … +77.3 | 0.938 |
| on the shelves at the end, at cost | 1858.8 | 3396.5 | -1537.7 | -2030.9 … -1044.5 | 0.062 |
| value created less what is on the shelves | 4026.1 | 2083.9 | +1942.2 | +1431.2 … +2453.2 | 0.062 |
| goods made, at cost | 7288.4 | 8318.5 | -1030.1 | -1746.6 … -313.6 | 0.062 |
| no money for it, and known before asking | 0.0 | 0.6 | -0.6 | -2.3 … +1.1 | 1.000 |
| orders the bank refused to pay | 1.2 | 1.2 | +0.0 | -3.6 … +3.6 | 1.000 |
| counterfeits paid for | 7.6 | 8.6 | -1.0 | -5.0 … +3.0 | 0.562 |
| share of what persons spend that goes to cheats | 0.030 | 0.032 | -0.002 | -0.019 … +0.015 | 0.812 |
| messages per agent and round | 32.1 | 31.7 | +0.4 | +0.0 … +0.7 | 0.062 |

#### The three side by side

(means of 5 seeds: 201, 202, 203, 204, 205)

|  | as in v0.7 | only the buyers are v0.8 | v0.8 |
|---|---|---|---|
| requests met, share (all weeks) | 0.782 | 0.769 | 0.774 |
| value created (all weeks) | 5146.7 | 5480.4 | 5884.9 |
| honest goods bought for a request | 96.2 | 100.6 | 94.8 |
| honest goods seen while looking around | 109.2 | 109.0 | 135.6 |
| fakes that were paid for and kept | 28.0 | 8.6 | 7.6 |
| share of what persons spend that goes to cheats | 0.107 | 0.032 | 0.030 |
| on the shelves at the end, at cost | 3076.7 | 3396.5 | 1858.8 |

### 1.4 Against a platform (the same people, goods and cheats; it takes 15%; requests name a category, nobody has to read and nothing is made to order)

(10 seeds: 201, 202, 203, 204, 205, 206, 207, 208, 209, 210)

|  | the network | a platform | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.912 | 0.863 | +0.049 | +0.033 … +0.065 | 0.002 |
|   week 1 | 0.922 | 0.870 | +0.052 | +0.017 … +0.087 | 0.008 |
|   week 2 | 0.911 | 0.871 | +0.040 | +0.014 … +0.066 | 0.008 |
|   week 3 | 0.916 | 0.856 | +0.060 | +0.013 … +0.107 | 0.016 |
|   week 4 | 0.896 | 0.854 | +0.042 | -0.003 … +0.088 | 0.072 |
| requests made | 393.1 | 401.7 | -8.6 | -14.0 … -3.2 | 0.008 |
| value created (all weeks) | 5739.6 | 4946.8 | +792.8 | +524.5 … +1061.1 | 0.002 |
|   a week, from the second on | 1291.9 | 1084.3 | +207.6 | +138.0 … +277.2 | 0.002 |
|   to persons (all weeks) | 2819.5 | 2013.8 | +805.7 | +514.2 … +1097.2 | 0.002 |
|   to the platform (all weeks) | 0.0 | 1084.2 | -1084.2 | -1213.2 … -955.2 | 0.002 |
|   to sellers (all weeks) | 2799.8 | 1803.3 | +996.5 | +860.6 … +1132.4 | 0.002 |
| on the shelves at the end, at cost | 3035.1 | 2904.8 | +130.3 | -221.9 … +482.4 | 0.574 |
| counterfeits paid for | 9.6 | 5.3 | +4.3 | +1.9 … +6.7 | 0.008 |
| share of what persons spend that goes to cheats | 0.038 | 0.027 | +0.011 | -0.001 … +0.022 | 0.072 |
| messages per agent and round | 29.1 | 14.8 | +14.4 | +14.2 … +14.6 | 0.002 |

### 1.5 The first principle: without the initiative of one side (the market of 1.4, four weeks)

(5 seeds: 201, 202, 203, 204, 205; in brackets the difference from the first column, paired by seed, and its 95% interval)

|  | both take the initiative | sellers wait to be asked | buyers wait for what is brought |
|---|---|---|---|
| requests met, share (all weeks) | 0.889 | 0.902 (+0.013; -0.010 … +0.036) | 0.390 (-0.499; -0.540 … -0.458) |
|   week 1 | 0.905 | 0.921 (+0.016; -0.025 … +0.056) | 0.458 (-0.447; -0.498 … -0.395) |
|   week 4 | 0.859 | 0.868 (+0.009; -0.046 … +0.064) | 0.319 (-0.540; -0.600 … -0.480) |
| value created (all weeks) | 5820.3 | 3691.8 (-2128.5; -2700.3 … -1556.7) | 1884.6 (-3935.6; -4772.3 … -3098.9) |
|   to persons (all weeks) | 2957.9 | 2330.2 (-627.7; -1044.5 … -210.9) | 571.4 (-2386.5; -3116.4 … -1656.7) |
|     from what they had asked for | 1535.9 | 2032.7 (+496.8; +309.7 … +683.9) | 135.5 (-1400.4; -1682.7 … -1118.0) |
|     from what they saw while looking around | 1422.0 | 297.5 (-1124.5; -1688.3 … -560.7) | 435.8 (-986.1; -1445.1 … -527.2) |
|   to sellers (all weeks) | 2739.6 | 1300.2 (-1439.3; -1671.2 … -1207.5) | 1284.8 (-1454.8; -1605.7 … -1303.9) |
| on the shelves at the end, at cost | 3241.7 | 5250.9 (+2009.2; -833.1 … +4851.5) | 3254.1 (+12.3; -1087.8 … +1112.5) |

## 2. One is away (two weeks, two of each kind)

(sums over 5 seeds: 201, 202, 203, 204, 205)

|  | all there | three were away; others are used | three were away; they are waited for (as in v0.7) |
|---|---|---|---|
| an escrow away (days 8 and 9): things ordered by persons, and kept | 263 | 259 | 61 |
|   requests met | 108 / 139 (78%) | 104 / 136 (76%) | 48 / 149 (32%) |
|   requests met within a day | 89 / 139 (64%) | 85 / 136 (62%) | 39 / 149 (26%) |
| a bank away (days 10 and 11): things ordered by persons, and kept | 241 | 261 | 49 |
|   requests met | 109 / 139 (78%) | 109 / 141 (77%) | 109 / 167 (65%) |
|   requests met within a day | 95 / 139 (68%) | 94 / 141 (67%) | 48 / 167 (29%) |
| a carrier away (days 12 and 13), goods only: things ordered by persons, and kept | 76 | 83 | 37 |
|   requests met | 27 / 49 (55%) | 32 / 48 (67%) | 29 / 48 (60%) |
|   requests met within a day | 21 / 49 (43%) | 22 / 48 (46%) | 6 / 48 (12%) |
| the first week (nobody away): things ordered by persons, and kept | 894 | 886 | 885 |
|   requests met | 431 / 539 (80%) | 430 / 539 (80%) | 414 / 539 (77%) |
|   requests met within a day | 340 / 539 (63%) | 340 / 539 (63%) | 335 / 539 (62%) |
| value created in the two weeks (mean of the seeds) | 2971 | 3005 | 2489 |
| money conserved, and nothing left with an escrow | 5 / 5 | 5 / 5 | 5 / 5 |

## 3. Other assumptions than those that were guessed

### 3.1 nobody waits for anything

(3 seeds: 201, 202, 203)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.818 | 0.814 | +0.005 | -0.100 … +0.110 | 0.750 |
|   goods only (all weeks) | 0.776 | 0.755 | +0.020 | -0.201 … +0.242 | 0.750 |
| value created (all weeks) | 6724.5 | 6341.0 | +383.6 | -93.8 … +860.9 | 0.250 |
|   a week, from the second on | 1560.7 | 1426.2 | +134.6 | -43.7 … +312.9 | 0.250 |
| on the shelves at the end, at cost | 2012.1 | 2887.5 | -875.4 | -1180.0 … -570.7 | 0.250 |

### 3.2 making takes 7 days

(3 seeds: 201, 202, 203)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.780 | 0.785 | -0.005 | -0.128 … +0.119 | 1.000 |
|   goods only (all weeks) | 0.641 | 0.624 | +0.017 | -0.113 … +0.148 | 0.750 |
| value created (all weeks) | 5572.5 | 4988.9 | +583.6 | -446.3 … +1613.5 | 0.250 |
|   a week, from the second on | 1243.7 | 1147.4 | +96.4 | -164.4 … +357.1 | 0.250 |
| on the shelves at the end, at cost | 1579.8 | 2903.9 | -1324.2 | -2017.7 … -630.6 | 0.250 |

### 3.3 each piece of a mixed batch costs as much as one made alone

(3 seeds: 201, 202, 203)

|  | v0.8 | as in v0.7 | difference | 95% | p |
|---|---|---|---|---|---|
| requests met, share (all weeks) | 0.769 | 0.788 | -0.019 | -0.051 … +0.013 | 0.250 |
|   goods only (all weeks) | 0.613 | 0.625 | -0.012 | -0.092 … +0.067 | 0.750 |
| value created (all weeks) | 5217.1 | 5470.6 | -253.5 | -703.0 … +195.9 | 0.250 |
|   a week, from the second on | 1174.2 | 1231.3 | -57.0 | -87.2 … -26.9 | 0.250 |
| on the shelves at the end, at cost | 1951.7 | 3032.5 | -1080.9 | -1589.8 … -572.0 | 0.250 |

## 4. Read by Opus 5.6: two weeks, seed 51 (not used before), all 56 agents

(One seed, two weeks: enough to tell whether it reads well, not for small differences.)

|  | read by Opus 5.6 | read by the stand-in | nobody reads: by category and price |
|---|---|---|---|
| requests met, share (all weeks) | 0.830 | 0.817 | 0.762 |
|   goods only (all weeks) | 0.696 | 0.642 | 0.471 |
| value created (all weeks) | 4004.9 | 3783.7 | 3198.4 |
|   to persons (all weeks) | 2107.5 | 2062.9 | 1778.4 |
|   to sellers (all weeks) | 1851.9 | 1675.9 | 1383.6 |
| on the shelves at the end, at cost | 2364.8 | 2431.8 | 3448.3 |
| bought, and not what was asked for (sent back, or an article that cannot be) | 0 | 0 | 159 |
| not sure, and the person was asked | 6 | 11 | 0 |
| things made as a request had asked | 28 | 36 | 0 |
| questions to the model (buyers + sellers) | 452 | 563 | 0 |

Every reading against what is true (`python scripts/how_it_read.py runs/v0.8/week-reads --seed 51 --weeks 2`):

|  | it said "fits" | it said "a point is left open, ask" | it said "no" |
|---|---|---|---|
| buyers reading offers: meets every point | 306 | 7 | 0 |
| buyers reading offers: misses one point | 0 | 0 | 409 |
| buyers reading offers: misses more | 0 | 0 | 114 |
| buyers reading offers: another kind of thing | 0 | 0 | 172 |
| sellers reading requests: meets every point | 114 | 1 | 0 |
| sellers reading requests: misses one point | 0 | 0 | 267 |
| sellers reading requests: misses more | 0 | 0 | 91 |
| sellers reading requests: another kind of thing | 0 | 0 | 138 |

Requests that nobody could meet, shown to a maker's model ("can you make that?"): 45, of which right: 45.
