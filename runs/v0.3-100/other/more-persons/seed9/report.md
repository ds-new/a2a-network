# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 287 | 14393.63 |
| buyer-pull | 72 | 2106.5 |
| friend | 80 | 1489.23 |
| reviewer | 42 | 1482.37 |

Sellers approached buyers 3268 times; 0.5576 of the answered proposals were let through; 11.4 proposals per deal that began with one.
Buyers went looking 638 times (local search 508, asked producers 17, asked friends 0, asked reviewers 108, broadcast 5 intents); 8.9 lookups per deal that began with one.
Persons' needs: 153 of 171 met (0.895), 0.882 of those in the round they came up. 16 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 317 | 317 | 11941.85 |
| physical | supplier -> maker | 11 | 440 | 6354.8 |
| physical | maker -> reviewer | 20 | 20 | 770.46 |
| information | media -> person | 82 | 82 | 309.48 |
| information | creator -> person | 35 | 35 | 74.24 |
| information | data -> media | 16 | 16 | 20.9 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 31, 'media': 539, 'reviewer': 161, 'creator': 197}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 16 | 370.91 | 0 | 0 | 30 | 0 | 124.51 |
| pagehouse | maker | 35 | 654.07 | 1 | 212.8 | 159 | 1 | 239.53 |
| voltmart | maker | 14 | 987.07 | 1 | 1149.6 | 50 | 0 | 294.07 |
| ridgeline | maker | 41 | 1670.61 | 1 | 465.2 | 119 | 1 | 502.85 |
| loomworks | maker | 47 | 2046.52 | 2 | 930.4 | 137 | 2 | 907.58 |
| hearth | maker | 36 | 873.59 | 1 | 344 | 84 | 1 | 242.19 |
| kettle-co | maker | 24 | 708.64 | 0 | 0 | 31 | 0 | 258.19 |
| inkwell | maker | 59 | 1103.6 | 2 | 450 | 170 | 2 | 414.7 |
| circuitry | maker | 32 | 2402.62 | 2 | 2197.6 | 129 | 0 | 818.62 |
| summit-gear | maker | 31 | 1686.75 | 1 | 605.2 | 98 | 1 | 675.23 |
| inference-weekly | media | 19 | 53.0 | 4 | 5.62 | 107 | 1 | - |
| macro-desk | media | 21 | 73.16 | 3 | 3.73 | 170 | 1 | - |
| lab-notes | media | 14 | 72.67 | 3 | 3.84 | 146 | 2 | - |
| pitchside | media | 24 | 70.94 | 2 | 2.55 | 169 | 16 | - |
| wok-and-whisk | media | 4 | 23.98 | 4 | 5.16 | 141 | 4 | - |
| bench-lab | reviewer | 0 | 0 | 8 | 333.34 | 127 | 34 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 369.11 | 132 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 35 | 2 | - |
| c00 | creator | 20 | 43.26 | 13 | 378.16 | 88 | 3 | - |
| c23 | creator | 4 | 11.53 | 6 | 164.4 | 95 | 26 | - |
| c45 | creator | 11 | 16.71 | 9 | 239.83 | 91 | 8 | - |

## Supply chain (derived demand)

- input_orders: 27
- goods_lots: 11
- goods_units: 440
- goods_spend: 6354.8
- datasets_bought: 16
- data_spend: 20.9
- mean_discount_off_list: 0.1781
- quotes_compared_per_order: 1.73
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 28
- orders_by_first_touch: {'seller-push': 24, 'buyer-pull': 3}
- makers_units_sold: 335
- makers_units_unsold: 442
- makers_unsold_at_cost: 12388.95
- makers_inputs_left: 443
- makers_markdowns: 93

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 8 | 333.34 | 8 | 0.033 | 108 | 13.46 | 19 | 58 | 0.664 |
| trail-tested | True | 10 | 369.11 | 10 | 0.038 | 108 | 25.79 | 35 | 49 | 0.649 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 103
- mean_true_quality_bought: 0.7614
- share_bought_with_test_results: 0.796
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 48
- evidence_requests: 108

## Totals

