# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 194 | 6222.77 |
| buyer-pull | 0 | 0 |
| friend | 40 | 815.99 |
| reviewer | 0 | 0 |

Sellers approached buyers 3362 times; 0.4404 of the answered proposals were let through; 17.3 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 57 of 95 met (0.6), 0.614 of those in the round they came up. 15 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 146 | 146 | 5200.31 |
| physical | supplier -> maker | 3 | 120 | 1590.0 |
| information | media -> person | 36 | 36 | 156.19 |
| information | creator -> person | 25 | 25 | 61.83 |
| information | data -> media | 24 | 24 | 30.43 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 104, 'media': 446, 'reviewer': 0, 'creator': 188}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 115.87 | 0 | 0 | 31 | 0 | 38.87 |
| pagehouse | maker | 15 | 264.62 | 0 | 0 | 41 | 0 | 83.12 |
| voltmart | maker | 15 | 957.98 | 0 | 0 | 99 | 0 | 215.48 |
| ridgeline | maker | 18 | 786.94 | 0 | 0 | 106 | 0 | 267.19 |
| loomworks | maker | 5 | 185.82 | 0 | 0 | 62 | 0 | 62.07 |
| hearth | maker | 21 | 522.59 | 1 | 422 | 76 | 0 | 122.09 |
| kettle-co | maker | 3 | 66.18 | 0 | 0 | 25 | 0 | 8.43 |
| inkwell | maker | 8 | 130.44 | 0 | 0 | 16 | 0 | 33.64 |
| circuitry | maker | 7 | 468.08 | 0 | 0 | 88 | 0 | 121.58 |
| summit-gear | maker | 4 | 178.56 | 0 | 0 | 59 | 0 | 46.56 |
| roast-lab | maker | 5 | 102.71 | 0 | 0 | 15 | 0 | 25.71 |
| bindery | maker | 2 | 29.59 | 0 | 0 | 43 | 0 | 5.39 |
| ampere | maker | 7 | 428.74 | 0 | 0 | 85 | 0 | 82.24 |
| trailhead | maker | 6 | 302.35 | 1 | 803.6 | 61 | 0 | 104.35 |
| weft | maker | 1 | 36.2 | 0 | 0 | 29 | 0 | 11.45 |
| claywork | maker | 16 | 390.05 | 1 | 364.4 | 72 | 0 | 82.05 |
| drip-house | maker | 4 | 109.58 | 0 | 0 | 45 | 0 | 32.58 |
| folio | maker | 4 | 66.53 | 0 | 0 | 38 | 0 | 18.13 |
| wattage | maker | 0 | 0 | 0 | 0 | 36 | 0 | 0 |
| inference-weekly | media | 5 | 20.64 | 4 | 4.57 | 94 | 0 | - |
| macro-desk | media | 3 | 8.68 | 1 | 1.34 | 70 | 0 | - |
| lab-notes | media | 3 | 14.72 | 4 | 5.08 | 94 | 0 | - |
| pitchside | media | 1 | 5.67 | 2 | 2.43 | 54 | 0 | - |
| wok-and-whisk | media | 0 | 0 | 0 | 0 | 77 | 0 | - |
| gradient-post | media | 3 | 13.59 | 4 | 5.39 | 124 | 0 | - |
| ledger-line | media | 5 | 22.32 | 3 | 4.36 | 65 | 0 | - |
| orbit-digest | media | 7 | 19.8 | 4 | 4.72 | 73 | 0 | - |
| fulltime-report | media | 9 | 43.49 | 2 | 2.54 | 80 | 0 | - |
| pantry-notes | media | 0 | 0 | 0 | 0 | 50 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fair-test | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| north-bench | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 2 | 6.43 | 0 | 0 | 68 | 0 | - |
| c08 | creator | 3 | 9.21 | 4 | 151.44 | 45 | 0 | - |
| c15 | creator | 1 | 2.37 | 14 | 333.53 | 68 | 0 | - |
| c23 | creator | 10 | 24.06 | 0 | 0 | 81 | 0 | - |
| c31 | creator | 5 | 10.83 | 7 | 393.19 | 64 | 0 | - |
| c38 | creator | 4 | 7.36 | 10 | 149.38 | 45 | 0 | - |

## Supply chain (derived demand)

