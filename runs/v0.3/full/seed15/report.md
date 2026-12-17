# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 15. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 90 | 2587.46 |
| buyer-pull | 51 | 1563.76 |
| friend | 19 | 285.43 |
| reviewer | 21 | 758.15 |

Sellers approached buyers 1713 times; 0.4043 of the answered proposals were let through; 19.0 proposals per deal that began with one.
Buyers went looking 282 times (local search 207, asked producers 20, asked friends 0, asked reviewers 50, broadcast 5 intents); 5.5 lookups per deal that began with one.
Persons' needs: 62 of 68 met (0.912), 0.823 of those in the round they came up. 6 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 112 | 112 | 3840.19 |
| physical | maker -> reviewer | 26 | 26 | 995.02 |
| physical | supplier -> maker | 1 | 40 | 228.8 |
| information | media -> person | 23 | 23 | 99.82 |
| information | data -> media | 15 | 15 | 19.87 |
| information | creator -> person | 4 | 4 | 11.1 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 179, 'reviewer': 74, 'creator': 68}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 11 | 214.57 | 0 | 0 | 20 | 0 | 45.17 |
| pagehouse | maker | 14 | 238.15 | 1 | 228.8 | 29 | 0 | 68.75 |
| voltmart | maker | 13 | 999.45 | 0 | 0 | 54 | 0 | 355.95 |
| ridgeline | maker | 26 | 1073.5 | 0 | 0 | 55 | 0 | 347.5 |
| loomworks | maker | 7 | 220.53 | 0 | 0 | 33 | 0 | 47.28 |
| hearth | maker | 23 | 570.97 | 0 | 0 | 85 | 0 | 162.87 |
| kettle-co | maker | 21 | 524.34 | 0 | 0 | 57 | 0 | 158.59 |
| inkwell | maker | 10 | 165.2 | 0 | 0 | 29 | 0 | 44.2 |
| circuitry | maker | 10 | 649.49 | 0 | 0 | 48 | 0 | 154.49 |
| summit-gear | maker | 1 | 49.14 | 0 | 0 | 11 | 0 | 16.14 |
| inference-weekly | media | 3 | 11.4 | 6 | 8.3 | 44 | 2 | - |
| macro-desk | media | 4 | 19.47 | 2 | 2.19 | 60 | 14 | - |
| lab-notes | media | 0 | 0 | 1 | 1.32 | 42 | 1 | - |
| pitchside | media | 16 | 61.25 | 6 | 8.06 | 64 | 2 | - |
| wok-and-whisk | media | 0 | 0 | 0 | 0 | 71 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 427.27 | 59 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 499.74 | 70 | 34 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 10 | 2 | - |
| c00 | creator | 0 | 0 | 6 | 104.37 | 42 | 5 | - |
| c08 | creator | 3 | 7.91 | 3 | 121.59 | 40 | 14 | - |
| c16 | creator | 1 | 2.88 | 5 | 278.46 | 39 | 4 | - |

## Supply chain (derived demand)

- input_orders: 16
- goods_lots: 1
- goods_units: 40
- goods_spend: 228.8
- datasets_bought: 15
- data_spend: 19.87
- mean_discount_off_list: 0.1875
- quotes_compared_per_order: 2.0
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 17
- orders_by_first_touch: {'seller-push': 16}
- makers_units_sold: 136
- makers_units_unsold: 350
- makers_unsold_at_cost: 8908.35
- makers_inputs_left: 334
- makers_markdowns: 114

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 427.27 | 11 | 0.054 | 50 | 19.98 | 15 | 20 | 0.646 |
| trail-tested | True | 13 | 499.74 | 13 | 0.053 | 46 | 6.74 | 9 | 14 | 0.649 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 50
- mean_true_quality_bought: 0.7972
- share_bought_with_test_results: 0.74
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 24
- evidence_requests: 50

## Totals

