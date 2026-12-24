# Agora agent-network simulation report

56 agents, 42 rounds, transport `memory`, seed 51. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 87 | 1298.66 |
| buyer-pull | 357 | 7527.21 |
| friend | 45 | 453.52 |
| reviewer | 2 | 58.3 |
| platform | 0 | 0 |

Sellers approached buyers 4344 times; 0.3829 of the answered proposals were let through; 49.9 proposals per deal that began with one.
Buyers went looking 3638 times (local search 2282, asked producers 696, asked friends 420, asked reviewers 67, broadcast 173 intents); 10.2 lookups per deal that began with one.
Persons' needs: 143 of 176 met (0.812), 0.587 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 124 | 124 | 4199.89 |
| physical | supplier -> maker | 15 | 225 | 2878.2 |
| physical | maker -> reviewer | 27 | 27 | 1059.17 |
| physical | reviewer -> person | 13 | 13 | 374.0 |
| information | media -> person | 102 | 102 | 441.83 |
| information | creator -> person | 122 | 122 | 276.73 |
| information | data -> media | 88 | 88 | 107.87 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 17, 'media': 377, 'reviewer': 7, 'creator': 39}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.32 | 0 | 0 | 9 | 0 | 11.52 |
| pagehouse | maker | 10 | 159.81 | 1 | 79.65 | 18 | 1 | 40.48 |
| voltmart | maker | 5 | 353.7 | 1 | 366.45 | 40 | 1 | 93.34 |
| ridgeline | maker | 32 | 1311.2 | 3 | 616.5 | 325 | 3 | 349.8 |
| loomworks | maker | 6 | 218.48 | 1 | 173.1 | 0 | 1 | 69.98 |
| hearth | maker | 22 | 504.62 | 2 | 238.65 | 198 | 2 | 117.44 |
| kettle-co | maker | 32 | 737.84 | 3 | 369.6 | 237 | 3 | 173.05 |
| inkwell | maker | 10 | 158.82 | 1 | 79.65 | 53 | 1 | 38.2 |
| circuitry | maker | 18 | 1202.14 | 2 | 732.9 | 254 | 2 | 298.27 |
| summit-gear | maker | 5 | 235.43 | 1 | 221.7 | 21 | 1 | 70.43 |
| inference-weekly | media | 6 | 26.95 | 13 | 17.16 | 44 | 13 | - |
| macro-desk | media | 15 | 66.78 | 15 | 17.6 | 57 | 34 | - |
| lab-notes | media | 35 | 140.25 | 22 | 25.8 | 96 | 52 | - |
| pitchside | media | 9 | 36.13 | 17 | 20.37 | 43 | 56 | - |
| wok-and-whisk | media | 37 | 167.82 | 21 | 26.94 | 129 | 81 | - |
| bench-lab | reviewer | 5 | 170.42 | 10 | 451.9 | 1 | 145 | - |
| trail-tested | reviewer | 8 | 201.41 | 8 | 313.46 | 0 | 144 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 293.81 | 0 | 112 | - |
| c00 | creator | 45 | 95.07 | 17 | 203.44 | 15 | 95 | - |
| c08 | creator | 55 | 109.85 | 13 | 365.17 | 5 | 89 | - |
| c16 | creator | 22 | 65.84 | 15 | 259.0 | 5 | 130 | - |

## Supply chain (derived demand)

- input_orders: 103
- goods_lots: 15
- goods_units: 225
- goods_spend: 2878.2
- datasets_bought: 88
- data_spend: 107.87
- mean_discount_off_list: 0.1754
- quotes_compared_per_order: 2.0
- production_blocked: 40
- production_blocked_makers: 0
- shortages_reported: 40
- input_needs_opened: 105
- orders_by_first_touch: {'buyer-pull': 103}
- makers_units_sold: 142
- makers_units_unsold: 90
- makers_unsold_at_cost: 2294.8
- makers_inputs_left: 149
- makers_markdowns: 761

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 451.9 | 10 | 0.035 | 67 | 1.89 | 1 | 17 | 0.594 |
| trail-tested | True | 8 | 313.46 | 8 | 0.051 | 63 | 2.45 | 2 | 12 | 0.606 |
| deal-radar | False | 9 | 293.81 | 9 | 0.97 | 4 | 0 | 0 | 0 | 0.096 |

