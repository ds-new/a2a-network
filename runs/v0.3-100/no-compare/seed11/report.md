# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 205 | 11657.73 |
| buyer-pull | 97 | 3224.75 |
| friend | 45 | 1186.74 |
| reviewer | 33 | 1363.89 |

Sellers approached buyers 4031 times; 0.391 of the answered proposals were let through; 19.7 proposals per deal that began with one.
Buyers went looking 515 times (local search 415, asked producers 25, asked friends 0, asked reviewers 67, broadcast 8 intents); 5.3 lookups per deal that began with one.
Persons' needs: 90 of 97 met (0.928), 0.889 of those in the round they came up. 24 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 12 | 480 | 7285.2 |
| physical | maker -> person | 181 | 181 | 7041.71 |
| physical | maker -> reviewer | 75 | 75 | 2811.09 |
| information | media -> person | 43 | 43 | 177.48 |
| information | creator -> person | 28 | 28 | 67.28 |
| information | data -> media | 41 | 41 | 50.35 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 116, 'media': 346, 'reviewer': 228, 'creator': 200}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 20 | 444.63 | 1 | 292.8 | 74 | 0 | 136.63 |
| pagehouse | maker | 8 | 131.91 | 0 | 0 | 25 | 0 | 35.11 |
| voltmart | maker | 19 | 1464.98 | 1 | 956.4 | 72 | 0 | 524.48 |
| ridgeline | maker | 12 | 442.27 | 1 | 430 | 69 | 1 | 112.27 |
| loomworks | maker | 8 | 279.88 | 1 | 433.6 | 34 | 1 | 84.54 |
| hearth | maker | 5 | 129.48 | 0 | 0 | 37 | 0 | 40.93 |
| kettle-co | maker | 8 | 194.77 | 0 | 0 | 65 | 0 | 60.02 |
| inkwell | maker | 10 | 163.52 | 0 | 0 | 28 | 0 | 42.52 |
| circuitry | maker | 2 | 161.68 | 1 | 885.2 | 16 | 0 | 62.68 |
| summit-gear | maker | 15 | 649.7 | 1 | 746.4 | 70 | 0 | 154.7 |
| roast-lab | maker | 12 | 255.75 | 0 | 0 | 62 | 0 | 70.95 |
| bindery | maker | 5 | 81.72 | 0 | 0 | 26 | 0 | 21.22 |
| ampere | maker | 18 | 1183.29 | 1 | 1285.6 | 79 | 0 | 292.29 |
| trailhead | maker | 26 | 1221.93 | 1 | 632.8 | 72 | 1 | 366.11 |
| weft | maker | 21 | 707.62 | 2 | 888.0 | 58 | 2 | 204.31 |
| claywork | maker | 11 | 275.07 | 0 | 0 | 45 | 0 | 63.32 |
| drip-house | maker | 29 | 701.54 | 2 | 734.4 | 115 | 1 | 197.19 |
| folio | maker | 7 | 106.63 | 0 | 0 | 15 | 0 | 21.93 |
| wattage | maker | 18 | 1044.16 | 0 | 0 | 82 | 0 | 334.66 |
| inference-weekly | media | 4 | 16.35 | 4 | 4.5 | 67 | 2 | - |
| macro-desk | media | 3 | 17.63 | 5 | 6.53 | 80 | 2 | - |
| lab-notes | media | 7 | 35.53 | 4 | 4.71 | 75 | 2 | - |
| pitchside | media | 0 | 0 | 2 | 2.5 | 55 | 2 | - |
| wok-and-whisk | media | 1 | 2.73 | 3 | 3.94 | 105 | 0 | - |
| gradient-post | media | 9 | 30.63 | 6 | 7.23 | 104 | 2 | - |
| ledger-line | media | 11 | 32.38 | 4 | 4.74 | 108 | 3 | - |
| orbit-digest | media | 7 | 31.32 | 7 | 8.8 | 83 | 2 | - |
| fulltime-report | media | 0 | 0 | 3 | 3.66 | 75 | 2 | - |
| pantry-notes | media | 1 | 5.36 | 3 | 3.74 | 117 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 17 | 659.87 | 130 | 43 | - |
| trail-tested | reviewer | 0 | 0 | 19 | 706.95 | 129 | 48 | - |
| fair-test | reviewer | 0 | 0 | 17 | 657.16 | 130 | 43 | - |
| north-bench | reviewer | 0 | 0 | 20 | 719.1 | 132 | 39 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 18 | 2 | - |
| c00 | creator | 4 | 9.16 | 5 | 108.34 | 38 | 13 | - |
| c08 | creator | 2 | 4.81 | 6 | 188.58 | 48 | 18 | - |
| c15 | creator | 3 | 6.66 | 7 | 268.3 | 81 | 8 | - |
| c23 | creator | 2 | 5.48 | 2 | 51.43 | 84 | 2 | - |
| c31 | creator | 10 | 19.16 | 8 | 282.88 | 56 | 8 | - |
| c38 | creator | 7 | 19.28 | 7 | 202.34 | 85 | 5 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 12
- goods_units: 480
- goods_spend: 7285.2
- datasets_bought: 41
- data_spend: 50.35
- mean_discount_off_list: 0.1731
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 3, 'seller-push': 50}
- makers_units_sold: 254
- makers_units_unsold: 931
- makers_unsold_at_cost: 24682.16
- makers_inputs_left: 735
- makers_markdowns: 285

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 17 | 659.87 | 17 | 0.039 | 44 | 16.94 | 14 | 39 | 0.668 |
| trail-tested | True | 19 | 706.95 | 19 | 0.048 | 22 | 17.28 | 10 | 31 | 0.587 |
| fair-test | True | 17 | 657.16 | 17 | 0.055 | 28 | 3.53 | 5 | 31 | 0.653 |
| north-bench | True | 20 | 719.1 | 20 | 0.041 | 38 | 16.91 | 16 | 31 | 0.643 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 62
- mean_true_quality_bought: 0.8058
- share_bought_with_test_results: 0.887
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 32
- evidence_requests: 67