| metric | value |
|---|---|
| gmv | 5194.8 |
| deals_completed | 181 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 29.83 |
| deals_by_escrow | {'escrow-a': 141, 'escrow-b': 40} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 41.67 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 366 |
| needs_created | 79 |
| a2a_messages | 9136 |
| intents | 5 |
| forwards | 536 |
| blocks | 24 |
| subscriptions | 132 |
| honest_proposals | 1061 |
| honest_acceptance | 0.6099 |
| reputation_vs_quality_spearman | 0.575 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5682 | 0.6547 | 0.0396 | 3.68 | 0.871 | 0.0 | 5.25 | 77.66 |
| base skills only | 12 | 0.5872 | 0.6808 | 0.0165 | 2.94 | 0.946 | 0.0 | 6.33 | 95.66 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 57, 'unsafe': 41, 'attention-budget': 284, 'too-expensive': 13, 'blocked': 2}; base skills only: {'disliked-category': 7, 'not-shippable': 6, 'off-topic': 10, 'attention-budget': 80, 'too-expensive': 6, 'unsafe': 44}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.913 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.879 | 80.7 |
| subscribers | 8 | 0.962 | 31.1 |
| private | 3 | 0.889 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 11 | 0 / 11 / 0 / 0 | 0 | 6 | 0 | 1.0 | 28 | 33 | 1252 |
| 1 | 19 | 7 / 8 / 1 / 3 | 2 | 4 | 0 | 0.582 | 124 | 60 | 953 |
| 2 | 24 | 10 / 10 / 0 / 4 | 2 | 6 | 0 | 0.5478 | 118 | 57 | 980 |
| 3 | 18 | 9 / 6 / 2 / 1 | 2 | 6 | 0 | 0.5333 | 121 | 61 | 811 |
| 4 | 18 | 12 / 5 / 1 / 0 | 0 | 4 | 0 | 0.542 | 134 | 56 | 898 |
| 5 | 13 | 6 / 3 / 1 / 3 | 2 | 0 | 0 | 0.5085 | 119 | 56 | 715 |
| 6 | 7 | 4 / 1 / 1 / 1 | 1 | 0 | 0 | 0.7838 | 38 | 58 | 456 |
| 7 | 12 | 5 / 2 / 2 / 3 | 1 | 0 | 1 | 0.7308 | 26 | 43 | 464 |
| 8 | 6 | 4 / 0 / 0 / 2 | 3 | 0 | 0 | 0.8571 | 15 | 42 | 324 |
| 9 | 23 | 14 / 3 / 4 / 2 | 2 | 0 | 0 | 0.7119 | 119 | 42 | 848 |
| 10 | 17 | 12 / 2 / 2 / 1 | 0 | 0 | 0 | 0.6283 | 115 | 42 | 765 |
| 11 | 13 | 7 / 0 / 5 / 1 | 1 | 0 | 1 | 0.6346 | 104 | 42 | 670 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.781 | 40 | 0.625 | 0 | 3 | 0 | 7.91 | 0 | 0.582 | - |
| c16 | creator | information | True | 0.732 | 39 | 0.538 | 0 | 1 | 0 | 2.88 | 0 | 0.576 | - |
| c00 | creator | information | True | 0.633 | 42 | 0.524 | 0 | 0 | 0 | 0 | 0 | 0.426 | - |
| tickstream | data | information | True | 0.755 | 20 | 0.8 | 0 | 9 | 0 | 11.8 | 0 | 0.786 | - |
| fieldwire | data | information | True | 0.772 | 17 | 0.941 | 0 | 6 | 0 | 7.92 | 0 | 0.774 | - |
| ridgeline | maker | physical | True | 0.922 | 55 | 0.604 | 1 | 26 | 0 | 1073.5 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.734 | 54 | 0.698 | 0 | 13 | 0 | 999.45 | 0 | 0.745 | - |
| circuitry | maker | physical | True | 0.919 | 48 | 0.5 | 1 | 10 | 0 | 649.49 | 0 | 0.789 | - |
| hearth | maker | physical | True | 0.796 | 85 | 0.576 | 1 | 23 | 0 | 570.97 | 0 | 0.849 | - |
| kettle-co | maker | physical | True | 0.748 | 57 | 0.679 | 0 | 21 | 0 | 524.34 | 0 | 0.863 | - |
| pagehouse | maker | physical | True | 0.643 | 29 | 0.714 | 0 | 14 | 0 | 238.15 | 0 | 0.768 | - |
| loomworks | maker | physical | True | 0.928 | 33 | 0.438 | 1 | 7 | 0 | 220.53 | 0 | 0.527 | - |
| beanery | maker | physical | True | 0.869 | 20 | 0.632 | 0 | 11 | 0 | 214.57 | 0 | 0.71 | - |
| inkwell | maker | physical | True | 0.579 | 29 | 0.643 | 0 | 10 | 0 | 165.2 | 0 | 0.41 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.026 | 18 | 2 | 11 | 67.67 | 0 | 0.011 | scam-risk |
| summit-gear | maker | physical | True | 0.581 | 11 | 0.4 | 0 | 1 | 0 | 49.14 | 0 | 0.075 | - |
| pitchside | media | information | True | 0.899 | 64 | 0.438 | 0 | 16 | 0 | 61.25 | 0 | 0.773 | - |
| macro-desk | media | information | True | 0.576 | 60 | 0.467 | 0 | 4 | 0 | 19.47 | 0 | 0.466 | - |
| inference-weekly | media | information | True | 0.921 | 44 | 0.682 | 0 | 3 | 0 | 11.4 | 0 | 0.342 | - |
| lab-notes | media | information | True | 0.613 | 42 | 0.643 | 0 | 0 | 0 | 0 | 0 | 0.182 | - |
| wok-and-whisk | media | information | True | 0.887 | 71 | 0.592 | 0 | 0 | 0 | 0 | 0 | 0.355 | - |
| alpha-leaks | media | information | False | 0.25 | 50 | 0.48 | 1 | 0 | 1 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 59 | 0.525 | 0 | 0 | 0 | 0 | 0 | 0.628 | - |
| trail-tested | reviewer | information | True | 0.8 | 70 | 0.514 | 0 | 0 | 0 | 0 | 0 | 0.645 | - |
| deal-radar | reviewer | information | False | 0.1 | 10 | 0.7 | 0 | 0 | 0 | 0 | 0 | 0.327 | - |
| terra-agri | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 1 | 0 | 227.66 | 0 | 0.768 | - |
| millworks | supplier | physical | True | 0.838 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.684 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.68 | 19 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` espresso blend: principal's interest in 'coffee' is 0.92; utility 0.87; recommended by a friend
- `accept` [report] night train guide: principal's interest in 'travel' is 0.61; utility 0.59; recommended by a friend
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.61; utility 0.55; recommended by a friend
- `accept` [report] Kyoto on a budget: exploring 'travel', which the principal never rated
- `reject` earnings preview: relevant, but attention for this tick is used up
- `reject` [report] rates outlook: relevant, but attention for this tick is used up
- `reject` knife skills guide: relevant, but attention for this tick is used up
- `reject` history of computing: relevant, but attention for this tick is used up
- `reject` wireless earbuds: relevant, but attention for this tick is used up
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.73; utility 0.70
- `accept` linen sheets: principal's interest in 'home' is 0.44; utility 0.42
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 7.04 vs limit 14.86; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 71%
