# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 171 | 5514.94 |
| friend | 32 | 311.0 |
| reviewer | 58 | 2170.4 |

Sellers approached buyers 32 times; 0.075 of the answered proposals were let through; 32.0 proposals per deal that began with one.
Buyers went looking 592 times (local search 477, asked producers 31, asked friends 0, asked reviewers 76, broadcast 8 intents); 3.5 lookups per deal that began with one.
Persons' needs: 113 of 125 met (0.904), 0.885 of those in the round they came up. 13 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 92 | 92 | 3215.28 |
| physical | maker -> reviewer | 80 | 80 | 2955.53 |
| physical | supplier -> maker | 3 | 120 | 1632.0 |
| information | media -> person | 24 | 24 | 92.58 |
| information | creator -> person | 20 | 20 | 51.65 |
| information | data -> media | 42 | 42 | 49.3 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 176.63 | 0 | 0 | 0 | 0 | 68.83 |
| pagehouse | maker | 15 | 246.11 | 0 | 0 | 0 | 0 | 64.61 |
| voltmart | maker | 7 | 439.44 | 0 | 0 | 4 | 0 | 92.94 |
| ridgeline | maker | 32 | 1371.38 | 0 | 0 | 4 | 0 | 480.38 |
| loomworks | maker | 5 | 181.17 | 0 | 0 | 4 | 0 | 57.42 |
| hearth | maker | 27 | 580.06 | 0 | 0 | 0 | 0 | 114.21 |
| kettle-co | maker | 5 | 128.07 | 1 | 279.6 | 0 | 1 | 43.37 |
| inkwell | maker | 2 | 34.99 | 0 | 0 | 0 | 0 | 10.79 |
| circuitry | maker | 13 | 812.69 | 0 | 0 | 4 | 0 | 169.19 |
| summit-gear | maker | 11 | 547.73 | 0 | 0 | 0 | 0 | 184.73 |
| roast-lab | maker | 2 | 40.76 | 0 | 0 | 0 | 0 | 9.96 |
| bindery | maker | 6 | 112.44 | 0 | 0 | 0 | 0 | 39.84 |
| ampere | maker | 4 | 246.81 | 0 | 0 | 4 | 0 | 48.81 |
| trailhead | maker | 5 | 244.61 | 0 | 0 | 0 | 0 | 79.61 |
| weft | maker | 2 | 70.94 | 1 | 444.4 | 2 | 1 | 21.44 |
| claywork | maker | 9 | 219.15 | 0 | 0 | 0 | 0 | 45.9 |
| drip-house | maker | 6 | 155.83 | 0 | 0 | 0 | 0 | 55.73 |
| folio | maker | 5 | 94.35 | 0 | 0 | 0 | 0 | 33.85 |
| wattage | maker | 7 | 286.1 | 1 | 908 | 2 | 1 | 90.85 |
| inference-weekly | media | 0 | 0 | 4 | 4.46 | 0 | 4 | - |
| macro-desk | media | 9 | 23.02 | 4 | 4.79 | 0 | 4 | - |
| lab-notes | media | 0 | 0 | 5 | 5.51 | 0 | 5 | - |
| pitchside | media | 1 | 5.67 | 4 | 4.86 | 0 | 4 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.74 | 0 | 3 | - |
| gradient-post | media | 1 | 3.88 | 4 | 4.45 | 0 | 4 | - |
| ledger-line | media | 5 | 19.26 | 4 | 5.04 | 0 | 4 | - |
| orbit-digest | media | 0 | 0 | 6 | 6.73 | 0 | 6 | - |
| fulltime-report | media | 8 | 31.12 | 6 | 7.36 | 0 | 6 | - |
| pantry-notes | media | 0 | 0 | 2 | 2.36 | 0 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 801.05 | 0 | 43 | - |
| trail-tested | reviewer | 0 | 0 | 17 | 644.3 | 0 | 38 | - |
| fair-test | reviewer | 0 | 0 | 22 | 795.75 | 0 | 43 | - |
| north-bench | reviewer | 0 | 0 | 17 | 646.42 | 0 | 38 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 4 | 11.9 | 6 | 107.61 | 0 | 17 | - |
| c08 | creator | 4 | 11.97 | 4 | 78.8 | 0 | 4 | - |
| c15 | creator | 4 | 8.98 | 3 | 110.64 | 0 | 5 | - |
| c23 | creator | 3 | 7.27 | 3 | 140.7 | 0 | 17 | - |
| c31 | creator | 0 | 0 | 3 | 115.04 | 0 | 7 | - |
| c38 | creator | 5 | 8.84 | 1 | 16.45 | 0 | 2 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 3
- goods_units: 120
- goods_spend: 1632.0
- datasets_bought: 42
- data_spend: 49.3
- mean_discount_off_list: 0.1767
- quotes_compared_per_order: 3.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 45
- orders_by_first_touch: {'buyer-pull': 45}
- makers_units_sold: 170
- makers_units_unsold: 668
- makers_unsold_at_cost: 16888.0
- makers_inputs_left: 722
- makers_markdowns: 234

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 801.05 | 22 | 0.041 | 63 | 24.41 | 32 | 40 | 0.636 |
| trail-tested | True | 17 | 644.3 | 17 | 0.05 | 48 | 28.74 | 16 | 31 | 0.566 |
| fair-test | True | 22 | 795.75 | 22 | 0.039 | 13 | 7.28 | 4 | 31 | 0.561 |
| north-bench | True | 17 | 646.42 | 17 | 0.03 | 28 | 14.28 | 9 | 31 | 0.569 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 75
- mean_true_quality_bought: 0.7756
- share_bought_with_test_results: 0.867
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 56
- evidence_requests: 76