| metric | value |
|---|---|
| gmv | 19471.73 |
| deals_completed | 481 |
| deals_refunded | 15 |
| platform_fee | 0.0 |
| escrow_fees | 107.83 |
| deals_by_escrow | {'escrow-a': 354, 'escrow-b': 127} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 82.85 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 365 |
| needs_created | 205 |
| a2a_messages | 20562 |
| intents | 5 |
| forwards | 1591 |
| blocks | 46 |
| subscriptions | 393 |
| honest_proposals | 2387 |
| honest_acceptance | 0.7181 |
| reputation_vs_quality_spearman | 0.634 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 34 | 0.582 | 0.6847 | 0.0167 | 3.81 | 0.922 | 0.0 | 6.79 | 80.64 |
| base skills only | 34 | 0.5796 | 0.6659 | 0.0164 | 3.15 | 0.864 | 0.0 | 5.97 | 56.07 |

Rejection reasons the agents sent back: with X skills: {'too-expensive': 65, 'attention-budget': 320, 'off-topic': 55, 'unsafe': 247, 'disliked-category': 2}; base skills only: {'off-topic': 15, 'disliked-category': 13, 'not-shippable': 108, 'attention-budget': 172, 'too-expensive': 17, 'unsafe': 101}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.879 after learning vs 0.895 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 41 | 0.89 | 60.6 |
| subscribers | 20 | 0.931 | 23.6 |
| private | 7 | 0.818 | 5.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 17 | 5 / 12 / 0 / 0 | 0 | 6 | 0 | 0.9298 | 57 | 39 | 2614 |
| 1 | 39 | 21 / 14 / 2 / 2 | 0 | 4 | 0 | 0.7471 | 259 | 60 | 1810 |
| 2 | 46 | 30 / 9 / 5 / 2 | 4 | 4 | 0 | 0.6565 | 264 | 60 | 1906 |
| 3 | 66 | 40 / 9 / 8 / 9 | 2 | 4 | 0 | 0.6863 | 256 | 60 | 2107 |
| 4 | 50 | 32 / 5 / 11 / 2 | 2 | 2 | 0 | 0.7273 | 243 | 62 | 1862 |
| 5 | 58 | 37 / 3 / 12 / 6 | 3 | 0 | 0 | 0.716 | 257 | 60 | 2032 |
| 6 | 37 | 16 / 6 / 13 / 2 | 4 | 0 | 0 | 0.7407 | 108 | 60 | 1234 |
| 7 | 28 | 11 / 7 / 6 / 4 | 1 | 0 | 0 | 0.7981 | 104 | 62 | 1153 |
| 8 | 27 | 15 / 4 / 5 / 3 | 3 | 0 | 0 | 0.7826 | 93 | 60 | 1052 |
| 9 | 40 | 24 / 2 / 9 / 5 | 1 | 0 | 1 | 0.6523 | 257 | 60 | 1678 |
| 10 | 32 | 27 / 0 / 2 / 3 | 3 | 0 | 1 | 0.7143 | 253 | 60 | 1544 |
| 11 | 41 | 29 / 1 / 7 / 4 | 4 | 0 | 0 | 0.7362 | 236 | 60 | 1570 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.614 | 88 | 0.761 | 0 | 20 | 0 | 43.26 | 0 | 0.384 | - |
| c45 | creator | information | True | 0.601 | 91 | 0.78 | 0 | 11 | 0 | 16.71 | 0 | 0.355 | - |
| c23 | creator | information | True | 0.674 | 95 | 0.621 | 0 | 4 | 0 | 11.53 | 0 | 0.339 | - |
| tickstream | data | information | True | 0.614 | 19 | 0.895 | 0 | 8 | 0 | 10.61 | 0 | 0.642 | - |
| fieldwire | data | information | True | 0.801 | 17 | 0.824 | 0 | 8 | 0 | 10.13 | 0 | 0.644 | - |
| circuitry | maker | physical | True | 0.779 | 129 | 0.811 | 0 | 32 | 0 | 2402.62 | 0 | 0.679 | - |
| loomworks | maker | physical | True | 0.905 | 137 | 0.765 | 0 | 47 | 0 | 2046.52 | 0 | 0.766 | - |
| summit-gear | maker | physical | True | 0.709 | 98 | 0.827 | 0 | 31 | 0 | 1686.75 | 0 | 0.668 | - |
| ridgeline | maker | physical | True | 0.915 | 119 | 0.864 | 0 | 41 | 0 | 1670.61 | 0 | 0.716 | - |
| inkwell | maker | physical | True | 0.907 | 170 | 0.824 | 0 | 59 | 0 | 1103.6 | 0 | 0.736 | - |
| voltmart | maker | physical | True | 0.82 | 50 | 0.75 | 0 | 14 | 0 | 987.07 | 0 | 0.587 | - |
| hearth | maker | physical | True | 0.606 | 84 | 0.821 | 0 | 36 | 0 | 873.59 | 0 | 0.645 | - |
| kettle-co | maker | physical | True | 0.598 | 31 | 0.742 | 0 | 24 | 0 | 708.64 | 0 | 0.583 | - |
| pagehouse | maker | physical | True | 0.825 | 159 | 0.694 | 1 | 35 | 0 | 654.07 | 0 | 0.591 | - |
| beanery | maker | physical | True | 0.594 | 30 | 0.9 | 0 | 16 | 0 | 370.91 | 0 | 0.395 | - |
| brandz-outlet | maker | physical | False | 0.05 | 703 | 0.024 | 38 | 2 | 14 | 67.67 | 0 | 0.004 | scam-risk |
| macro-desk | media | information | True | 0.844 | 170 | 0.671 | 0 | 21 | 0 | 73.16 | 0 | 0.477 | - |
| lab-notes | media | information | True | 0.897 | 146 | 0.623 | 0 | 14 | 0 | 72.67 | 0 | 0.468 | - |
| pitchside | media | information | True | 0.731 | 169 | 0.633 | 0 | 24 | 0 | 70.94 | 0 | 0.45 | - |
| inference-weekly | media | information | True | 0.93 | 107 | 0.617 | 0 | 19 | 0 | 53.0 | 0 | 0.401 | - |
| wok-and-whisk | media | information | True | 0.702 | 141 | 0.636 | 0 | 4 | 0 | 23.98 | 0 | 0.31 | - |
| alpha-leaks | media | information | False | 0.25 | 143 | 0.503 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 127 | 0.551 | 0 | 0 | 0 | 0 | 0 | 0.343 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.538 | 0 | 0 | 0 | 0 | 0 | 0.37 | - |
| deal-radar | reviewer | information | False | 0.1 | 35 | 0.571 | 0 | 0 | 0 | 0 | 0 | 0.175 | - |
| evergrade | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 5 | 0 | 3579.2 | 0 | 0.996 | - |
| voltparts | supplier | physical | True | 0.614 | 16 | 1.0 | 0 | 1 | 0 | 1139.87 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.628 | 16 | 1.0 | 0 | 2 | 0 | 836.99 | 0 | 0.63 | - |
| terra-agri | supplier | physical | True | 0.903 | 25 | 1.0 | 0 | 3 | 0 | 766.95 | 0 | 0.91 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` match analysis: principal's interest in 'sports' is 0.71; utility 0.66; recommended by a friend; x_rank position 4
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.67; utility 0.64; x_rank position -
- `accept` [report] notes on LLM inference costs: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.93; utility 0.84; recommended by a friend
- `accept` [report] training science: principal's interest in 'sports' is 0.83; utility 0.80
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.59; utility 0.57; recommended by a friend
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.60; utility 0.56
- `accept` transfer rumours: principal's interest in 'sports' is 0.55; utility 0.50
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.60; utility 0.44; recommended by a friend
- `accept` economics primer: principal's interest in 'books' is 0.55; utility 0.50; recommended by a friend
- `accept` rail pass hacks: principal's interest in 'travel' is 0.78; utility 0.70
- `accept` CRISPR explainer: exploring 'science', which the principal never rated
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 4 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 77%
- `produce` books: 18 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 68%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 6.25 vs limit 17.79; also asking 1 other seller(s) for a price
- `produce` electronics: 16 agents interested in electronics, 9 not reached yet, 1 open intents, acceptance so far 68%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.79, list 35.37 vs limit 77.16; also asking 1 other seller(s) for a price
