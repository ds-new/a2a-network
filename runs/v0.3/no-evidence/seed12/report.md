# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 12. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 101 | 6394.47 |
| buyer-pull | 58 | 1990.35 |
| friend | 21 | 570.72 |
| reviewer | 0 | 0 |

Sellers approached buyers 1715 times; 0.4365 of the answered proposals were let through; 17.0 proposals per deal that began with one.
Buyers went looking 320 times (local search 286, asked producers 25, asked friends 1, asked reviewers 0, broadcast 8 intents); 5.5 lookups per deal that began with one.
Persons' needs: 47 of 59 met (0.797), 0.702 of those in the round they came up. 14 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 101 | 101 | 3964.51 |
| physical | supplier -> maker | 6 | 240 | 3960.8 |
| physical | maker -> reviewer | 25 | 25 | 914.28 |
| information | media -> person | 16 | 16 | 60.99 |
| information | creator -> person | 11 | 11 | 30.65 |
| information | data -> media | 21 | 21 | 24.31 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 174, 'reviewer': 82, 'creator': 75}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 12 | 247.76 | 0 | 0 | 38 | 0 | 62.96 |
| pagehouse | maker | 7 | 118.82 | 1 | 214.4 | 24 | 1 | 34.12 |
| voltmart | maker | 1 | 87.07 | 1 | 1028 | 1 | 0 | 37.57 |
| ridgeline | maker | 25 | 1027.42 | 1 | 674.8 | 66 | 0 | 268.42 |
| loomworks | maker | 7 | 255.0 | 0 | 0 | 35 | 0 | 81.75 |
| hearth | maker | 24 | 645.7 | 1 | 358.8 | 74 | 1 | 196.78 |
| kettle-co | maker | 10 | 269.04 | 0 | 0 | 66 | 0 | 84.24 |
| inkwell | maker | 4 | 67.22 | 0 | 0 | 23 | 0 | 18.82 |
| circuitry | maker | 19 | 1320.51 | 1 | 1090.8 | 41 | 0 | 380.01 |
| summit-gear | maker | 15 | 719.79 | 1 | 594 | 51 | 1 | 224.79 |
| inference-weekly | media | 4 | 11.34 | 5 | 5.69 | 53 | 2 | - |
| macro-desk | media | 2 | 5.85 | 4 | 5.03 | 27 | 11 | - |
| lab-notes | media | 4 | 18.34 | 8 | 9.39 | 79 | 7 | - |
| pitchside | media | 5 | 17.02 | 3 | 3.11 | 40 | 9 | - |
| wok-and-whisk | media | 1 | 5.77 | 1 | 1.09 | 43 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 456.52 | 66 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 389.75 | 83 | 34 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 7 | 2 | - |
| c00 | creator | 3 | 9.22 | 6 | 232.12 | 62 | 6 | - |
| c08 | creator | 7 | 17.11 | 8 | 183.83 | 46 | 3 | - |
| c16 | creator | 1 | 2.96 | 8 | 333.63 | 20 | 15 | - |

## Supply chain (derived demand)