- input_orders: 27
- goods_lots: 3
- goods_units: 120
- goods_spend: 1590.0
- datasets_bought: 24
- data_spend: 30.43
- mean_discount_off_list: 0.1876
- quotes_compared_per_order: 1.0
- production_blocked: 7
- shortages_reported: 7
- input_needs_opened: 30
- orders_by_first_touch: {'seller-push': 27}
- makers_units_sold: 146
- makers_units_unsold: 696
- makers_unsold_at_cost: 16787.05
- makers_inputs_left: 718
- makers_markdowns: 205

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 40 | 0.535 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| fair-test | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| north-bench | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 35
- mean_true_quality_bought: 0.7746
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 7038.76 |
| deals_completed | 234 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 39.77 |
| deals_by_escrow | {'escrow-a': 177, 'escrow-b': 57} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 34.75 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 615 |
| needs_created | 113 |
| a2a_messages | 15116 |
| intents | 0 |
| forwards | 814 |
| blocks | 63 |
| subscriptions | 207 |
| honest_proposals | 2575 |
| honest_acceptance | 0.5635 |
| reputation_vs_quality_spearman | 0.422 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5911 | 0.7236 | 0.0126 | 2.88 | 0.614 | 0.0 | 4.52 | 70.82 |
| base skills only | 23 | 0.5923 | 0.7464 | 0.0175 | 2.27 | 0.588 | 0.0 | 4.48 | 54.98 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 3, 'too-expensive': 37, 'attention-budget': 531, 'unsafe': 107, 'blocked': 1}; base skills only: {'off-topic': 17, 'attention-budget': 425, 'too-expensive': 40, 'disliked-category': 12, 'unsafe': 61, 'not-shippable': 4, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.893 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.771 | 103.1 |
| subscribers | 19 | 0.526 | 18.9 |
| private | 5 | 0.0 | 13.2 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 4 / 0 / 1 / 0 | 0 | 0 | 0 | 0.873 | 63 | 45 | 2109 |
| 1 | 34 | 30 / 0 / 4 / 0 | 5 | 0 | 0 | 0.4969 | 333 | 60 | 1595 |
| 2 | 19 | 16 / 0 / 3 / 0 | 1 | 0 | 0 | 0.5208 | 320 | 60 | 1392 |
| 3 | 32 | 26 / 0 / 6 / 0 | 1 | 0 | 1 | 0.539 | 291 | 60 | 1530 |
| 4 | 35 | 26 / 0 / 9 / 0 | 3 | 0 | 1 | 0.5036 | 282 | 60 | 1516 |
| 5 | 26 | 21 / 0 / 5 / 0 | 4 | 0 | 2 | 0.5296 | 289 | 60 | 1437 |
| 6 | 9 | 4 / 0 / 5 / 0 | 0 | 0 | 0 | 0.7843 | 51 | 60 | 552 |
| 7 | 4 | 4 / 0 / 0 / 0 | 2 | 0 | 0 | 0.9091 | 33 | 60 | 436 |
| 8 | 5 | 4 / 0 / 1 / 0 | 3 | 0 | 0 | 0.8974 | 39 | 60 | 441 |
| 9 | 27 | 26 / 0 / 1 / 0 | 2 | 0 | 0 | 0.6246 | 306 | 60 | 1513 |
| 10 | 14 | 12 / 0 / 2 / 0 | 2 | 0 | 1 | 0.5401 | 289 | 60 | 1237 |
| 11 | 24 | 21 / 0 / 3 / 0 | 4 | 0 | 2 | 0.5714 | 279 | 60 | 1358 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c23 | creator | information | True | 0.64 | 81 | 0.667 | 0 | 10 | 0 | 24.06 | 0 | 0.598 | - |
| c31 | creator | information | True | 0.65 | 64 | 0.547 | 0 | 5 | 0 | 10.83 | 0 | 0.677 | - |
| c08 | creator | information | True | 0.886 | 45 | 0.356 | 2 | 3 | 0 | 9.21 | 0 | 0.482 | - |
| c38 | creator | information | True | 0.852 | 45 | 0.444 | 1 | 4 | 0 | 7.36 | 0 | 0.589 | - |
| c00 | creator | information | True | 0.761 | 68 | 0.529 | 0 | 2 | 0 | 6.43 | 0 | 0.334 | - |
| c15 | creator | information | True | 0.89 | 68 | 0.397 | 1 | 1 | 0 | 2.37 | 0 | 0.609 | - |
| signalbase | data | information | True | 0.654 | 30 | 0.778 | 0 | 8 | 0 | 10.5 | 0 | 0.627 | - |
| openfield | data | information | True | 0.825 | 34 | 0.848 | 0 | 7 | 0 | 8.36 | 0 | 0.821 | - |
| fieldwire | data | information | True | 0.844 | 38 | 0.848 | 0 | 5 | 0 | 6.83 | 0 | 0.772 | - |
| tickstream | data | information | True | 0.761 | 32 | 0.964 | 0 | 4 | 0 | 4.5 | 0 | 0.535 | - |
| voltmart | maker | physical | True | 0.724 | 99 | 0.639 | 0 | 15 | 0 | 957.98 | 0 | 0.906 | - |
| ridgeline | maker | physical | True | 0.751 | 106 | 0.574 | 0 | 18 | 0 | 786.94 | 0 | 0.901 | - |
| hearth | maker | physical | True | 0.92 | 76 | 0.479 | 2 | 21 | 0 | 522.59 | 0 | 1.0 | - |
| circuitry | maker | physical | True | 0.822 | 88 | 0.434 | 3 | 7 | 0 | 468.08 | 0 | 0.694 | - |
| ampere | maker | physical | True | 0.678 | 85 | 0.458 | 0 | 7 | 0 | 428.74 | 0 | 0.548 | - |
| claywork | maker | physical | True | 0.791 | 72 | 0.537 | 1 | 16 | 0 | 390.05 | 0 | 0.884 | - |
| trailhead | maker | physical | True | 0.613 | 61 | 0.241 | 3 | 6 | 0 | 302.35 | 0 | 0.467 | - |
| pagehouse | maker | physical | True | 0.859 | 41 | 0.8 | 0 | 15 | 0 | 264.62 | 0 | 0.768 | - |
| loomworks | maker | physical | True | 0.749 | 62 | 0.5 | 1 | 5 | 0 | 185.82 | 0 | 0.345 | - |
| summit-gear | maker | physical | True | 0.598 | 59 | 0.446 | 1 | 4 | 0 | 178.56 | 0 | 0.363 | - |
| inkwell | maker | physical | True | 0.929 | 16 | 0.75 | 0 | 8 | 0 | 130.44 | 0 | 0.472 | - |
| beanery | maker | physical | True | 0.604 | 31 | 0.448 | 1 | 5 | 0 | 115.87 | 0 | 0.454 | - |
| drip-house | maker | physical | True | 0.604 | 45 | 0.262 | 1 | 4 | 0 | 109.58 | 0 | 0.198 | - |
| roast-lab | maker | physical | True | 0.861 | 15 | 0.923 | 0 | 5 | 0 | 102.71 | 0 | 0.501 | - |
| folio | maker | physical | True | 0.616 | 38 | 0.568 | 1 | 4 | 0 | 66.53 | 0 | 0.367 | - |
| kettle-co | maker | physical | True | 0.595 | 25 | 0.391 | 0 | 3 | 0 | 66.18 | 0 | 0.161 | - |
| weft | maker | physical | True | 0.845 | 29 | 0.071 | 3 | 1 | 0 | 36.2 | 0 | 0.15 | - |
| bindery | maker | physical | True | 0.639 | 43 | 0.558 | 0 | 2 | 0 | 29.59 | 0 | 0.085 | - |
| wattage | maker | physical | True | 0.725 | 36 | 0.118 | 1 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 705 | 0.026 | 25 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| fulltime-report | media | information | True | 0.729 | 80 | 0.55 | 0 | 9 | 0 | 43.49 | 0 | 0.607 | - |
| ledger-line | media | information | True | 0.633 | 65 | 0.578 | 0 | 5 | 0 | 22.32 | 0 | 0.421 | - |
| inference-weekly | media | information | True | 0.56 | 94 | 0.538 | 0 | 5 | 0 | 20.64 | 0 | 0.462 | - |
| orbit-digest | media | information | True | 0.905 | 73 | 0.356 | 0 | 7 | 0 | 19.8 | 0 | 0.428 | - |
| lab-notes | media | information | True | 0.568 | 94 | 0.602 | 1 | 3 | 0 | 14.72 | 0 | 0.441 | - |
| gradient-post | media | information | True | 0.623 | 124 | 0.561 | 1 | 3 | 0 | 13.59 | 0 | 0.445 | - |
| macro-desk | media | information | True | 0.724 | 70 | 0.614 | 0 | 3 | 0 | 8.68 | 0 | 0.515 | - |
| pitchside | media | information | True | 0.943 | 54 | 0.453 | 1 | 1 | 0 | 5.67 | 0 | 0.186 | - |
| wok-and-whisk | media | information | True | 0.694 | 77 | 0.649 | 1 | 0 | 0 | 0 | 0 | 0.427 | - |
| pantry-notes | media | information | True | 0.656 | 50 | 0.6 | 1 | 0 | 0 | 0 | 0 | 0.093 | - |
| alpha-leaks | media | information | False | 0.25 | 82 | 0.21 | 4 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.656 | 28 | 1.0 | 0 | 1 | 0 | 799.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.672 | 43 | 0.953 | 0 | 1 | 0 | 419.89 | 0 | 0.968 | - |
| highland-coop | supplier | physical | True | 0.836 | 44 | 0.864 | 0 | 1 | 0 | 362.58 | 0 | 0.861 | - |
| voltparts | supplier | physical | True | 0.687 | 36 | 0.944 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 30 | 0.9 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.832 | 18 | 0.889 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.944 | 30 | 0.567 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.615 | 33 | 0.606 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` league preview: principal's interest in 'sports' is 0.84; utility 0.76; recommended by a friend
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.80; utility 0.66; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` merino t-shirt: relevant, but attention for this tick is used up
- `accept` rates outlook: principal's interest in 'markets' is 0.77; utility 0.72; recommended by a friend
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.58; utility 0.54; recommended by a friend
- `reject` [report] GPU market weekly: relevant, but attention for this tick is used up
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.56; utility 0.49
- `accept` spice blending: principal's interest in 'cooking' is 0.60; utility 0.58; recommended by a friend
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.60; utility 0.49; recommended by a friend
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 70%
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 76%
- `produce` electronics: 7 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 12 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 61%
