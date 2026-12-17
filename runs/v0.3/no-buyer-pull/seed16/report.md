# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 16. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 99 | 3073.0 |
| buyer-pull | 0 | 0 |
| friend | 19 | 424.6 |
| reviewer | 0 | 0 |

Sellers approached buyers 1556 times; 0.4514 of the answered proposals were let through; 15.7 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 45 of 72 met (0.625), 0.378 of those in the round they came up. 6 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 85 | 85 | 3382.65 |
| information | media -> person | 15 | 15 | 70.66 |
| information | creator -> person | 10 | 10 | 33.61 |
| information | data -> media | 8 | 8 | 10.68 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 210, 'reviewer': 0, 'creator': 94}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 150.36 | 0 | 0 | 41 | 0 | 42.56 |
| pagehouse | maker | 12 | 200.69 | 0 | 0 | 33 | 0 | 55.49 |
| voltmart | maker | 9 | 569.53 | 0 | 0 | 56 | 0 | 124.03 |
| ridgeline | maker | 14 | 656.46 | 0 | 0 | 43 | 0 | 202.71 |
| loomworks | maker | 6 | 179.24 | 0 | 0 | 24 | 0 | 30.74 |
| hearth | maker | 9 | 203.5 | 0 | 0 | 51 | 0 | 45.65 |
| kettle-co | maker | 3 | 77.39 | 0 | 0 | 43 | 0 | 23.49 |
| inkwell | maker | 4 | 69.99 | 0 | 0 | 34 | 0 | 21.59 |
| circuitry | maker | 16 | 1030.18 | 0 | 0 | 56 | 0 | 238.18 |
| summit-gear | maker | 5 | 211.52 | 0 | 0 | 33 | 0 | 46.52 |
| inference-weekly | media | 2 | 7.89 | 3 | 4.5 | 64 | 0 | - |
| macro-desk | media | 4 | 11.81 | 0 | 0 | 56 | 0 | - |
| lab-notes | media | 6 | 35.63 | 2 | 2.38 | 78 | 0 | - |
| pitchside | media | 1 | 4.78 | 1 | 1.26 | 41 | 0 | - |
| wok-and-whisk | media | 2 | 7.05 | 2 | 2.54 | 25 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 0 | 0 | 2 | 43.13 | 8 | 0 | - |
| c08 | creator | 9 | 29.59 | 12 | 369.38 | 65 | 0 | - |
| c16 | creator | 1 | 2.46 | 6 | 306.4 | 53 | 0 | - |

## Supply chain (derived demand)