- persons_goods_bought_for_needs: 48
- mean_true_quality_bought: 0.694
- share_bought_with_test_results: 0.25
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 3
- evidence_requests: 67

## Totals

| metric | value |
|---|---|
| gmv | 9337.69 |
| deals_completed | 491 |
| deals_refunded | 65 |
| escrow_fees | 50.94 |
| deals_by_escrow | {'escrow-a': 398, 'escrow-b': 93} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.73 |
| platform_income | 0 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 292.34 |
| money_conserved | True |
| offers_published | 3516 |
| needs_created | 185 |
| a2a_messages | 72677 |
| intents | 173 |
| forwards | 2627 |
| blocks | 33 |
| subscriptions | 239 |
| honest_proposals | 1571 |
| honest_acceptance | 0.8686 |
| reputation_vs_quality_spearman | 0.901 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5938 | 0.6738 | 0.0483 | 4.56 | 0.847 | 0.0 | 15.83 | 98.85 |
| base skills only | 12 | 0.5567 | 0.6479 | 0.0522 | 4.83 | 0.769 | 0.0 | 14.25 | 78.5 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 604, 'duplicate': 39, 'off-topic': 69, 'blocked': 18, 'too-expensive': 55, 'attention-budget': 128, 'disliked-category': 6}; base skills only: {'unsafe': 243, 'attention-budget': 98, 'not-shippable': 32, 'duplicate': 34, 'too-expensive': 58, 'off-topic': 40, 'blocked': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.932 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.82 | 131.2 |
| subscribers | 8 | 0.821 | 98.1 |
| private | 3 | 0.75 | 42.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 4 | 0 | 1.0 | 0 | 60 | 2131 |
| 1 | 9 | 0 / 9 / 0 / 0 / 0 | 0 | 5 | 0 | 1.0 | 25 | 60 | 1481 |
| 2 | 17 | 2 / 14 / 1 / 0 / 0 | 5 | 5 | 1 | 0.7941 | 35 | 60 | 1650 |
| 3 | 13 | 1 / 12 / 0 / 0 / 0 | 3 | 2 | 0 | 0.8667 | 40 | 62 | 1598 |
| 4 | 9 | 0 / 8 / 1 / 0 / 0 | 3 | 1 | 0 | 0.6154 | 31 | 65 | 1602 |
| 5 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 2 | 0 | 0.6667 | 20 | 60 | 1532 |
| 6 | 15 | 2 / 9 / 4 / 0 / 0 | 4 | 0 | 1 | 0.7391 | 29 | 62 | 1743 |
| 7 | 11 | 5 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.68 | 41 | 67 | 1588 |
| 8 | 14 | 0 / 12 / 2 / 0 / 0 | 3 | 0 | 1 | 0.7826 | 29 | 65 | 1608 |
| 9 | 31 | 3 / 26 / 2 / 0 / 0 | 5 | 3 | 3 | 0.8 | 28 | 61 | 1949 |
| 10 | 15 | 2 / 13 / 0 / 0 / 0 | 2 | 0 | 0 | 0.75 | 23 | 66 | 1691 |
| 11 | 26 | 4 / 17 / 5 / 0 / 0 | 6 | 0 | 1 | 0.72 | 44 | 62 | 1935 |
| 12 | 13 | 1 / 9 / 3 / 0 / 0 | 1 | 0 | 0 | 0.9259 | 31 | 74 | 1895 |
| 13 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 47 | 60 | 1641 |
| 14 | 11 | 0 / 9 / 2 / 0 / 0 | 1 | 0 | 1 | 0.913 | 30 | 69 | 1579 |
| 15 | 17 | 5 / 12 / 0 / 0 / 0 | 4 | 0 | 1 | 0.8462 | 42 | 79 | 1777 |
| 16 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6897 | 37 | 67 | 1527 |
| 17 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 2 | 0 | 0.96 | 39 | 65 | 1778 |
| 18 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8846 | 47 | 70 | 1714 |
| 19 | 9 | 3 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9259 | 38 | 70 | 1551 |
| 20 | 12 | 1 / 7 / 3 / 1 / 0 | 2 | 0 | 1 | 0.8571 | 40 | 73 | 1655 |
| 21 | 11 | 2 / 9 / 0 / 0 / 0 | 1 | 2 | 1 | 0.9259 | 26 | 60 | 1712 |
| 22 | 5 | 4 / 1 / 0 / 0 / 0 | 0 | 0 | 1 | 0.9231 | 45 | 60 | 1524 |
| 23 | 11 | 3 / 6 / 2 / 0 / 0 | 3 | 0 | 2 | 0.963 | 33 | 60 | 1602 |
| 24 | 11 | 3 / 6 / 2 / 0 / 0 | 1 | 0 | 0 | 0.9697 | 33 | 75 | 1839 |
| 25 | 19 | 2 / 14 / 3 / 0 / 0 | 5 | 0 | 2 | 0.8718 | 43 | 71 | 1720 |
| 26 | 12 | 5 / 5 / 2 / 0 / 0 | 4 | 0 | 1 | 0.9091 | 39 | 62 | 1658 |
| 27 | 8 | 3 / 5 / 0 / 0 / 0 | 2 | 0 | 1 | 0.9333 | 51 | 77 | 1805 |
| 28 | 13 | 3 / 9 / 1 / 0 / 0 | 4 | 0 | 2 | 0.9048 | 59 | 70 | 1742 |
| 29 | 4 | 0 / 3 / 1 / 0 / 0 | 2 | 1 | 2 | 0.9118 | 45 | 65 | 1691 |
| 30 | 13 | 3 / 7 / 3 / 0 / 0 | 2 | 0 | 3 | 0.9333 | 37 | 62 | 1806 |
| 31 | 4 | 0 / 3 / 1 / 0 / 0 | 2 | 0 | 2 | 0.88 | 35 | 64 | 1588 |
| 32 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 0 | 2 | 0.9032 | 48 | 73 | 1712 |
| 33 | 10 | 2 / 7 / 1 / 0 / 0 | 4 | 0 | 1 | 0.8929 | 36 | 60 | 1865 |
| 34 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.931 | 37 | 60 | 1689 |
| 35 | 7 | 1 / 6 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8108 | 44 | 60 | 1731 |
| 36 | 6 | 2 / 4 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7714 | 47 | 72 | 1925 |
| 37 | 13 | 1 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 44 | 67 | 1858 |
| 38 | 9 | 1 / 8 / 0 / 0 / 0 | 3 | 0 | 2 | 1.0 | 28 | 60 | 1762 |
| 39 | 14 | 5 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.9355 | 45 | 72 | 1901 |
| 40 | 11 | 4 / 6 / 0 / 1 / 0 | 3 | 0 | 3 | 1.0 | 48 | 64 | 1787 |
| 41 | 8 | 2 / 5 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 52 | 65 | 1884 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.876 | 5 | 0.684 | 0 | 55 | 0 | 109.85 | 0 | 0.799 | - |
| c00 | creator | information | True | 0.703 | 15 | 0.842 | 0 | 45 | 0 | 95.07 | 0 | 0.614 | - |
| c16 | creator | information | True | 0.574 | 5 | 0.625 | 0 | 22 | 0 | 65.84 | 0 | 0.496 | - |
| fieldwire | data | information | True | 0.855 | 14 | 1.0 | 0 | 46 | 0 | 55.93 | 10 | 0.0 | - |
| tickstream | data | information | True | 0.631 | 7 | 1.0 | 0 | 42 | 0 | 51.06 | 7 | 0.0 | - |
| ridgeline | maker | physical | True | 0.889 | 325 | 0.966 | 0 | 32 | 0 | 1311.2 | 0 | 0.882 | - |
| circuitry | maker | physical | True | 0.582 | 254 | 0.865 | 0 | 18 | 0 | 1202.14 | 0 | 0.765 | - |
| kettle-co | maker | physical | True | 0.888 | 237 | 0.865 | 1 | 32 | 1 | 737.84 | 0 | 0.675 | - |
| hearth | maker | physical | True | 0.906 | 198 | 0.943 | 0 | 22 | 0 | 504.62 | 0 | 0.565 | - |
| voltmart | maker | physical | True | 0.797 | 40 | 0.667 | 1 | 5 | 1 | 353.7 | 0 | 0.22 | - |
| summit-gear | maker | physical | True | 0.64 | 21 | 1.0 | 0 | 5 | 0 | 235.43 | 0 | 0.39 | - |
| loomworks | maker | physical | True | 0.414 | 0 | - | 0 | 6 | 0 | 218.48 | 0 | 0.193 | - |
| pagehouse | maker | physical | True | 0.526 | 18 | 0.826 | 1 | 10 | 1 | 159.81 | 0 | 0.112 | - |
| inkwell | maker | physical | True | 0.376 | 53 | 0.966 | 0 | 10 | 0 | 158.82 | 0 | 0.096 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 279 | 0.012 | 2 | 2 | 7 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 274 | 0.026 | 0 | 2 | 6 | 67.67 | 2 | 0.014 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 270 | 0.05 | 0 | 2 | 4 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 261 | 0.007 | 1 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| beanery | maker | physical | True | 0.318 | 9 | 0.667 | 0 | 2 | 0 | 42.32 | 0 | 0.08 | - |
| brandz-outlet~8 | maker | physical | False | 0.05 | 252 | 0.038 | 0 | 1 | 6 | 21.66 | 2 | 0.003 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 272 | 0.025 | 4 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 275 | 0.007 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~7 | maker | physical | False | 0.05 | 257 | 0.007 | 2 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~9 | maker | physical | False | 0.05 | 247 | 0.021 | 1 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~10 | maker | physical | False | 0.05 | 246 | 0.041 | 1 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~11 | maker | physical | False | 0.05 | 123 | 0.041 | 0 | 0 | 7 | 0 | 0 | 0.002 | - |
| wok-and-whisk | media | information | True | 0.904 | 129 | 0.864 | 0 | 37 | 0 | 167.82 | 0 | 0.712 | - |
| lab-notes | media | information | True | 0.771 | 96 | 0.821 | 0 | 35 | 0 | 140.25 | 0 | 0.565 | - |
| macro-desk | media | information | True | 0.736 | 57 | 0.797 | 0 | 15 | 0 | 66.78 | 0 | 0.421 | - |
| pitchside | media | information | True | 0.651 | 43 | 0.943 | 0 | 9 | 0 | 36.13 | 0 | 0.257 | - |
| inference-weekly | media | information | True | 0.874 | 44 | 0.769 | 0 | 6 | 0 | 26.95 | 0 | 0.201 | - |
| alpha-leaks | media | information | False | 0.25 | 17 | 0.25 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 8 | 0 | 201.41 | 0 | 0.648 | - |
| bench-lab | reviewer | information | True | 0.8 | 1 | 0.429 | 0 | 5 | 0 | 170.42 | 0 | 0.69 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.473 | - |
| voltparts | supplier | physical | True | 0.792 | 0 | - | 0 | 5 | 0 | 1366.1 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.741 | 0 | - | 0 | 5 | 0 | 1006.23 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.887 | 0 | - | 0 | 5 | 0 | 491.48 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.739 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Aster dome tent Alta: principal's interest in 'outdoor' is 0.78; utility 0.70
- `accept` Elm 招牌拼配咖啡，脱咖啡因: principal's interest in 'coffee' is 0.70; utility 0.65
- `accept` [guide] five days on foot, with children under ten: principal's interest in 'travel' is 0.35; utility 0.33
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.60; utility 0.56
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.60; utility 0.56
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.60; utility 0.56
- `accept` [菜谱] 节日蛋糕，杏仁饼底: principal's interest in 'cooking' is 0.79; utility 0.73; x_rank position 1
- `accept` Juno skillet Ember, 20 cm: principal's interest in 'home' is 0.70; utility 0.65; x_rank position 2
- `accept` Opal office keyboard: principal's interest in 'electronics' is 0.68; utility 0.63; x_rank position 3
- `accept` [菜谱] 节日蛋糕，杏仁饼底: principal's interest in 'cooking' is 0.60; utility 0.56
- `accept` Iven table lamp Orbit, rechargeable battery: principal's interest in 'home' is 0.60; utility 0.55
- `accept` [plan] road running: principal's interest in 'sports' is 0.32; utility 0.27
- `produce` books: 3 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 87%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.29 vs limit 13.64; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 10 not reached yet, 0 open intents, acceptance so far 33%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 30.07 vs limit 50.85; also asking 1 other seller(s) for a price