- input_orders: 27
- goods_lots: 6
- goods_units: 240
- goods_spend: 3960.8
- datasets_bought: 21
- data_spend: 24.31
- mean_discount_off_list: 0.1812
- quotes_compared_per_order: 1.83
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 29
- orders_by_first_touch: {'seller-push': 25, 'buyer-pull': 2}
- makers_units_sold: 124
- makers_units_unsold: 458
- makers_unsold_at_cost: 11732.85
- makers_inputs_left: 438
- makers_markdowns: 128

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 456.52 | 11 | 0.033 | 0 | 0 | 0 | 19 | 0.644 |
| trail-tested | True | 12 | 389.75 | 12 | 0.039 | 0 | 0 | 0 | 13 | 0.559 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.7656
- share_bought_with_test_results: 0.708
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8955.54 |
| deals_completed | 180 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 49.38 |
| deals_by_escrow | {'escrow-a': 131, 'escrow-b': 49} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 27.44 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 401 |
| needs_created | 67 |
| a2a_messages | 8845 |
| intents | 8 |
| forwards | 462 |
| blocks | 21 |
| subscriptions | 134 |
| honest_proposals | 1063 |
| honest_acceptance | 0.6711 |
| reputation_vs_quality_spearman | 0.342 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5713 | 0.6499 | 0.0243 | 4.01 | 0.833 | 0.0 | 6.25 | 78.28 |
| base skills only | 12 | 0.5605 | 0.6745 | 0.0234 | 2.97 | 0.759 | 0.0 | 4.42 | 78.6 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 27, 'attention-budget': 235, 'disliked-category': 14, 'unsafe': 110, 'too-expensive': 30, 'blocked': 2}; base skills only: {'off-topic': 11, 'not-shippable': 82, 'attention-budget': 56, 'unsafe': 27, 'too-expensive': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.898 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.867 | 75.2 |
| subscribers | 8 | 0.731 | 38.4 |
| private | 3 | 0.667 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 1 / 9 / 0 / 0 | 0 | 6 | 0 | 0.96 | 25 | 42 | 1266 |
| 1 | 16 | 11 / 5 / 0 / 0 | 2 | 2 | 0 | 0.6303 | 119 | 60 | 821 |
| 2 | 20 | 11 / 7 / 2 / 0 | 4 | 6 | 0 | 0.646 | 113 | 60 | 795 |
| 3 | 21 | 11 / 9 / 1 / 0 | 3 | 5 | 0 | 0.6325 | 118 | 61 | 834 |
| 4 | 17 | 9 / 4 / 4 / 0 | 3 | 4 | 0 | 0.675 | 121 | 62 | 804 |
| 5 | 23 | 18 / 3 / 2 / 0 | 3 | 2 | 0 | 0.678 | 118 | 47 | 851 |
| 6 | 11 | 3 / 6 / 2 / 0 | 1 | 0 | 0 | 0.7308 | 26 | 50 | 453 |
| 7 | 17 | 5 / 9 / 3 / 0 | 2 | 0 | 0 | 0.7273 | 33 | 42 | 573 |
| 8 | 11 | 3 / 5 / 3 / 0 | 2 | 0 | 0 | 0.7778 | 29 | 42 | 467 |
| 9 | 10 | 8 / 0 / 2 / 0 | 2 | 0 | 1 | 0.6406 | 128 | 42 | 665 |
| 10 | 13 | 11 / 1 / 1 / 0 | 3 | 0 | 0 | 0.6814 | 117 | 42 | 684 |
| 11 | 11 | 10 / 0 / 1 / 0 | 2 | 0 | 1 | 0.6726 | 116 | 42 | 632 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.778 | 46 | 0.543 | 0 | 7 | 0 | 17.11 | 0 | 0.521 | - |
| c00 | creator | information | True | 0.637 | 62 | 0.677 | 0 | 3 | 0 | 9.22 | 0 | 0.541 | - |
| c16 | creator | information | True | 0.725 | 20 | 0.4 | 0 | 1 | 0 | 2.96 | 0 | 0.381 | - |
| tickstream | data | information | True | 0.609 | 22 | 0.762 | 0 | 14 | 0 | 15.87 | 0 | 0.684 | - |
| fieldwire | data | information | True | 0.677 | 20 | 0.842 | 0 | 7 | 0 | 8.23 | 0 | 0.679 | - |
| circuitry | maker | physical | True | 0.674 | 41 | 0.795 | 0 | 19 | 0 | 1320.51 | 0 | 0.915 | - |
| ridgeline | maker | physical | True | 0.719 | 66 | 0.754 | 0 | 25 | 0 | 1027.42 | 0 | 0.845 | - |
| summit-gear | maker | physical | True | 0.755 | 51 | 0.833 | 0 | 15 | 0 | 719.79 | 0 | 0.839 | - |
| hearth | maker | physical | True | 0.876 | 74 | 0.784 | 0 | 24 | 0 | 645.7 | 0 | 0.861 | - |
| kettle-co | maker | physical | True | 0.794 | 66 | 0.545 | 1 | 10 | 0 | 269.04 | 0 | 0.565 | - |
| loomworks | maker | physical | True | 0.94 | 35 | 0.571 | 0 | 7 | 0 | 255.0 | 0 | 0.508 | - |
| beanery | maker | physical | True | 0.878 | 38 | 0.789 | 0 | 12 | 0 | 247.76 | 0 | 0.648 | - |
| pagehouse | maker | physical | True | 0.869 | 24 | 0.8 | 0 | 7 | 0 | 118.82 | 1 | 0.458 | - |
| voltmart | maker | physical | True | 0.586 | 1 | 0.0 | 0 | 1 | 0 | 87.07 | 0 | 0.558 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.012 | 30 | 2 | 8 | 67.67 | 0 | 0.015 | scam-risk |
| inkwell | maker | physical | True | 0.693 | 23 | 0.417 | 0 | 4 | 0 | 67.22 | 2 | 0.251 | - |
| lab-notes | media | information | True | 0.634 | 79 | 0.636 | 0 | 4 | 0 | 18.34 | 0 | 0.526 | - |
| pitchside | media | information | True | 0.829 | 40 | 0.775 | 0 | 5 | 0 | 17.02 | 0 | 0.375 | - |
| inference-weekly | media | information | True | 0.565 | 53 | 0.5 | 0 | 4 | 0 | 11.34 | 0 | 0.203 | - |
| macro-desk | media | information | True | 0.791 | 27 | 0.63 | 0 | 2 | 0 | 5.85 | 0 | 0.296 | - |
| wok-and-whisk | media | information | True | 0.736 | 43 | 0.628 | 0 | 1 | 0 | 5.77 | 0 | 0.172 | - |
| alpha-leaks | media | information | False | 0.25 | 53 | 0.453 | 0 | 0 | 0 | 0 | 0 | 0.033 | - |
| bench-lab | reviewer | information | True | 0.8 | 66 | 0.455 | 0 | 0 | 0 | 0 | 0 | 0.56 | - |
| trail-tested | reviewer | information | True | 0.8 | 83 | 0.566 | 0 | 0 | 0 | 0 | 0 | 0.549 | - |
| deal-radar | reviewer | information | False | 0.1 | 7 | 0.714 | 0 | 0 | 0 | 0 | 0 | 0.251 | - |
| evergrade | supplier | physical | True | 0.917 | 21 | 0.952 | 0 | 2 | 0 | 2108.21 | 0 | 0.866 | - |
| millworks | supplier | physical | True | 0.884 | 21 | 0.905 | 0 | 3 | 0 | 1475.79 | 0 | 0.901 | - |
| terra-agri | supplier | physical | True | 0.65 | 25 | 1.0 | 0 | 1 | 0 | 357.01 | 0 | 0.841 | - |
| voltparts | supplier | physical | True | 0.795 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` running shorts: principal's interest in 'apparel' is 0.91; utility 0.82
- `accept` [report] rates outlook: principal's interest in 'markets' is 0.72; utility 0.62
- `accept` water filter: principal's interest in 'outdoor' is 0.58; utility 0.54
- `accept` [report] FX weekly: principal's interest in 'markets' is 0.84; utility 0.67; recommended by a friend
- `reject` running shorts: relevant, but attention for this tick is used up
- `reject` water filter: relevant, but attention for this tick is used up
- `accept` rail pass hacks: principal's interest in 'travel' is 0.67; utility 0.59; x_rank position 3
- `reject` running shorts: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` water filter: principal's interest in 'outdoor' is 0.83; utility 0.80
- `accept` water filter: principal's interest in 'outdoor' is 0.83; utility 0.70
- `accept` night train guide: principal's interest in 'travel' is 0.63; utility 0.57
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 5 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 73%
- `produce` books: 6 agents interested in books, 3 not reached yet, 1 open intents, acceptance so far 76%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.71, list 6.95 vs limit 18.05; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 4 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.67, list 34.11 vs limit 71.16; also asking 1 other seller(s) for a price
