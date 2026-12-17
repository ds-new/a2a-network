# Paired comparisons against `full`

Seeds [7, 8, 9, 10, 11, 12, 13, 14, 15, 16]. Each row is the mean over the seeds both runs have a value for (column "seeds"); the difference is paired by seed. With 10 seeds, a row differs at 5% taken alone when |t| > 2.26. Each table tests many measures at once, so the verdict also says whether the row survives Holm's correction over the rows of its table; a row that differs only before the correction is a lead, not a finding. All numbers come from a synthetic economy.

### no-buyer-pull vs full

| measure | seeds | full | no-buyer-pull | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 10 | 175.3 | 123.8 | -51.5 (12.6) | -12.9 | <0.001 | differs (also after Holm's correction) |
| value of deals | 10 | 7222 | 4100 | -3122 (1556) | -6.3 | <0.001 | differs (also after Holm's correction) |
| persons' needs met | 10 | 0.900 | 0.546 | -0.354 (0.096) | -11.6 | <0.001 | differs (also after Holm's correction) |
| persons' surplus | 10 | 1800 | 1600 | -200 (210) | -3.0 | 0.014 | differs at 5% taken alone; not after correction |
| makers' margin on goods sold | 10 | 1334 | 845 | -489 (90) | -17.2 | <0.001 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 10 | 100.3 | 104.6 | +4.3 (11.4) | 1.2 | 0.265 | within noise |
| deals begun by a buyer's search | 10 | 42.7 | 0.0 | -42.7 (5.4) | -24.9 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 10 | 18.5 | 19.2 | +0.7 (5.0) | 0.4 | 0.671 | within noise |
| deals begun by a reviewer's endorsement | 10 | 13.8 | 0.0 | -13.8 (5.3) | -8.2 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 10 | 1640 | 1474 | -166 (23) | -22.7 | <0.001 | differs (also after Holm's correction) |
| share of proposals let through | 10 | 0.416 | 0.462 | +0.046 (0.006) | 26.0 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 10 | 8633 | 7121 | -1512 (261) | -18.3 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 10 | 20.2 | 12.5 | -7.7 (4.9) | -5.0 | <0.001 | differs (also after Holm's correction) |
| production runs blocked for lack of inputs | 10 | 1.7 | 6.5 | +4.8 (3.4) | 4.5 | 0.002 | differs (also after Holm's correction) |
| discount off list on inputs | 8 | 0.177 | 0.187 | +0.010 (0.010) | 2.8 | 0.027 | differs at 5% taken alone; not after correction |
| units makers sold | 10 | 126 | 88 | -38 (10) | -12.3 | <0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 10 | 412 | 370 | -42 (34) | -4.0 | 0.003 | differs (also after Holm's correction) |
| cost of what makers hold unsold | 10 | 10903 | 9335 | -1568 (1110) | -4.5 | 0.002 | differs (also after Holm's correction) |
| true quality of goods bought for needs | 10 | 0.774 | 0.748 | -0.026 (0.060) | -1.4 | 0.204 | within noise |
| share bought with test results in hand | 10 | 0.778 | 0.000 | -0.778 (0.089) | -27.7 | <0.001 | differs (also after Holm's correction) |
| bought through a reviewer's endorsement | 10 | 15.0 | 0.0 | -15.0 (4.8) | -9.9 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 10 | 1.7 | 1.5 | -0.2 (1.3) | -0.5 | 0.642 | within noise |
| deals refunded (all) | 10 | 11.6 | 6.4 | -5.2 (1.9) | -8.8 | <0.001 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 10 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 10 | 0.671 | 0.706 | +0.035 (0.021) | 5.4 | <0.001 | differs (also after Holm's correction) |
| liked, base skills | 10 | 0.650 | 0.697 | +0.047 (0.025) | 6.0 | <0.001 | differs (also after Holm's correction) |
| surplus per person, with X skills | 10 | 90.0 | 95.2 | +5.2 (18.2) | 0.9 | 0.386 | within noise |
| surplus per person, base skills | 10 | 60.0 | 38.1 | -21.9 (15.4) | -4.5 | 0.002 | differs (also after Holm's correction) |

### no-compare vs full

| measure | seeds | full | no-compare | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 10 | 175.3 | 192.8 | +17.5 (11.7) | 4.7 | 0.001 | differs (also after Holm's correction) |
| value of deals | 10 | 7222 | 7705 | +483 (1370) | 1.1 | 0.294 | within noise |
| persons' needs met | 10 | 0.900 | 0.906 | +0.007 (0.067) | 0.3 | 0.758 | within noise |
| persons' surplus | 10 | 1800 | 1890 | +89 (160) | 1.8 | 0.111 | within noise |
| makers' margin on goods sold | 10 | 1334 | 1382 | +48 (122) | 1.2 | 0.248 | within noise |
| deals begun by a seller's approach | 10 | 100.3 | 111.1 | +10.8 (8.3) | 4.1 | 0.003 | differs at 5% taken alone; not after correction |
| deals begun by a buyer's search | 10 | 42.7 | 47.2 | +4.5 (5.0) | 2.8 | 0.020 | differs at 5% taken alone; not after correction |
| deals begun by a friend's forward | 10 | 18.5 | 19.5 | +1.0 (7.0) | 0.4 | 0.664 | within noise |
| deals begun by a reviewer's endorsement | 10 | 13.8 | 15.0 | +1.2 (4.2) | 0.9 | 0.394 | within noise |
| proposals sent | 10 | 1640 | 1643 | +3 (16) | 0.6 | 0.587 | within noise |
| share of proposals let through | 10 | 0.416 | 0.422 | +0.006 (0.010) | 1.9 | 0.093 | within noise |
| A2A messages | 10 | 8633 | 8815 | +182 (151) | 3.8 | 0.004 | differs at 5% taken alone; not after correction |
| input orders (supply chain) | 10 | 20.2 | 22.5 | +2.3 (4.3) | 1.7 | 0.127 | within noise |
| production runs blocked for lack of inputs | 10 | 1.7 | 1.3 | -0.4 (1.7) | -0.7 | 0.479 | within noise |
| discount off list on inputs | 10 | 0.175 | 0.177 | +0.002 (0.012) | 0.5 | 0.627 | within noise |
| units makers sold | 10 | 126 | 135 | +9 (13) | 2.1 | 0.062 | within noise |
| units makers hold unsold at the end | 10 | 412 | 416 | +4 (28) | 0.4 | 0.668 | within noise |
| cost of what makers hold unsold | 10 | 10903 | 10960 | +57 (824) | 0.2 | 0.831 | within noise |
| true quality of goods bought for needs | 10 | 0.774 | 0.784 | +0.010 (0.037) | 0.9 | 0.409 | within noise |
| share bought with test results in hand | 10 | 0.778 | 0.792 | +0.013 (0.066) | 0.6 | 0.537 | within noise |
| bought through a reviewer's endorsement | 10 | 15.0 | 15.9 | +0.9 (5.4) | 0.5 | 0.613 | within noise |
| need purchases refunded | 10 | 1.7 | 1.3 | -0.4 (0.5) | -2.4 | 0.037 | differs at 5% taken alone; not after correction |
| deals refunded (all) | 10 | 11.6 | 12.6 | +1.0 (1.8) | 1.7 | 0.117 | within noise |
| paid by honest agents to bad actors | 10 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 10 | 0.671 | 0.678 | +0.007 (0.028) | 0.8 | 0.428 | within noise |
| liked, base skills | 10 | 0.650 | 0.638 | -0.012 (0.023) | -1.6 | 0.152 | within noise |
| surplus per person, with X skills | 10 | 90.0 | 102.1 | +12.1 (16.8) | 2.3 | 0.049 | differs at 5% taken alone; not after correction |
| surplus per person, base skills | 10 | 60.0 | 55.4 | -4.6 (10.9) | -1.3 | 0.213 | within noise |

### no-evidence vs full

| measure | seeds | full | no-evidence | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 10 | 175.3 | 186.1 | +10.8 (12.9) | 2.6 | 0.027 | differs at 5% taken alone; not after correction |
| value of deals | 10 | 7222 | 8048 | +827 (1396) | 1.9 | 0.094 | within noise |
| persons' needs met | 10 | 0.900 | 0.904 | +0.004 (0.048) | 0.3 | 0.794 | within noise |
| persons' surplus | 10 | 1800 | 1896 | +96 (224) | 1.4 | 0.209 | within noise |
| makers' margin on goods sold | 10 | 1334 | 1480 | +146 (133) | 3.5 | 0.007 | differs at 5% taken alone; not after correction |
| deals begun by a seller's approach | 10 | 100.3 | 109.0 | +8.7 (9.3) | 2.9 | 0.016 | differs at 5% taken alone; not after correction |
| deals begun by a buyer's search | 10 | 42.7 | 58.6 | +15.9 (7.7) | 6.5 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 10 | 18.5 | 18.5 | +0.0 (5.9) | 0.0 | 1.000 | within noise |
| deals begun by a reviewer's endorsement | 10 | 13.8 | 0.0 | -13.8 (5.3) | -8.2 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 10 | 1640 | 1651 | +11 (31) | 1.1 | 0.280 | within noise |
| share of proposals let through | 10 | 0.416 | 0.426 | +0.010 (0.010) | 3.2 | 0.011 | differs at 5% taken alone; not after correction |
| A2A messages | 10 | 8633 | 8790 | +157 (300) | 1.7 | 0.132 | within noise |
| input orders (supply chain) | 10 | 20.2 | 20.6 | +0.4 (2.4) | 0.5 | 0.613 | within noise |
| production runs blocked for lack of inputs | 10 | 1.7 | 1.2 | -0.5 (1.4) | -1.1 | 0.299 | within noise |
| discount off list on inputs | 10 | 0.175 | 0.173 | -0.003 (0.007) | -1.1 | 0.293 | within noise |
| units makers sold | 10 | 126 | 134 | +8 (11) | 2.2 | 0.054 | within noise |
| units makers hold unsold at the end | 10 | 412 | 425 | +12 (33) | 1.2 | 0.256 | within noise |
| cost of what makers hold unsold | 10 | 10903 | 11019 | +116 (881) | 0.4 | 0.686 | within noise |
| true quality of goods bought for needs | 10 | 0.774 | 0.774 | -0.000 (0.033) | -0.0 | 0.987 | within noise |
| share bought with test results in hand | 10 | 0.778 | 0.742 | -0.036 (0.059) | -1.9 | 0.084 | within noise |
| bought through a reviewer's endorsement | 10 | 15.0 | 0.0 | -15.0 (4.8) | -9.9 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 10 | 1.7 | 2.1 | +0.4 (1.0) | 1.3 | 0.223 | within noise |
| deals refunded (all) | 10 | 11.6 | 12.3 | +0.7 (1.9) | 1.2 | 0.271 | within noise |
| paid by honest agents to bad actors | 10 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 10 | 0.671 | 0.664 | -0.007 (0.020) | -1.2 | 0.269 | within noise |
| liked, base skills | 10 | 0.650 | 0.645 | -0.005 (0.025) | -0.6 | 0.582 | within noise |
| surplus per person, with X skills | 10 | 90.0 | 96.2 | +6.2 (15.5) | 1.3 | 0.241 | within noise |
| surplus per person, base skills | 10 | 60.0 | 61.9 | +1.8 (9.9) | 0.6 | 0.571 | within noise |

### no-push-no-pull vs full

| measure | seeds | full | no-push-no-pull | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 10 | 175.3 | 0.0 | -175.3 (8.0) | -69.0 | <0.001 | differs (also after Holm's correction) |
| value of deals | 10 | 7222 | 0 | -7222 (1449) | -15.8 | <0.001 | differs (also after Holm's correction) |
| persons' needs met | 10 | 0.900 | 0.000 | -0.900 (0.090) | -31.7 | <0.001 | differs (also after Holm's correction) |
| persons' surplus | 10 | 1800 | 0 | -1800 (260) | -21.9 | <0.001 | differs (also after Holm's correction) |
| makers' margin on goods sold | 10 | 1334 | 0 | -1334 (110) | -38.3 | <0.001 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 10 | 100.3 | 0.0 | -100.3 (6.5) | -48.9 | <0.001 | differs (also after Holm's correction) |
| deals begun by a buyer's search | 10 | 42.7 | 0.0 | -42.7 (5.4) | -24.9 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 10 | 18.5 | 0.0 | -18.5 (6.5) | -9.0 | <0.001 | differs (also after Holm's correction) |
| deals begun by a reviewer's endorsement | 10 | 13.8 | 0.0 | -13.8 (5.3) | -8.2 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 10 | 1640 | 0 | -1640 (80) | -65.0 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 10 | 8633 | 2151 | -6482 (311) | -65.9 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 10 | 20.2 | 0.0 | -20.2 (3.4) | -19.0 | <0.001 | differs (also after Holm's correction) |
| production runs blocked for lack of inputs | 10 | 1.7 | 14.2 | +12.5 (2.7) | 14.5 | <0.001 | differs (also after Holm's correction) |
| units makers sold | 10 | 126 | 0 | -126 (11) | -35.7 | <0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 10 | 412 | 416 | +4 (36) | 0.4 | 0.733 | within noise |
| cost of what makers hold unsold | 10 | 10903 | 10408 | -495 (1036) | -1.5 | 0.165 | within noise |
| bought through a reviewer's endorsement | 10 | 15.0 | 0.0 | -15.0 (4.8) | -9.9 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 10 | 1.7 | 0.0 | -1.7 (0.8) | -6.5 | <0.001 | differs (also after Holm's correction) |
| deals refunded (all) | 10 | 11.6 | 0.0 | -11.6 (1.4) | -25.7 | <0.001 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 10 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 10 | 0.671 | 0.000 | -0.671 (0.022) | -95.3 | <0.001 | differs (also after Holm's correction) |
| liked, base skills | 10 | 0.650 | 0.000 | -0.650 (0.030) | -68.5 | <0.001 | differs (also after Holm's correction) |
| surplus per person, with X skills | 10 | 90.0 | 0.0 | -90.0 (22.3) | -12.8 | <0.001 | differs (also after Holm's correction) |
| surplus per person, base skills | 10 | 60.0 | 0.0 | -60.0 (18.2) | -10.5 | <0.001 | differs (also after Holm's correction) |

### no-seller-push vs full

| measure | seeds | full | no-seller-push | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 10 | 175.3 | 113.0 | -62.3 (11.1) | -17.8 | <0.001 | differs (also after Holm's correction) |
| value of deals | 10 | 7222 | 3728 | -3494 (1100) | -10.0 | <0.001 | differs (also after Holm's correction) |
| persons' needs met | 10 | 0.900 | 0.868 | -0.031 (0.077) | -1.3 | 0.229 | within noise |
| persons' surplus | 10 | 1800 | 792 | -1009 (156) | -20.5 | <0.001 | differs (also after Holm's correction) |
| makers' margin on goods sold | 10 | 1334 | 663 | -672 (97) | -22.0 | <0.001 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 10 | 100.3 | 0.0 | -100.3 (6.5) | -48.9 | <0.001 | differs (also after Holm's correction) |
| deals begun by a buyer's search | 10 | 42.7 | 79.8 | +37.1 (9.4) | 12.4 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 10 | 18.5 | 10.4 | -8.1 (5.6) | -4.6 | 0.001 | differs (also after Holm's correction) |
| deals begun by a reviewer's endorsement | 10 | 13.8 | 22.8 | +9.0 (6.7) | 4.2 | 0.002 | differs (also after Holm's correction) |
| proposals sent | 10 | 1640 | 10 | -1630 (80) | -64.7 | <0.001 | differs (also after Holm's correction) |
| share of proposals let through | 10 | 0.416 | 0.088 | -0.328 (0.062) | -16.7 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 10 | 8633 | 4367 | -4266 (235) | -57.4 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 10 | 20.2 | 23.0 | +2.8 (2.8) | 3.2 | 0.011 | differs at 5% taken alone; not after correction |
| production runs blocked for lack of inputs | 10 | 1.7 | 0.1 | -1.6 (1.8) | -2.8 | 0.022 | differs at 5% taken alone; not after correction |
| discount off list on inputs | 9 | 0.176 | 0.161 | -0.015 (0.011) | -4.0 | 0.004 | differs (also after Holm's correction) |
| units makers sold | 10 | 126 | 65 | -61 (11) | -17.7 | <0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 10 | 412 | 418 | +6 (31) | 0.6 | 0.587 | within noise |
| cost of what makers hold unsold | 10 | 10903 | 10720 | -183 (811) | -0.7 | 0.494 | within noise |
| true quality of goods bought for needs | 10 | 0.774 | 0.788 | +0.014 (0.043) | 1.0 | 0.323 | within noise |
| share bought with test results in hand | 10 | 0.778 | 0.809 | +0.031 (0.089) | 1.1 | 0.307 | within noise |
| bought through a reviewer's endorsement | 10 | 15.0 | 21.2 | +6.2 (6.1) | 3.2 | 0.010 | differs at 5% taken alone; not after correction |
| need purchases refunded | 10 | 1.7 | 1.8 | +0.1 (1.2) | 0.3 | 0.798 | within noise |
| deals refunded (all) | 10 | 11.6 | 8.7 | -2.9 (1.8) | -5.1 | <0.001 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 10 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 10 | 0.671 | 0.650 | -0.021 (0.032) | -2.1 | 0.068 | within noise |
| liked, base skills | 10 | 0.650 | 0.647 | -0.003 (0.050) | -0.2 | 0.832 | within noise |
| surplus per person, with X skills | 10 | 90.0 | 34.8 | -55.2 (17.2) | -10.2 | <0.001 | differs (also after Holm's correction) |
| surplus per person, base skills | 10 | 60.0 | 31.2 | -28.9 (16.6) | -5.5 | <0.001 | differs (also after Holm's correction) |

### v02-economy vs full

| measure | seeds | full | v02-economy | paired difference (sd) | t | p | verdict |
|---|---|---|---|---|---|---|---|
| completed deals | 10 | 175.3 | 125.4 | -49.9 (18.6) | -8.5 | <0.001 | differs (also after Holm's correction) |
| value of deals | 10 | 7222 | 3474 | -3748 (1279) | -9.3 | <0.001 | differs (also after Holm's correction) |
| persons' needs met | 10 | 0.900 | 0.827 | -0.072 (0.089) | -2.6 | 0.030 | differs at 5% taken alone; not after correction |
| persons' surplus | 10 | 1800 | 1436 | -365 (309) | -3.7 | 0.005 | differs (also after Holm's correction) |
| deals begun by a seller's approach | 10 | 100.3 | 72.5 | -27.8 (10.9) | -8.1 | <0.001 | differs (also after Holm's correction) |
| deals begun by a buyer's search | 10 | 42.7 | 34.0 | -8.7 (4.3) | -6.4 | <0.001 | differs (also after Holm's correction) |
| deals begun by a friend's forward | 10 | 18.5 | 18.9 | +0.4 (10.0) | 0.1 | 0.902 | within noise |
| deals begun by a reviewer's endorsement | 10 | 13.8 | 0.0 | -13.8 (5.3) | -8.2 | <0.001 | differs (also after Holm's correction) |
| proposals sent | 10 | 1640 | 915 | -725 (95) | -24.1 | <0.001 | differs (also after Holm's correction) |
| share of proposals let through | 10 | 0.416 | 0.489 | +0.073 (0.029) | 7.9 | <0.001 | differs (also after Holm's correction) |
| A2A messages | 10 | 8633 | 5880 | -2753 (496) | -17.5 | <0.001 | differs (also after Holm's correction) |
| input orders (supply chain) | 10 | 20.2 | 0.0 | -20.2 (3.4) | -19.0 | <0.001 | differs (also after Holm's correction) |
| production runs blocked for lack of inputs | 10 | 1.7 | 0.0 | -1.7 (1.7) | -3.2 | 0.012 | differs at 5% taken alone; not after correction |
| units makers sold | 10 | 126 | 0 | -126 (11) | -35.7 | <0.001 | differs (also after Holm's correction) |
| units makers hold unsold at the end | 10 | 412 | 0 | -412 (44) | -29.4 | <0.001 | differs (also after Holm's correction) |
| cost of what makers hold unsold | 10 | 10903 | 0 | -10903 (1318) | -26.2 | <0.001 | differs (also after Holm's correction) |
| true quality of goods bought for needs | 10 | 0.774 | 0.767 | -0.007 (0.057) | -0.4 | 0.714 | within noise |
| share bought with test results in hand | 10 | 0.778 | 0.000 | -0.778 (0.089) | -27.7 | <0.001 | differs (also after Holm's correction) |
| bought through a reviewer's endorsement | 10 | 15.0 | 0.0 | -15.0 (4.8) | -9.9 | <0.001 | differs (also after Holm's correction) |
| need purchases refunded | 10 | 1.7 | 2.5 | +0.8 (1.0) | 2.4 | 0.037 | differs at 5% taken alone; not after correction |
| deals refunded (all) | 10 | 11.6 | 7.8 | -3.8 (2.3) | -5.2 | <0.001 | differs (also after Holm's correction) |
| paid by honest agents to bad actors | 10 | 0.00 | 0.00 | +0.00 (0.00) | - | - | identical |
| liked, with X skills | 10 | 0.671 | 0.645 | -0.026 (0.033) | -2.6 | 0.031 | differs at 5% taken alone; not after correction |
| liked, base skills | 10 | 0.650 | 0.629 | -0.021 (0.031) | -2.1 | 0.065 | within noise |
| surplus per person, with X skills | 10 | 90.0 | 68.3 | -21.7 (19.2) | -3.6 | 0.006 | differs at 5% taken alone; not after correction |
| surplus per person, base skills | 10 | 60.0 | 51.4 | -8.7 (21.8) | -1.3 | 0.240 | within noise |