- input_orders: 8
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 8
- data_spend: 10.68
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 4
- shortages_reported: 4
- input_needs_opened: 11
- orders_by_first_touch: {'seller-push': 8}
- makers_units_sold: 85
- makers_units_unsold: 339
- makers_unsold_at_cost: 8441.4
- makers_inputs_left: 356
- makers_markdowns: 124

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 20 | 0.517 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 15 | 0.413 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 22
- mean_true_quality_bought: 0.7545
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 3497.6 |
| deals_completed | 118 |
| deals_refunded | 3 |
| platform_fee | 0.0 |
| escrow_fees | 18.45 |
| deals_by_escrow | {'escrow-a': 105, 'escrow-b': 13} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 20.48 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 346 |
| needs_created | 85 |
| a2a_messages | 7290 |
| intents | 0 |
| forwards | 402 |
| blocks | 26 |
| subscriptions | 95 |
| honest_proposals | 916 |
| honest_acceptance | 0.7243 |
| reputation_vs_quality_spearman | 0.588 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.619 | 0.7036 | 0.0128 | 3.26 | 0.737 | 4.0 | 6.25 | 112.14 |
| base skills only | 12 | 0.6025 | 0.6875 | 0.0351 | 1.78 | 0.5 | 4.0 | 2.92 | 34.88 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 6, 'off-topic': 10, 'too-expensive': 8, 'attention-budget': 190, 'unsafe': 51}; base skills only: {'off-topic': 13, 'disliked-category': 3, 'attention-budget': 30, 'too-expensive': 1, 'not-shippable': 10, 'unsafe': 32}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.908 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.773 | 72.4 |
| subscribers | 8 | 0.611 | 26.1 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2 | 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.963 | 27 | 39 | 1091 |
| 1 | 8 | 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7288 | 119 | 60 | 668 |
| 2 | 12 | 9 / 0 / 3 / 0 | 1 | 0 | 0 | 0.697 | 101 | 46 | 660 |
| 3 | 14 | 10 / 0 / 4 / 0 | 0 | 0 | 0 | 0.6869 | 101 | 60 | 693 |
| 4 | 11 | 9 / 0 / 2 / 0 | 1 | 0 | 1 | 0.7059 | 105 | 54 | 661 |
| 5 | 14 | 11 / 0 / 3 / 0 | 1 | 0 | 1 | 0.6509 | 107 | 60 | 689 |
| 6 | 1 | 0 / 0 / 1 / 0 | 0 | 0 | 0 | 0.7857 | 14 | 59 | 236 |
| 7 | 1 | 0 / 0 / 1 / 0 | 0 | 0 | 1 | 0.7143 | 7 | 42 | 197 |
| 8 | 2 | 2 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8333 | 6 | 42 | 198 |
| 9 | 21 | 21 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8416 | 109 | 42 | 763 |
| 10 | 17 | 15 / 0 / 2 / 0 | 0 | 0 | 0 | 0.6852 | 111 | 42 | 748 |
| 11 | 15 | 12 / 0 / 3 / 0 | 1 | 0 | 0 | 0.7248 | 109 | 42 | 686 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.695 | 65 | 0.769 | 0 | 9 | 0 | 29.59 | 0 | 0.8 | - |
| c16 | creator | information | True | 0.526 | 53 | 0.679 | 0 | 1 | 0 | 2.46 | 0 | 0.629 | - |
| c00 | creator | information | True | 0.687 | 8 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.327 | - |
| fieldwire | data | information | True | 0.625 | 14 | 1.0 | 0 | 5 | 0 | 6.13 | 0 | 0.871 | - |
| tickstream | data | information | True | 0.811 | 21 | 1.0 | 0 | 3 | 0 | 4.47 | 0 | 0.481 | - |
| circuitry | maker | physical | True | 0.883 | 56 | 0.709 | 0 | 16 | 0 | 1030.18 | 0 | 1.0 | - |
| ridgeline | maker | physical | True | 0.719 | 43 | 0.81 | 0 | 14 | 0 | 656.46 | 0 | 0.72 | - |
| voltmart | maker | physical | True | 0.695 | 56 | 0.759 | 0 | 9 | 0 | 569.53 | 0 | 0.525 | - |
| summit-gear | maker | physical | True | 0.608 | 33 | 0.767 | 0 | 5 | 0 | 211.52 | 0 | 0.35 | - |
| hearth | maker | physical | True | 0.644 | 51 | 0.646 | 2 | 9 | 0 | 203.5 | 0 | 0.679 | - |
| pagehouse | maker | physical | True | 0.733 | 33 | 0.848 | 0 | 12 | 0 | 200.69 | 0 | 0.596 | - |
| loomworks | maker | physical | True | 0.663 | 24 | 0.833 | 0 | 6 | 0 | 179.24 | 0 | 0.402 | - |
| beanery | maker | physical | True | 0.907 | 41 | 0.605 | 0 | 7 | 0 | 150.36 | 0 | 0.64 | - |
| kettle-co | maker | physical | True | 0.616 | 43 | 0.3 | 3 | 3 | 0 | 77.39 | 0 | 0.148 | - |
| inkwell | maker | physical | True | 0.556 | 34 | 0.562 | 0 | 4 | 0 | 69.99 | 0 | 0.29 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.015 | 20 | 0 | 3 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.926 | 78 | 0.603 | 0 | 6 | 0 | 35.63 | 0 | 0.615 | - |
| macro-desk | media | information | True | 0.8 | 56 | 0.643 | 0 | 4 | 0 | 11.81 | 0 | 0.59 | - |
| inference-weekly | media | information | True | 0.767 | 64 | 0.726 | 0 | 2 | 0 | 7.89 | 0 | 0.42 | - |
| wok-and-whisk | media | information | True | 0.646 | 25 | 0.72 | 0 | 2 | 0 | 7.05 | 0 | 0.306 | - |
| pitchside | media | information | True | 0.91 | 41 | 0.732 | 0 | 1 | 0 | 4.78 | 0 | 0.463 | - |
| alpha-leaks | media | information | False | 0.25 | 52 | 0.654 | 1 | 0 | 0 | 0 | 0 | 0.108 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.756 | 25 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.822 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.717 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.935 | 20 | 0.9 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` single-origin beans: principal's interest in 'coffee' is 0.70; utility 0.64
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.59; utility 0.54; recommended by a friend
- `accept` headlamp: principal's interest in 'outdoor' is 0.59; utility 0.51
- `accept` [report] battery chemistry: principal's interest in 'science' is 0.62; utility 0.59
- `accept` exoplanet roundup: principal's interest in 'science' is 0.62; utility 0.57
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` economics primer: relevant, but attention for this tick is used up
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.81; utility 0.77
- `reject` exoplanet roundup: relevant, but attention for this tick is used up
- `accept` CRISPR explainer: principal's interest in 'science' is 0.84; utility 0.84; recommended by a friend
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 5 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 59%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 5 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 78%
- `produce` electronics: 8 agents interested in electronics, 8 not reached yet, 0 open intents, acceptance so far 33%
