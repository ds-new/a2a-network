# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 220 | 10850.83 |
| buyer-pull | 161 | 5567.05 |
| friend | 41 | 847.86 |
| reviewer | 0 | 0 |

Sellers approached buyers 4151 times; 0.3941 of the answered proposals were let through; 18.9 proposals per deal that began with one.
Buyers went looking 477 times (local search 444, asked producers 25, asked friends 0, asked reviewers 0, broadcast 8 intents); 3.0 lookups per deal that began with one.
Persons' needs: 130 of 136 met (0.956), 0.846 of those in the round they came up. 26 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 205 | 205 | 7412.1 |
| physical | supplier -> maker | 10 | 400 | 6536.8 |
| physical | maker -> reviewer | 79 | 79 | 2952.15 |
| information | media -> person | 55 | 55 | 227.9 |
| information | creator -> person | 34 | 34 | 87.28 |
| information | data -> media | 39 | 39 | 49.51 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 105, 'media': 444, 'reviewer': 193, 'creator': 181}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 14 | 343.88 | 1 | 282.4 | 39 | 1 | 128.28 |
| pagehouse | maker | 20 | 326.46 | 1 | 222.8 | 54 | 1 | 84.46 |
| voltmart | maker | 15 | 1004.52 | 1 | 1078.4 | 115 | 0 | 262.02 |
| ridgeline | maker | 25 | 1118.92 | 0 | 0 | 115 | 0 | 401.17 |
| loomworks | maker | 15 | 544.84 | 0 | 0 | 67 | 0 | 173.59 |
| hearth | maker | 29 | 722.53 | 1 | 364.4 | 79 | 0 | 187.38 |
| kettle-co | maker | 8 | 192.96 | 0 | 0 | 28 | 0 | 46.66 |
| inkwell | maker | 5 | 81.57 | 0 | 0 | 16 | 0 | 21.07 |
| circuitry | maker | 23 | 1534.93 | 1 | 1011.6 | 106 | 0 | 398.14 |
| summit-gear | maker | 20 | 981.3 | 1 | 716.8 | 73 | 0 | 321.3 |
| roast-lab | maker | 9 | 183.99 | 0 | 0 | 21 | 0 | 45.39 |
| bindery | maker | 8 | 130.56 | 0 | 0 | 42 | 0 | 33.76 |
| ampere | maker | 11 | 710.81 | 1 | 958 | 102 | 1 | 166.31 |
| trailhead | maker | 7 | 360.62 | 0 | 0 | 72 | 0 | 129.62 |
| weft | maker | 5 | 182.67 | 1 | 452 | 32 | 1 | 58.92 |
| claywork | maker | 23 | 614.99 | 1 | 345.2 | 77 | 1 | 175.98 |
| drip-house | maker | 17 | 373.19 | 0 | 0 | 51 | 0 | 99.84 |
| folio | maker | 11 | 181.56 | 0 | 0 | 38 | 0 | 48.46 |
| wattage | maker | 17 | 620.55 | 1 | 1105.2 | 68 | 0 | 172.3 |
| inference-weekly | media | 6 | 26.54 | 6 | 6.61 | 99 | 4 | - |
| macro-desk | media | 6 | 16.49 | 4 | 5.11 | 65 | 4 | - |
| lab-notes | media | 5 | 24.89 | 4 | 4.73 | 119 | 1 | - |
| pitchside | media | 1 | 5.67 | 3 | 3.96 | 63 | 1 | - |
| wok-and-whisk | media | 1 | 5.59 | 1 | 1.27 | 84 | 1 | - |
| gradient-post | media | 12 | 49.92 | 6 | 7.88 | 130 | 3 | - |
| ledger-line | media | 4 | 18.18 | 2 | 2.43 | 70 | 2 | - |
| orbit-digest | media | 12 | 31.82 | 6 | 8.24 | 75 | 2 | - |
| fulltime-report | media | 4 | 19.52 | 2 | 2.71 | 71 | 0 | - |
| pantry-notes | media | 4 | 20.26 | 5 | 6.57 | 63 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 805.97 | 122 | 42 | - |
| trail-tested | reviewer | 0 | 0 | 17 | 640.94 | 129 | 37 | - |
| fair-test | reviewer | 0 | 0 | 22 | 808.54 | 126 | 41 | - |
| north-bench | reviewer | 0 | 0 | 16 | 628.69 | 123 | 41 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 21 | 2 | - |
| c00 | creator | 2 | 7.19 | 5 | 88.78 | 71 | 10 | - |
| c08 | creator | 11 | 32.53 | 8 | 258.93 | 67 | 11 | - |
| c15 | creator | 6 | 14.21 | 8 | 204.39 | 69 | 5 | - |
| c23 | creator | 1 | 2.51 | 3 | 97.87 | 80 | 8 | - |
| c31 | creator | 8 | 17.46 | 6 | 269.73 | 61 | 6 | - |
| c38 | creator | 6 | 11.04 | 6 | 110.02 | 61 | 5 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 10
- goods_units: 400
- goods_spend: 6536.8
- datasets_bought: 39
- data_spend: 49.51
- mean_discount_off_list: 0.1853
- quotes_compared_per_order: 2.2
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 2, 'seller-push': 47}
- makers_units_sold: 282
- makers_units_unsold: 789
- makers_unsold_at_cost: 21088.82
- makers_inputs_left: 769
- makers_markdowns: 216

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 805.97 | 22 | 0.041 | 0 | 0 | 0 | 40 | 0.641 |
| trail-tested | True | 17 | 640.94 | 17 | 0.05 | 0 | 0 | 0 | 31 | 0.631 |
| fair-test | True | 22 | 808.54 | 22 | 0.039 | 0 | 0 | 0 | 31 | 0.595 |
| north-bench | True | 16 | 628.69 | 16 | 0.031 | 0 | 0 | 0 | 31 | 0.588 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 81
- mean_true_quality_bought: 0.7355
- share_bought_with_test_results: 0.704
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 17265.74 |
| deals_completed | 422 |
| deals_refunded | 17 |
| platform_fee | 0.0 |
| escrow_fees | 93.89 |
| deals_by_escrow | {'escrow-a': 333, 'escrow-b': 89} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 36.27 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 733 |
| needs_created | 164 |
| a2a_messages | 20781 |
| intents | 8 |
| forwards | 1296 |
| blocks | 71 |
| subscriptions | 340 |
| honest_proposals | 3328 |
| honest_acceptance | 0.4782 |
| reputation_vs_quality_spearman | 0.349 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5682 | 0.675 | 0.0112 | 4.21 | 0.947 | 0.0 | 6.7 | 95.88 |
| base skills only | 23 | 0.5627 | 0.6816 | 0.0155 | 3.73 | 0.967 | 0.0 | 6.09 | 65.46 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 187, 'attention-budget': 1007, 'off-topic': 54, 'too-expensive': 91, 'blocked': 2}; base skills only: {'off-topic': 18, 'not-shippable': 30, 'attention-budget': 653, 'too-expensive': 46, 'disliked-category': 17, 'unsafe': 66, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.944 | 129.7 |
| subscribers | 19 | 0.962 | 30.2 |
| private | 5 | 1.0 | 10.8 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 22 | 5 / 15 / 2 / 0 | 2 | 8 | 0 | 0.8413 | 63 | 45 | 2467 |
| 1 | 32 | 18 / 11 / 3 / 0 | 3 | 10 | 0 | 0.4212 | 374 | 60 | 1772 |
| 2 | 43 | 15 / 22 / 6 / 0 | 2 | 12 | 0 | 0.4082 | 375 | 60 | 1912 |
| 3 | 39 | 17 / 20 / 2 / 0 | 4 | 12 | 0 | 0.4324 | 351 | 63 | 1890 |
| 4 | 50 | 27 / 20 / 3 / 0 | 4 | 12 | 0 | 0.424 | 348 | 61 | 2047 |
| 5 | 39 | 19 / 17 / 3 / 0 | 4 | 12 | 0 | 0.4373 | 363 | 61 | 1814 |
| 6 | 43 | 29 / 9 / 5 / 0 | 6 | 7 | 0 | 0.7132 | 136 | 61 | 1358 |
| 7 | 27 | 7 / 15 / 5 / 0 | 4 | 6 | 0 | 0.767 | 103 | 62 | 1194 |
| 8 | 17 | 6 / 10 / 1 / 0 | 3 | 0 | 0 | 0.8333 | 86 | 60 | 914 |
| 9 | 38 | 23 / 11 / 4 / 0 | 5 | 0 | 0 | 0.4406 | 390 | 60 | 1828 |
| 10 | 29 | 21 / 3 / 5 / 0 | 4 | 0 | 0 | 0.4317 | 374 | 60 | 1693 |
| 11 | 43 | 33 / 8 / 2 / 0 | 8 | 0 | 0 | 0.5127 | 365 | 60 | 1892 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.886 | 67 | 0.448 | 0 | 11 | 0 | 32.53 | 0 | 0.539 | - |
| c31 | creator | information | True | 0.65 | 61 | 0.45 | 0 | 8 | 0 | 17.46 | 0 | 0.411 | - |
| c15 | creator | information | True | 0.89 | 69 | 0.507 | 0 | 6 | 0 | 14.21 | 0 | 0.396 | - |
| c38 | creator | information | True | 0.852 | 61 | 0.311 | 1 | 6 | 0 | 11.04 | 0 | 0.409 | - |
| c00 | creator | information | True | 0.761 | 71 | 0.577 | 0 | 2 | 0 | 7.19 | 0 | 0.342 | - |
| c23 | creator | information | True | 0.64 | 80 | 0.362 | 0 | 1 | 0 | 2.51 | 0 | 0.327 | - |
| tickstream | data | information | True | 0.761 | 32 | 0.903 | 0 | 12 | 0 | 14.92 | 0 | 0.757 | - |
| openfield | data | information | True | 0.825 | 29 | 0.897 | 0 | 10 | 0 | 11.95 | 0 | 0.812 | - |
| signalbase | data | information | True | 0.654 | 30 | 0.815 | 0 | 9 | 0 | 11.64 | 0 | 0.446 | - |
| fieldwire | data | information | True | 0.844 | 32 | 0.935 | 0 | 8 | 0 | 10.61 | 0 | 0.391 | - |
| circuitry | maker | physical | True | 0.822 | 106 | 0.439 | 0 | 23 | 0 | 1534.93 | 0 | 0.898 | - |
| ridgeline | maker | physical | True | 0.751 | 115 | 0.33 | 3 | 25 | 0 | 1118.92 | 0 | 0.736 | - |
| voltmart | maker | physical | True | 0.724 | 115 | 0.434 | 1 | 15 | 0 | 1004.52 | 0 | 0.802 | - |
| summit-gear | maker | physical | True | 0.598 | 73 | 0.356 | 1 | 20 | 0 | 981.3 | 0 | 0.756 | - |
| hearth | maker | physical | True | 0.92 | 79 | 0.494 | 1 | 29 | 0 | 722.53 | 0 | 0.756 | - |
| ampere | maker | physical | True | 0.678 | 102 | 0.284 | 3 | 11 | 0 | 710.81 | 0 | 0.708 | - |
| wattage | maker | physical | True | 0.725 | 68 | 0.433 | 3 | 17 | 0 | 620.55 | 0 | 0.677 | - |
| claywork | maker | physical | True | 0.791 | 77 | 0.613 | 0 | 23 | 0 | 614.99 | 0 | 0.729 | - |
| loomworks | maker | physical | True | 0.749 | 67 | 0.312 | 2 | 15 | 0 | 544.84 | 0 | 0.429 | - |
| drip-house | maker | physical | True | 0.604 | 51 | 0.327 | 2 | 17 | 0 | 373.19 | 0 | 0.397 | - |
| trailhead | maker | physical | True | 0.613 | 72 | 0.246 | 5 | 7 | 0 | 360.62 | 0 | 0.355 | - |
| beanery | maker | physical | True | 0.604 | 39 | 0.444 | 1 | 14 | 0 | 343.88 | 0 | 0.642 | - |
| pagehouse | maker | physical | True | 0.859 | 54 | 0.51 | 1 | 20 | 0 | 326.46 | 0 | 0.592 | - |
| kettle-co | maker | physical | True | 0.595 | 28 | 0.222 | 1 | 8 | 0 | 192.96 | 0 | 0.229 | - |
| roast-lab | maker | physical | True | 0.861 | 21 | 0.632 | 0 | 9 | 0 | 183.99 | 0 | 0.408 | - |
| weft | maker | physical | True | 0.845 | 32 | 0.241 | 2 | 5 | 0 | 182.67 | 0 | 0.486 | - |
| folio | maker | physical | True | 0.616 | 38 | 0.333 | 1 | 11 | 0 | 181.56 | 0 | 0.375 | - |
| bindery | maker | physical | True | 0.639 | 42 | 0.35 | 1 | 8 | 0 | 130.56 | 0 | 0.279 | - |
| inkwell | maker | physical | True | 0.929 | 16 | 0.25 | 0 | 5 | 0 | 81.57 | 0 | 0.347 | - |
| brandz-outlet | maker | physical | False | 0.05 | 713 | 0.03 | 26 | 2 | 17 | 67.67 | 0 | 0.004 | scam-risk |
| gradient-post | media | information | True | 0.623 | 130 | 0.469 | 0 | 12 | 0 | 49.92 | 0 | 0.386 | - |
| orbit-digest | media | information | True | 0.905 | 75 | 0.44 | 0 | 12 | 0 | 31.82 | 0 | 0.514 | - |
| inference-weekly | media | information | True | 0.56 | 99 | 0.475 | 0 | 6 | 0 | 26.54 | 0 | 0.302 | - |
| lab-notes | media | information | True | 0.568 | 119 | 0.479 | 0 | 5 | 0 | 24.89 | 0 | 0.414 | - |
| pantry-notes | media | information | True | 0.656 | 63 | 0.476 | 2 | 4 | 0 | 20.26 | 0 | 0.264 | - |
| fulltime-report | media | information | True | 0.729 | 71 | 0.634 | 0 | 4 | 0 | 19.52 | 0 | 0.404 | - |
| ledger-line | media | information | True | 0.633 | 70 | 0.543 | 0 | 4 | 0 | 18.18 | 0 | 0.325 | - |
| macro-desk | media | information | True | 0.724 | 65 | 0.477 | 0 | 6 | 0 | 16.49 | 0 | 0.283 | - |
| pitchside | media | information | True | 0.943 | 63 | 0.435 | 1 | 1 | 0 | 5.67 | 0 | 0.208 | - |
| wok-and-whisk | media | information | True | 0.694 | 84 | 0.619 | 0 | 1 | 0 | 5.59 | 0 | 0.316 | - |
| alpha-leaks | media | information | False | 0.25 | 89 | 0.27 | 3 | 0 | 0 | 0 | 0 | 0.036 | - |
| bench-lab | reviewer | information | True | 0.8 | 122 | 0.377 | 0 | 0 | 0 | 0 | 0 | 0.519 | - |
| trail-tested | reviewer | information | True | 0.8 | 129 | 0.38 | 0 | 0 | 0 | 0 | 0 | 0.49 | - |
| fair-test | reviewer | information | True | 0.8 | 126 | 0.389 | 0 | 0 | 0 | 0 | 0 | 0.509 | - |
| north-bench | reviewer | information | True | 0.8 | 123 | 0.374 | 0 | 0 | 0 | 0 | 0 | 0.482 | - |
| deal-radar | reviewer | information | False | 0.1 | 21 | 0.143 | 0 | 0 | 0 | 0 | 0 | 0.212 | - |
| voltparts | supplier | physical | True | 0.687 | 36 | 0.944 | 0 | 2 | 0 | 2106.21 | 0 | 0.992 | - |
| evergrade | supplier | physical | True | 0.811 | 30 | 0.9 | 0 | 2 | 0 | 2026.22 | 0 | 0.952 | - |
| fibreline | supplier | physical | True | 0.832 | 18 | 0.889 | 0 | 2 | 0 | 1162.96 | 0 | 0.85 | - |
| terra-agri | supplier | physical | True | 0.672 | 43 | 1.0 | 0 | 3 | 0 | 846.15 | 0 | 0.887 | - |
| highland-coop | supplier | physical | True | 0.836 | 44 | 0.841 | 0 | 1 | 0 | 362.58 | 0 | 0.17 | - |
| millworks | supplier | physical | True | 0.656 | 28 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.944 | 30 | 0.567 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.615 | 33 | 0.625 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [test] economics primer: principal's interest in 'books' is 0.72; utility 0.60
- `accept` [test] linen sheets: principal's interest in 'home' is 0.54; utility 0.49; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` [report] exoplanet roundup: principal's interest in 'science' is 0.32; utility 0.30; recommended by a friend
- `accept` battery chemistry: principal's interest in 'science' is 0.32; utility 0.30; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` [test] ultralight tent: relevant, but attention for this tick is used up
- `reject` [report] agent protocol deep dive: does not match what the principal likes
- `reject` ceramic mug set: relevant, but attention for this tick is used up
- `reject` [report] notes on LLM inference costs: does not match what the principal likes
- `produce` coffee: 5 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 40%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.71, list 8.69 vs limit 21.86; also asking 2 other seller(s) for a price
- `produce` books: 7 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 46%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.75, list 6.84 vs limit 13.82; also asking 2 other seller(s) for a price
- `produce` electronics: 12 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 54%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 33.18 vs limit 60.13
