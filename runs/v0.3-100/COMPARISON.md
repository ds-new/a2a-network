# Paired comparisons against `full`

Seeds [7, 8, 9, 10, 11]. Each row is the mean over the seeds both runs have a value for (column "seeds"); the difference is paired by seed. With 5 seeds, a row differs at 5% taken alone when |t| > 2.78. Each table tests many measures at once, so the verdict also says whether the row survives Holm's correction over the rows of its table; a row that differs only before the correction is a lead, not a finding. All numbers come from a synthetic economy.

### no-buyer-pull vs full

| measure | seeds | full | no-buyer-pull | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 5 | 416.6 | 267.4 | -149.2 (24.2) | -13.8 | <0.001 | differs (also after Holm's correction) |
| value of deals | 5 | 15838 | 7722 | -8116 (2352) | -7.7 | 0.002 | differs (also after Holm's correction) |
| persons' needs met | 5 | 0.946 | 0.617 | -0.330 (0.025) | -29.1 | <0.001 | differs (also after Holm's correction) |
| persons' surplus | 5 | 3795 | 3261 | -534 (363) | -3.3 | 0.030 | differs at 5% taken alone; not after correction |
| makers' margin on goods sold | 5 | 2954 | 1598 | -1356 (280) | -10.8 | <0.001 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 5 | 222.4 | 213.0 | -9.4 (10.0) | -2.1 | 0.104 | within noise |
| deals begun by a buyer's search | 5 | 114.2 | 0.0 | -114.2 (3.4) | -74.7 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 5 | 50.0 | 54.4 | +4.4 (10.9) | 0.9 | 0.416 | within noise |
| deals begun by a reviewer's endorsement | 5 | 30.0 | 0.0 | -30.0 (5.7) | -11.9 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 5 | 4120 | 3504 | -616 (97) | -14.3 | <0.001 | differs (also after Holm's correction) |
| share of proposals let through | 5 | 0.391 | 0.432 | +0.041 (0.007) | 14.2 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 5 | 20417 | 15850 | -4567 (707) | -14.4 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 5 | 48.0 | 28.8 | -19.2 (6.6) | -6.5 | 0.003 | differs (also after Holm's correction) |
| production runs blocked for lack of inputs | 5 | 0.8 | 9.2 | +8.4 (3.0) | 6.3 | 0.003 | differs (also after Holm's correction) |
| discount off list on inputs | 5 | 0.172 | 0.185 | +0.013 (0.010) | 2.8 | 0.051 | within noise |
| units makers sold | 5 | 282 | 165 | -117 (14) | -18.9 | <0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 5 | 775 | 708 | -67 (45) | -3.4 | 0.028 | differs at 5% taken alone; not after correction |
| cost of what makers hold unsold | 5 | 20076 | 17321 | -2755 (1516) | -4.1 | 0.015 | differs at 5% taken alone; not after correction |
| true quality of goods bought for needs | 5 | 0.805 | 0.784 | -0.021 (0.032) | -1.5 | 0.215 | within noise |
| share bought with test results in hand | 5 | 0.771 | 0.000 | -0.771 (0.058) | -29.5 | <0.001 | differs (also after Holm's correction) |
| bought through a reviewer's endorsement | 5 | 34.2 | 0.0 | -34.2 (5.1) | -15.1 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 5 | 1.6 | 1.8 | +0.2 (3.0) | 0.1 | 0.890 | within noise |
| deals refunded (all) | 5 | 16.0 | 6.4 | -9.6 (2.5) | -8.6 | 0.001 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 5 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 5 | 0.704 | 0.737 | +0.033 (0.024) | 3.1 | 0.037 | differs at 5% taken alone; not after correction |
| liked, base skills | 5 | 0.685 | 0.740 | +0.055 (0.032) | 3.8 | 0.019 | differs at 5% taken alone; not after correction |
| surplus per person, with X skills | 5 | 89.9 | 78.9 | -11.1 (16.0) | -1.6 | 0.196 | within noise |
| surplus per person, base skills | 5 | 75.1 | 62.9 | -12.1 (8.0) | -3.4 | 0.027 | differs at 5% taken alone; not after correction |

### no-compare vs full

| measure | seeds | full | no-compare | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 5 | 416.6 | 415.6 | -1.0 (39.0) | -0.1 | 0.957 | within noise |
| value of deals | 5 | 15838 | 16538 | +700 (2056) | 0.8 | 0.489 | within noise |
| persons' needs met | 5 | 0.946 | 0.927 | -0.019 (0.027) | -1.6 | 0.179 | within noise |
| persons' surplus | 5 | 3795 | 3569 | -227 (347) | -1.5 | 0.218 | within noise |
| makers' margin on goods sold | 5 | 2954 | 2916 | -38 (250) | -0.3 | 0.751 | within noise |
| deals begun by a seller's approach | 5 | 222.4 | 222.4 | +0.0 (18.9) | 0.0 | 1.000 | within noise |
| deals begun by a buyer's search | 5 | 114.2 | 113.0 | -1.2 (9.0) | -0.3 | 0.781 | within noise |
| deals begun by a friend's forward | 5 | 50.0 | 49.8 | -0.2 (12.8) | -0.0 | 0.974 | within noise |
| deals begun by a reviewer's endorsement | 5 | 30.0 | 30.4 | +0.4 (3.4) | 0.3 | 0.803 | within noise |
| proposals sent | 5 | 4120 | 4135 | +15 (98) | 0.3 | 0.744 | within noise |
| share of proposals let through | 5 | 0.391 | 0.391 | +0.000 (0.005) | 0.1 | 0.899 | within noise |
| A2A messages | 5 | 20417 | 20057 | -360 (799) | -1.0 | 0.371 | within noise |
| input orders (supply chain) | 5 | 48.0 | 48.2 | +0.2 (4.2) | 0.1 | 0.920 | within noise |
| production runs blocked for lack of inputs | 5 | 0.8 | 0.4 | -0.4 (1.5) | -0.6 | 0.587 | within noise |
| discount off list on inputs | 5 | 0.172 | 0.177 | +0.005 (0.008) | 1.4 | 0.238 | within noise |
| units makers sold | 5 | 282 | 281 | -1 (24) | -0.1 | 0.931 | within noise |
| units makers hold unsold at the end | 5 | 775 | 794 | +19 (37) | 1.1 | 0.318 | within noise |
| cost of what makers hold unsold | 5 | 20076 | 20560 | +484 (1140) | 0.9 | 0.396 | within noise |
| true quality of goods bought for needs | 5 | 0.805 | 0.802 | -0.003 (0.024) | -0.3 | 0.815 | within noise |
| share bought with test results in hand | 5 | 0.771 | 0.761 | -0.010 (0.059) | -0.4 | 0.712 | within noise |
| bought through a reviewer's endorsement | 5 | 34.2 | 33.2 | -1.0 (4.7) | -0.5 | 0.662 | within noise |
| need purchases refunded | 5 | 1.6 | 1.4 | -0.2 (0.4) | -1.0 | 0.374 | within noise |
| deals refunded (all) | 5 | 16.0 | 15.0 | -1.0 (1.9) | -1.2 | 0.298 | within noise |
| paid by honest agents to bad actors | 5 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 5 | 0.704 | 0.700 | -0.004 (0.015) | -0.6 | 0.591 | within noise |
| liked, base skills | 5 | 0.685 | 0.688 | +0.003 (0.016) | 0.4 | 0.703 | within noise |
| surplus per person, with X skills | 5 | 89.9 | 84.5 | -5.5 (10.2) | -1.2 | 0.298 | within noise |
| surplus per person, base skills | 5 | 75.1 | 70.7 | -4.4 (8.6) | -1.1 | 0.319 | within noise |

### no-evidence vs full

| measure | seeds | full | no-evidence | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 5 | 416.6 | 439.6 | +23.0 (25.7) | 2.0 | 0.116 | within noise |
| value of deals | 5 | 15838 | 17423 | +1585 (2951) | 1.2 | 0.296 | within noise |
| persons' needs met | 5 | 0.946 | 0.961 | +0.014 (0.038) | 0.8 | 0.448 | within noise |
| persons' surplus | 5 | 3795 | 3962 | +167 (249) | 1.5 | 0.210 | within noise |
| makers' margin on goods sold | 5 | 2954 | 3233 | +279 (333) | 1.9 | 0.134 | within noise |
| deals begun by a seller's approach | 5 | 222.4 | 237.6 | +15.2 (17.2) | 2.0 | 0.120 | within noise |
| deals begun by a buyer's search | 5 | 114.2 | 151.4 | +37.2 (7.7) | 10.8 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 5 | 50.0 | 50.6 | +0.6 (8.8) | 0.2 | 0.886 | within noise |
| deals begun by a reviewer's endorsement | 5 | 30.0 | 0.0 | -30.0 (5.7) | -11.9 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 5 | 4120 | 4156 | +36 (38) | 2.1 | 0.100 | within noise |
| share of proposals let through | 5 | 0.391 | 0.394 | +0.003 (0.005) | 1.5 | 0.220 | within noise |
| A2A messages | 5 | 20417 | 20851 | +434 (574) | 1.7 | 0.166 | within noise |
| input orders (supply chain) | 5 | 48.0 | 51.2 | +3.2 (4.5) | 1.6 | 0.191 | within noise |
| production runs blocked for lack of inputs | 5 | 0.8 | 0.6 | -0.2 (0.4) | -1.0 | 0.374 | within noise |
| discount off list on inputs | 5 | 0.172 | 0.180 | +0.008 (0.006) | 3.0 | 0.042 | differs at 5% taken alone; not after correction |
| units makers sold | 5 | 282 | 303 | +21 (27) | 1.8 | 0.151 | within noise |
| units makers hold unsold at the end | 5 | 775 | 800 | +25 (42) | 1.3 | 0.255 | within noise |
| cost of what makers hold unsold | 5 | 20076 | 20597 | +521 (1215) | 1.0 | 0.392 | within noise |
| true quality of goods bought for needs | 5 | 0.805 | 0.757 | -0.048 (0.029) | -3.8 | 0.020 | differs at 5% taken alone; not after correction |
| share bought with test results in hand | 5 | 0.771 | 0.700 | -0.071 (0.081) | -1.9 | 0.124 | within noise |
| bought through a reviewer's endorsement | 5 | 34.2 | 0.0 | -34.2 (5.1) | -15.1 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 5 | 1.6 | 2.6 | +1.0 (1.0) | 2.2 | 0.089 | within noise |
| deals refunded (all) | 5 | 16.0 | 16.2 | +0.2 (1.3) | 0.3 | 0.749 | within noise |
| paid by honest agents to bad actors | 5 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 5 | 0.704 | 0.687 | -0.017 (0.016) | -2.3 | 0.083 | within noise |
| liked, base skills | 5 | 0.685 | 0.692 | +0.007 (0.020) | 0.8 | 0.468 | within noise |
| surplus per person, with X skills | 5 | 89.9 | 91.7 | +1.8 (5.6) | 0.7 | 0.521 | within noise |
| surplus per person, base skills | 5 | 75.1 | 80.5 | +5.5 (7.7) | 1.6 | 0.188 | within noise |

### no-push-no-pull vs full

| measure | seeds | full | no-push-no-pull | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 5 | 416.6 | 0.0 | -416.6 (28.8) | -32.4 | <0.001 | differs (also after Holm's correction) |
| value of deals | 5 | 15838 | 0 | -15838 (2450) | -14.5 | <0.001 | differs (also after Holm's correction) |
| persons' needs met | 5 | 0.946 | 0.000 | -0.946 (0.032) | -65.2 | <0.001 | differs (also after Holm's correction) |
| persons' surplus | 5 | 3795 | 0 | -3795 (665) | -12.8 | <0.001 | differs (also after Holm's correction) |
| makers' margin on goods sold | 5 | 2954 | 0 | -2954 (432) | -15.3 | <0.001 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 5 | 222.4 | 0.0 | -222.4 (22.6) | -22.0 | <0.001 | differs (also after Holm's correction) |
| deals begun by a buyer's search | 5 | 114.2 | 0.0 | -114.2 (3.4) | -74.7 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 5 | 50.0 | 0.0 | -50.0 (2.4) | -45.6 | <0.001 | differs (also after Holm's correction) |
| deals begun by a reviewer's endorsement | 5 | 30.0 | 0.0 | -30.0 (5.7) | -11.9 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 5 | 4120 | 0 | -4120 (89) | -103.2 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 5 | 20417 | 3944 | -16473 (789) | -46.7 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 5 | 48.0 | 0.0 | -48.0 (3.1) | -34.8 | <0.001 | differs (also after Holm's correction) |
| production runs blocked for lack of inputs | 5 | 0.8 | 30.2 | +29.4 (0.9) | 73.5 | <0.001 | differs (also after Holm's correction) |
| units makers sold | 5 | 282 | 0 | -282 (33) | -19.0 | <0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 5 | 775 | 790 | +15 (44) | 0.8 | 0.492 | within noise |
| cost of what makers hold unsold | 5 | 20076 | 19367 | -709 (1502) | -1.1 | 0.351 | within noise |
| bought through a reviewer's endorsement | 5 | 34.2 | 0.0 | -34.2 (5.1) | -15.1 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 5 | 1.6 | 0.0 | -1.6 (1.8) | -2.0 | 0.120 | within noise |
| deals refunded (all) | 5 | 16.0 | 0.0 | -16.0 (1.6) | -22.6 | <0.001 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 5 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 5 | 0.704 | 0.000 | -0.704 (0.016) | -97.0 | <0.001 | differs (also after Holm's correction) |
| liked, base skills | 5 | 0.685 | 0.000 | -0.685 (0.012) | -125.6 | <0.001 | differs (also after Holm's correction) |
| surplus per person, with X skills | 5 | 89.9 | 0.0 | -89.9 (18.1) | -11.1 | <0.001 | differs (also after Holm's correction) |
| surplus per person, base skills | 5 | 75.1 | 0.0 | -75.1 (13.0) | -12.9 | <0.001 | differs (also after Holm's correction) |

### no-seller-push vs full

| measure | seeds | full | no-seller-push | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 5 | 416.6 | 263.4 | -153.2 (25.4) | -13.5 | <0.001 | differs (also after Holm's correction) |
| value of deals | 5 | 15838 | 8048 | -7789 (2754) | -6.3 | 0.003 | differs (also after Holm's correction) |
| persons' needs met | 5 | 0.946 | 0.911 | -0.036 (0.050) | -1.6 | 0.190 | within noise |
| persons' surplus | 5 | 3795 | 1619 | -2176 (653) | -7.5 | 0.002 | differs (also after Holm's correction) |
| makers' margin on goods sold | 5 | 2954 | 1721 | -1233 (420) | -6.6 | 0.003 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 5 | 222.4 | 0.0 | -222.4 (22.6) | -22.0 | <0.001 | differs (also after Holm's correction) |
| deals begun by a buyer's search | 5 | 114.2 | 181.8 | +67.6 (9.9) | 15.3 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 5 | 50.0 | 29.8 | -20.2 (13.9) | -3.2 | 0.032 | differs at 5% taken alone; not after correction |
| deals begun by a reviewer's endorsement | 5 | 30.0 | 51.8 | +21.8 (9.1) | 5.4 | 0.006 | differs at 5% taken alone; not after correction |
| proposals sent | 5 | 4120 | 31 | -4089 (87) | -104.6 | <0.001 | differs (also after Holm's correction) |
| share of proposals let through | 5 | 0.391 | 0.090 | -0.301 (0.034) | -20.0 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 5 | 20417 | 9187 | -11230 (677) | -37.1 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 5 | 48.0 | 47.2 | -0.8 (3.3) | -0.5 | 0.621 | within noise |
| production runs blocked for lack of inputs | 5 | 0.8 | 0.0 | -0.8 (1.1) | -1.6 | 0.178 | within noise |
| discount off list on inputs | 5 | 0.172 | 0.161 | -0.011 (0.008) | -3.1 | 0.037 | differs at 5% taken alone; not after correction |
| units makers sold | 5 | 282 | 165 | -116 (33) | -8.0 | 0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 5 | 775 | 716 | -59 (53) | -2.5 | 0.067 | within noise |
| cost of what makers hold unsold | 5 | 20076 | 17911 | -2165 (1703) | -2.8 | 0.047 | differs at 5% taken alone; not after correction |
| true quality of goods bought for needs | 5 | 0.805 | 0.824 | +0.019 (0.008) | 5.1 | 0.007 | differs at 5% taken alone; not after correction |
| share bought with test results in hand | 5 | 0.771 | 0.831 | +0.060 (0.024) | 5.5 | 0.005 | differs at 5% taken alone; not after correction |
| bought through a reviewer's endorsement | 5 | 34.2 | 48.4 | +14.2 (6.5) | 4.9 | 0.008 | differs at 5% taken alone; not after correction |
| need purchases refunded | 5 | 1.6 | 2.0 | +0.4 (1.5) | 0.6 | 0.587 | within noise |
| deals refunded (all) | 5 | 16.0 | 11.8 | -4.2 (1.5) | -6.3 | 0.003 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 5 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 5 | 0.704 | 0.668 | -0.036 (0.009) | -9.1 | <0.001 | differs (also after Holm's correction) |
| liked, base skills | 5 | 0.685 | 0.657 | -0.028 (0.037) | -1.7 | 0.159 | within noise |
| surplus per person, with X skills | 5 | 89.9 | 34.2 | -55.7 (18.4) | -6.8 | 0.002 | differs (also after Holm's correction) |
| surplus per person, base skills | 5 | 75.1 | 36.2 | -38.9 (11.9) | -7.3 | 0.002 | differs (also after Holm's correction) |