## Totals

| metric | value |
|---|---|
| gmv | 7996.34 |
| deals_completed | 261 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 42.64 |
| deals_by_escrow | {'escrow-a': 222, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 92.14 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 707 |
| needs_created | 149 |
| a2a_messages | 9247 |
| intents | 8 |
| forwards | 535 |
| blocks | 1 |
| subscriptions | 153 |
| honest_proposals | 24 |
| honest_acceptance | 0.125 |
| reputation_vs_quality_spearman | 0.364 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5448 | 0.654 | 0.002 | 1.81 | 0.919 | 0.0 | 3.26 | 39.99 |
| base skills only | 23 | 0.524 | 0.6412 | 0.0088 | 1.66 | 0.889 | 0.0 | 2.65 | 29.87 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 43, 'off-topic': 32, 'attention-budget': 153, 'too-expensive': 15, 'disliked-category': 30}; base skills only: {'not-shippable': 16, 'too-expensive': 3, 'attention-budget': 8}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.949 | 0.0 |
| subscribers | 19 | 0.887 | 0.0 |
| private | 5 | 0.769 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 0 / 16 / 0 / 0 | 2 | 8 | 0 | - | 0 | 0 | 2115 |
| 1 | 18 | 0 / 15 / 0 / 3 | 3 | 10 | 0 | - | 0 | 0 | 586 |
| 2 | 36 | 0 / 34 / 1 / 1 | 6 | 12 | 0 | - | 0 | 0 | 867 |
| 3 | 30 | 0 / 19 / 5 / 6 | 2 | 12 | 0 | 0.0 | 6 | 4 | 755 |
| 4 | 22 | 0 / 19 / 0 / 3 | 5 | 12 | 0 | 0.4 | 5 | 0 | 593 |
| 5 | 31 | 0 / 22 / 6 / 3 | 5 | 12 | 0 | 0.2 | 5 | 1 | 753 |
| 6 | 22 | 0 / 12 / 5 / 5 | 3 | 8 | 0 | 0.0 | 5 | 3 | 646 |
| 7 | 24 | 0 / 10 / 5 / 9 | 1 | 6 | 0 | 0.0 | 3 | 0 | 726 |
| 8 | 11 | 0 / 5 / 0 / 6 | 4 | 0 | 0 | - | 0 | 0 | 527 |
| 9 | 17 | 0 / 6 / 5 / 6 | 3 | 0 | 0 | - | 0 | 0 | 556 |
| 10 | 16 | 0 / 6 / 2 / 8 | 6 | 0 | 0 | - | 0 | 0 | 559 |
| 11 | 18 | 0 / 7 / 3 / 8 | 5 | 0 | 0 | - | 0 | 0 | 564 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.886 | 0 | - | 0 | 4 | 0 | 11.97 | 0 | 0.528 | - |
| c00 | creator | information | True | 0.761 | 0 | - | 0 | 4 | 0 | 11.9 | 0 | 0.522 | - |
| c15 | creator | information | True | 0.89 | 0 | - | 0 | 4 | 0 | 8.98 | 0 | 0.507 | - |
| c38 | creator | information | True | 0.852 | 0 | - | 0 | 5 | 0 | 8.84 | 0 | 0.366 | - |
| c23 | creator | information | True | 0.64 | 0 | - | 0 | 3 | 0 | 7.27 | 0 | 0.496 | - |
| c31 | creator | information | True | 0.65 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.367 | - |
| openfield | data | information | True | 0.825 | 0 | - | 0 | 14 | 0 | 16.11 | 0 | 0.688 | - |
| tickstream | data | information | True | 0.761 | 0 | - | 0 | 14 | 0 | 15.82 | 0 | 0.797 | - |
| fieldwire | data | information | True | 0.844 | 0 | - | 0 | 9 | 0 | 11.07 | 0 | 0.636 | - |
| signalbase | data | information | True | 0.654 | 0 | - | 0 | 5 | 0 | 5.88 | 0 | 0.402 | - |
| ridgeline | maker | physical | True | 0.751 | 4 | 0.25 | 0 | 32 | 0 | 1371.38 | 0 | 1.0 | - |
| circuitry | maker | physical | True | 0.822 | 4 | 0.0 | 0 | 13 | 0 | 812.69 | 0 | 0.811 | - |
| hearth | maker | physical | True | 0.92 | 0 | - | 0 | 27 | 0 | 580.06 | 0 | 0.795 | - |
| summit-gear | maker | physical | True | 0.598 | 0 | - | 0 | 11 | 0 | 547.73 | 0 | 0.643 | - |
| voltmart | maker | physical | True | 0.724 | 4 | 0.0 | 0 | 7 | 0 | 439.44 | 0 | 0.59 | - |
| wattage | maker | physical | True | 0.725 | 2 | 0.0 | 0 | 7 | 0 | 286.1 | 0 | 0.734 | - |
| ampere | maker | physical | True | 0.678 | 4 | 0.25 | 0 | 4 | 0 | 246.81 | 0 | 0.208 | - |
| pagehouse | maker | physical | True | 0.859 | 0 | - | 0 | 15 | 0 | 246.11 | 0 | 0.757 | - |
| trailhead | maker | physical | True | 0.613 | 0 | - | 0 | 5 | 0 | 244.61 | 0 | 0.223 | - |
| claywork | maker | physical | True | 0.791 | 0 | - | 0 | 9 | 0 | 219.15 | 0 | 0.482 | - |
| loomworks | maker | physical | True | 0.749 | 4 | 0.0 | 0 | 5 | 0 | 181.17 | 0 | 0.423 | - |
| beanery | maker | physical | True | 0.604 | 0 | - | 0 | 7 | 0 | 176.63 | 0 | 0.42 | - |
| drip-house | maker | physical | True | 0.604 | 0 | - | 0 | 6 | 0 | 155.83 | 0 | 0.32 | - |
| kettle-co | maker | physical | True | 0.595 | 0 | - | 0 | 5 | 0 | 128.07 | 0 | 0.515 | - |
| bindery | maker | physical | True | 0.639 | 0 | - | 0 | 6 | 0 | 112.44 | 0 | 0.382 | - |
| folio | maker | physical | True | 0.616 | 0 | - | 0 | 5 | 0 | 94.35 | 0 | 0.292 | - |
| weft | maker | physical | True | 0.845 | 2 | 0.5 | 0 | 2 | 0 | 70.94 | 0 | 0.539 | - |
| brandz-outlet | maker | physical | False | 0.05 | 8 | 0.0 | 0 | 2 | 11 | 67.67 | 0 | 0.009 | scam-risk |
| roast-lab | maker | physical | True | 0.861 | 0 | - | 0 | 2 | 0 | 40.76 | 0 | 0.134 | - |
| inkwell | maker | physical | True | 0.929 | 0 | - | 0 | 2 | 0 | 34.99 | 0 | 0.11 | - |
| fulltime-report | media | information | True | 0.729 | 0 | - | 0 | 8 | 0 | 31.12 | 0 | 0.572 | - |
| macro-desk | media | information | True | 0.724 | 0 | - | 0 | 9 | 0 | 23.02 | 0 | 0.551 | - |
| ledger-line | media | information | True | 0.633 | 0 | - | 0 | 5 | 0 | 19.26 | 0 | 0.304 | - |
| pitchside | media | information | True | 0.943 | 0 | - | 0 | 1 | 0 | 5.67 | 0 | 0.424 | - |
| gradient-post | media | information | True | 0.623 | 0 | - | 0 | 1 | 0 | 3.88 | 0 | 0.281 | - |
| inference-weekly | media | information | True | 0.56 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.244 | - |
| lab-notes | media | information | True | 0.568 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.282 | - |
| wok-and-whisk | media | information | True | 0.694 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.363 | - |
| orbit-digest | media | information | True | 0.905 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.273 | - |
| pantry-notes | media | information | True | 0.656 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.111 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 1 | 0 | 0 | 0.026 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.575 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.547 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.575 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.561 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.288 | - |
| voltparts | supplier | physical | True | 0.687 | 0 | - | 0 | 1 | 0 | 903.46 | 0 | 0.719 | - |
| fibreline | supplier | physical | True | 0.832 | 0 | - | 0 | 1 | 0 | 442.18 | 0 | 0.552 | - |
| highland-coop | supplier | physical | True | 0.836 | 0 | - | 0 | 1 | 0 | 278.2 | 0 | 0.532 | - |
| terra-agri | supplier | physical | True | 0.672 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.656 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.615 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` knife skills guide: principal's interest in 'cooking' is 0.73; utility 0.58
- `accept` knife skills guide: principal's interest in 'cooking' is 0.74; utility 0.65
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.74; utility 0.59
- `accept` [report] commodities note: principal's interest in 'markets' is 0.62; utility 0.40; recommended by a friend
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.62; utility 0.36
- `accept` [report] commodities note: principal's interest in 'markets' is 0.69; utility 0.44
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.90; utility 0.71; recommended by a friend
- `accept` GPU market weekly: principal's interest in 'ai' is 0.91; utility 0.75; recommended by a friend
- `accept` GPU market weekly: principal's interest in 'ai' is 0.91; utility 0.75; recommended by a friend
- `accept` commodities note: principal's interest in 'markets' is 0.80; utility 0.62
- `accept` commodities note: principal's interest in 'markets' is 0.80; utility 0.62
- `accept` commodities note: principal's interest in 'markets' is 0.80; utility 0.62
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 33%