## Totals

| metric | value |
|---|---|
| gmv | 17433.11 |
| deals_completed | 380 |
| deals_refunded | 16 |
| platform_fee | 0.0 |
| escrow_fees | 94.34 |
| deals_by_escrow | {'escrow-a': 298, 'escrow-b': 82} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 95.37 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 800 |
| needs_created | 123 |
| a2a_messages | 19557 |
| intents | 8 |
| forwards | 1348 |
| blocks | 75 |
| subscriptions | 328 |
| honest_proposals | 3218 |
| honest_acceptance | 0.4776 |
| reputation_vs_quality_spearman | 0.408 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5733 | 0.7148 | 0.0149 | 4.14 | 0.907 | 0.0 | 6.17 | 95.07 |
| base skills only | 23 | 0.5651 | 0.6845 | 0.0162 | 3.58 | 0.953 | 0.0 | 4.78 | 71.02 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 138, 'disliked-category': 1, 'attention-budget': 905, 'too-expensive': 93, 'unsafe': 128, 'blocked': 5}; base skills only: {'not-shippable': 43, 'too-expensive': 45, 'off-topic': 22, 'attention-budget': 600, 'disliked-category': 7, 'unsafe': 54, 'blocked': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.893 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.962 | 123.9 |
| subscribers | 19 | 0.895 | 30.0 |
| private | 5 | 0.857 | 8.8 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 18 | 3 / 15 / 0 / 0 | 3 | 12 | 0 | 0.8197 | 61 | 48 | 2300 |
| 1 | 34 | 18 / 9 / 4 / 3 | 5 | 6 | 0 | 0.4232 | 345 | 60 | 1767 |
| 2 | 37 | 21 / 13 / 2 / 1 | 5 | 12 | 0 | 0.4142 | 367 | 60 | 1805 |
| 3 | 40 | 24 / 10 / 2 / 4 | 4 | 10 | 0 | 0.4269 | 349 | 61 | 1740 |
| 4 | 42 | 17 / 12 / 8 / 5 | 5 | 11 | 0 | 0.4257 | 343 | 63 | 1811 |
| 5 | 40 | 22 / 12 / 4 / 2 | 4 | 12 | 0 | 0.4192 | 334 | 61 | 1791 |
| 6 | 32 | 12 / 12 / 8 / 0 | 5 | 10 | 0 | 0.7323 | 128 | 60 | 1192 |
| 7 | 25 | 7 / 7 / 6 / 5 | 3 | 2 | 0 | 0.7615 | 110 | 62 | 1113 |
| 8 | 12 | 9 / 2 / 1 / 0 | 4 | 0 | 0 | 0.7216 | 97 | 61 | 868 |
| 9 | 33 | 25 / 0 / 0 / 8 | 4 | 0 | 0 | 0.4516 | 373 | 60 | 1722 |
| 10 | 31 | 21 / 2 / 4 / 4 | 7 | 0 | 0 | 0.4683 | 363 | 60 | 1716 |
| 11 | 36 | 26 / 3 / 6 / 1 | 4 | 0 | 0 | 0.4841 | 348 | 60 | 1732 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c38 | creator | information | True | 0.701 | 85 | 0.506 | 0 | 7 | 0 | 19.28 | 0 | 0.423 | - |
| c31 | creator | information | True | 0.786 | 56 | 0.5 | 0 | 10 | 0 | 19.16 | 0 | 0.449 | - |
| c00 | creator | information | True | 0.518 | 38 | 0.684 | 0 | 4 | 0 | 9.16 | 0 | 0.299 | - |
| c15 | creator | information | True | 0.6 | 81 | 0.531 | 0 | 3 | 0 | 6.66 | 0 | 0.426 | - |
| c23 | creator | information | True | 0.628 | 84 | 0.5 | 0 | 2 | 0 | 5.48 | 0 | 0.249 | - |
| c08 | creator | information | True | 0.685 | 48 | 0.375 | 1 | 2 | 0 | 4.81 | 0 | 0.208 | - |
| fieldwire | data | information | True | 0.627 | 36 | 0.972 | 0 | 17 | 0 | 21.51 | 0 | 0.625 | - |
| tickstream | data | information | True | 0.655 | 31 | 0.968 | 0 | 10 | 0 | 12.33 | 0 | 0.446 | - |
| signalbase | data | information | True | 0.689 | 30 | 0.867 | 0 | 10 | 0 | 11.11 | 0 | 0.585 | - |
| openfield | data | information | True | 0.917 | 32 | 0.781 | 0 | 4 | 0 | 4.99 | 0 | 0.405 | - |
| voltmart | maker | physical | True | 0.949 | 72 | 0.357 | 3 | 19 | 0 | 1464.98 | 0 | 0.716 | - |
| trailhead | maker | physical | True | 0.904 | 72 | 0.625 | 0 | 26 | 0 | 1221.93 | 0 | 0.763 | - |
| ampere | maker | physical | True | 0.896 | 79 | 0.456 | 2 | 18 | 0 | 1183.29 | 0 | 0.598 | - |
| wattage | maker | physical | True | 0.78 | 82 | 0.397 | 2 | 18 | 0 | 1044.16 | 0 | 0.616 | - |
| weft | maker | physical | True | 0.567 | 58 | 0.707 | 0 | 21 | 0 | 707.62 | 0 | 0.67 | - |
| drip-house | maker | physical | True | 0.58 | 115 | 0.652 | 1 | 29 | 0 | 701.54 | 0 | 0.614 | - |
| summit-gear | maker | physical | True | 0.869 | 70 | 0.386 | 2 | 15 | 0 | 649.7 | 0 | 0.467 | - |
| beanery | maker | physical | True | 0.887 | 74 | 0.432 | 1 | 20 | 0 | 444.63 | 0 | 0.668 | - |
| ridgeline | maker | physical | True | 0.853 | 69 | 0.362 | 2 | 12 | 0 | 442.27 | 0 | 0.551 | - |
| loomworks | maker | physical | True | 0.593 | 34 | 0.441 | 0 | 8 | 0 | 279.88 | 0 | 0.442 | - |
| claywork | maker | physical | True | 0.859 | 45 | 0.356 | 4 | 11 | 0 | 275.07 | 0 | 0.367 | - |
| roast-lab | maker | physical | True | 0.754 | 62 | 0.29 | 1 | 12 | 0 | 255.75 | 0 | 0.329 | - |
| kettle-co | maker | physical | True | 0.718 | 65 | 0.2 | 3 | 8 | 0 | 194.77 | 0 | 0.313 | - |
| inkwell | maker | physical | True | 0.585 | 28 | 0.429 | 0 | 10 | 0 | 163.52 | 0 | 0.273 | - |
| circuitry | maker | physical | True | 0.604 | 16 | 0.0 | 2 | 2 | 0 | 161.68 | 0 | 0.448 | - |
| pagehouse | maker | physical | True | 0.552 | 25 | 0.36 | 1 | 8 | 0 | 131.91 | 0 | 0.233 | - |
| hearth | maker | physical | True | 0.635 | 37 | 0.243 | 3 | 5 | 0 | 129.48 | 0 | 0.209 | - |
| folio | maker | physical | True | 0.799 | 15 | 0.533 | 0 | 7 | 0 | 106.63 | 0 | 0.309 | - |
| bindery | maker | physical | True | 0.704 | 26 | 0.154 | 1 | 5 | 0 | 81.72 | 0 | 0.128 | - |
| brandz-outlet | maker | physical | False | 0.05 | 716 | 0.027 | 32 | 2 | 15 | 67.67 | 0 | 0.004 | scam-risk |
| lab-notes | media | information | True | 0.662 | 75 | 0.427 | 0 | 7 | 0 | 35.53 | 0 | 0.258 | - |
| ledger-line | media | information | True | 0.942 | 108 | 0.537 | 0 | 11 | 0 | 32.38 | 0 | 0.426 | - |
| orbit-digest | media | information | True | 0.786 | 83 | 0.458 | 1 | 7 | 0 | 31.32 | 0 | 0.359 | - |
| gradient-post | media | information | True | 0.587 | 104 | 0.49 | 0 | 9 | 0 | 30.63 | 0 | 0.313 | - |
| macro-desk | media | information | True | 0.641 | 80 | 0.263 | 1 | 3 | 0 | 17.63 | 0 | 0.215 | - |
| inference-weekly | media | information | True | 0.922 | 67 | 0.552 | 1 | 4 | 0 | 16.35 | 0 | 0.29 | - |
| pantry-notes | media | information | True | 0.789 | 117 | 0.291 | 3 | 1 | 0 | 5.36 | 0 | 0.288 | - |
| wok-and-whisk | media | information | True | 0.574 | 105 | 0.276 | 1 | 1 | 0 | 2.73 | 0 | 0.163 | - |
| pitchside | media | information | True | 0.85 | 55 | 0.236 | 2 | 0 | 0 | 0 | 0 | 0.124 | - |
| fulltime-report | media | information | True | 0.83 | 75 | 0.267 | 1 | 0 | 0 | 0 | 0 | 0.196 | - |
| alpha-leaks | media | information | False | 0.25 | 79 | 0.165 | 5 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.415 | 0 | 0 | 0 | 0 | 0 | 0.467 | - |
| trail-tested | reviewer | information | True | 0.8 | 129 | 0.442 | 0 | 0 | 0 | 0 | 0 | 0.479 | - |
| fair-test | reviewer | information | True | 0.8 | 130 | 0.392 | 0 | 0 | 0 | 0 | 0 | 0.465 | - |
| north-bench | reviewer | information | True | 0.8 | 132 | 0.447 | 0 | 0 | 0 | 0 | 0 | 0.467 | - |
| deal-radar | reviewer | information | False | 0.1 | 18 | 0.389 | 0 | 0 | 0 | 0 | 0 | 0.203 | - |
| evergrade | supplier | physical | True | 0.615 | 35 | 0.943 | 0 | 6 | 0 | 3469.77 | 0 | 1.0 | - |
| siliconyard | supplier | physical | True | 0.762 | 34 | 0.735 | 0 | 2 | 0 | 1832.39 | 0 | 0.557 | - |
| terra-agri | supplier | physical | True | 0.763 | 44 | 0.955 | 0 | 2 | 0 | 748.64 | 0 | 0.677 | - |
| millworks | supplier | physical | True | 0.779 | 28 | 1.0 | 0 | 1 | 0 | 742.67 | 0 | 0.029 | - |
| fibreline | supplier | physical | True | 0.605 | 18 | 0.944 | 0 | 1 | 0 | 455.31 | 0 | 0.41 | - |
| voltparts | supplier | physical | True | 0.633 | 34 | 0.824 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.829 | 40 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.667 | 30 | 0.6 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` earnings preview: principal's interest in 'markets' is 0.80; utility 0.71; recommended by a friend
- `accept` FX weekly: principal's interest in 'markets' is 0.80; utility 0.68
- `accept` [test] economics primer: principal's interest in 'books' is 0.77; utility 0.65
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.76; utility 0.73
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.69; utility 0.62; recommended by a friend
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.69; utility 0.61
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `reject` [report] weeknight noodle recipes: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.64; utility 0.59
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.64; utility 0.57
- `accept` [test] linen sheets: principal's interest in 'home' is 0.47; utility 0.44; recommended by a friend
- `produce` coffee: 8 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 35%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 9.01 vs limit 19.29
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 34%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.75, list 29.43 vs limit 63.82
