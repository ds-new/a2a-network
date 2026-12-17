# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 211 | 9825.33 |
| buyer-pull | 115 | 3627.37 |
| friend | 53 | 967.66 |
| reviewer | 34 | 1317.64 |

Sellers approached buyers 4106 times; 0.3945 of the answered proposals were let through; 19.5 proposals per deal that began with one.
Buyers went looking 564 times (local search 451, asked producers 27, asked friends 0, asked reviewers 78, broadcast 8 intents); 4.9 lookups per deal that began with one.
Persons' needs: 102 of 114 met (0.895), 0.853 of those in the round they came up. 23 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 201 | 201 | 7085.64 |
| physical | supplier -> maker | 9 | 360 | 5394.0 |
| physical | maker -> reviewer | 79 | 79 | 2890.06 |
| information | media -> person | 50 | 50 | 232.63 |
| information | creator -> person | 35 | 35 | 86.23 |
| information | data -> media | 39 | 39 | 49.44 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 103, 'media': 383, 'reviewer': 223, 'creator': 198}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 233.47 | 0 | 0 | 37 | 0 | 94.87 |
| pagehouse | maker | 32 | 543.08 | 1 | 212.4 | 58 | 0 | 163.62 |
| voltmart | maker | 21 | 1428.02 | 1 | 1011.6 | 106 | 0 | 388.52 |
| ridgeline | maker | 26 | 1110.57 | 0 | 0 | 98 | 0 | 392.82 |
| loomworks | maker | 7 | 250.32 | 0 | 0 | 65 | 0 | 77.07 |
| hearth | maker | 37 | 929.28 | 1 | 342.4 | 87 | 1 | 265.17 |
| kettle-co | maker | 12 | 278.3 | 1 | 278.4 | 42 | 0 | 58.85 |
| inkwell | maker | 7 | 120.05 | 0 | 0 | 20 | 0 | 35.35 |
| circuitry | maker | 16 | 1050.97 | 0 | 0 | 96 | 0 | 258.97 |
| summit-gear | maker | 16 | 747.75 | 1 | 803.6 | 67 | 0 | 219.75 |
| roast-lab | maker | 4 | 84.6 | 0 | 0 | 15 | 0 | 23.0 |
| bindery | maker | 10 | 168.85 | 0 | 0 | 49 | 0 | 47.85 |
| ampere | maker | 10 | 636.69 | 1 | 977.2 | 88 | 0 | 141.69 |
| trailhead | maker | 6 | 301.36 | 0 | 0 | 64 | 0 | 103.36 |
| weft | maker | 5 | 184.77 | 1 | 445.6 | 32 | 1 | 61.02 |
| claywork | maker | 22 | 557.74 | 1 | 345.6 | 82 | 1 | 134.24 |
| drip-house | maker | 10 | 238.64 | 0 | 0 | 50 | 0 | 69.24 |
| folio | maker | 10 | 166.96 | 0 | 0 | 43 | 0 | 45.96 |
| wattage | maker | 18 | 735.58 | 1 | 977.2 | 59 | 0 | 207.58 |
| inference-weekly | media | 5 | 21.98 | 4 | 4.27 | 105 | 2 | - |
| macro-desk | media | 2 | 5.36 | 1 | 1.55 | 62 | 0 | - |
| lab-notes | media | 6 | 28.86 | 4 | 4.77 | 109 | 1 | - |
| pitchside | media | 0 | 0 | 2 | 2.48 | 65 | 1 | - |
| wok-and-whisk | media | 6 | 30.3 | 2 | 2.58 | 107 | 0 | - |
| gradient-post | media | 7 | 30.38 | 7 | 9.26 | 117 | 3 | - |
| ledger-line | media | 8 | 36.11 | 3 | 3.77 | 59 | 3 | - |
| orbit-digest | media | 4 | 10.9 | 6 | 8.14 | 75 | 2 | - |
| fulltime-report | media | 9 | 44.16 | 5 | 6.51 | 72 | 3 | - |
| pantry-notes | media | 3 | 15.2 | 5 | 6.11 | 52 | 5 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 796.32 | 128 | 41 | - |
| trail-tested | reviewer | 0 | 0 | 17 | 634.02 | 130 | 36 | - |
| fair-test | reviewer | 0 | 0 | 21 | 743.26 | 131 | 46 | - |
| north-bench | reviewer | 0 | 0 | 17 | 648.45 | 124 | 38 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 19 | 2 | - |
| c00 | creator | 1 | 3.63 | 5 | 134.2 | 68 | 5 | - |
| c08 | creator | 9 | 26.39 | 5 | 180.31 | 67 | 10 | - |
| c15 | creator | 7 | 15.62 | 12 | 349.62 | 70 | 5 | - |
| c23 | creator | 0 | 0 | 3 | 117.78 | 81 | 20 | - |
| c31 | creator | 13 | 27.85 | 7 | 391.43 | 65 | 6 | - |
| c38 | creator | 5 | 9.2 | 9 | 135.43 | 55 | 12 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 9
- goods_units: 360
- goods_spend: 5394.0
- datasets_bought: 39
- data_spend: 49.44
- mean_discount_off_list: 0.1778
- quotes_compared_per_order: 1.89
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 4, 'seller-push': 44}
- makers_units_sold: 278
- makers_units_unsold: 755
- makers_unsold_at_cost: 19927.64
- makers_inputs_left: 767
- makers_markdowns: 229

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 796.32 | 22 | 0.041 | 61 | 27.51 | 23 | 40 | 0.644 |
| trail-tested | True | 17 | 634.02 | 17 | 0.05 | 41 | 9.76 | 5 | 31 | 0.587 |
| fair-test | True | 21 | 743.26 | 21 | 0.041 | 20 | 8.46 | 10 | 31 | 0.592 |
| north-bench | True | 17 | 648.45 | 17 | 0.03 | 34 | 8.78 | 5 | 31 | 0.605 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 75
- mean_true_quality_bought: 0.7616
- share_bought_with_test_results: 0.773
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 40
- evidence_requests: 78

## Totals

| metric | value |
|---|---|
| gmv | 15738.0 |
| deals_completed | 413 |
| deals_refunded | 16 |
| platform_fee | 0.0 |
| escrow_fees | 86.55 |
| deals_by_escrow | {'escrow-a': 323, 'escrow-b': 90} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 94.77 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 743 |
| needs_created | 142 |
| a2a_messages | 20542 |
| intents | 8 |
| forwards | 1271 |
| blocks | 73 |
| subscriptions | 321 |
| honest_proposals | 3289 |
| honest_acceptance | 0.4809 |
| reputation_vs_quality_spearman | 0.298 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5731 | 0.6878 | 0.0141 | 4.11 | 0.914 | 0.0 | 6.48 | 90.33 |
| base skills only | 23 | 0.5605 | 0.6858 | 0.0169 | 3.66 | 0.875 | 0.0 | 5.96 | 65.21 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 130, 'attention-budget': 950, 'off-topic': 86, 'too-expensive': 56}; base skills only: {'off-topic': 19, 'not-shippable': 9, 'attention-budget': 618, 'too-expensive': 40, 'disliked-category': 22, 'unsafe': 72, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.894 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.915 | 128.7 |
| subscribers | 19 | 0.872 | 29.3 |
| private | 5 | 0.875 | 10.8 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 22 | 5 / 15 / 2 / 0 | 2 | 8 | 0 | 0.8413 | 63 | 45 | 2475 |
| 1 | 33 | 18 / 11 / 4 / 0 | 3 | 10 | 0 | 0.4103 | 374 | 60 | 1800 |
| 2 | 40 | 18 / 17 / 3 / 2 | 2 | 12 | 0 | 0.418 | 375 | 60 | 1894 |
| 3 | 43 | 21 / 17 / 3 / 2 | 5 | 12 | 0 | 0.432 | 349 | 63 | 1953 |
| 4 | 42 | 23 / 13 / 6 / 0 | 5 | 12 | 0 | 0.429 | 350 | 62 | 1871 |
| 5 | 46 | 19 / 12 / 6 / 9 | 5 | 12 | 0 | 0.4407 | 341 | 60 | 1943 |
| 6 | 40 | 20 / 12 / 7 / 1 | 5 | 8 | 0 | 0.7655 | 146 | 61 | 1310 |
| 7 | 25 | 8 / 11 / 5 / 1 | 6 | 5 | 0 | 0.8105 | 95 | 60 | 1082 |
| 8 | 17 | 8 / 4 / 3 / 2 | 5 | 0 | 0 | 0.766 | 97 | 62 | 924 |
| 9 | 36 | 25 / 1 / 6 / 4 | 2 | 0 | 0 | 0.4403 | 382 | 60 | 1751 |
| 10 | 44 | 32 / 2 / 5 / 5 | 5 | 0 | 0 | 0.4444 | 361 | 60 | 1876 |
| 11 | 25 | 14 / 0 / 3 / 8 | 3 | 0 | 0 | 0.4885 | 356 | 60 | 1663 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c31 | creator | information | True | 0.65 | 65 | 0.524 | 0 | 13 | 0 | 27.85 | 0 | 0.566 | - |
| c08 | creator | information | True | 0.886 | 67 | 0.522 | 0 | 9 | 0 | 26.39 | 0 | 0.58 | - |
| c15 | creator | information | True | 0.89 | 70 | 0.457 | 0 | 7 | 0 | 15.62 | 0 | 0.502 | - |
| c38 | creator | information | True | 0.852 | 55 | 0.509 | 1 | 5 | 0 | 9.2 | 0 | 0.423 | - |
| c00 | creator | information | True | 0.761 | 68 | 0.574 | 0 | 1 | 0 | 3.63 | 0 | 0.398 | - |
| c23 | creator | information | True | 0.64 | 81 | 0.383 | 0 | 0 | 0 | 0 | 0 | 0.443 | - |
| tickstream | data | information | True | 0.761 | 32 | 0.903 | 0 | 14 | 0 | 17.92 | 0 | 0.774 | - |
| openfield | data | information | True | 0.825 | 29 | 0.828 | 0 | 14 | 0 | 16.98 | 0 | 0.845 | - |
| fieldwire | data | information | True | 0.844 | 36 | 0.906 | 0 | 6 | 0 | 7.59 | 0 | 0.532 | - |
| signalbase | data | information | True | 0.654 | 30 | 0.846 | 0 | 5 | 0 | 6.56 | 0 | 0.31 | - |
| voltmart | maker | physical | True | 0.724 | 106 | 0.545 | 1 | 21 | 0 | 1428.02 | 0 | 0.943 | - |
| ridgeline | maker | physical | True | 0.751 | 98 | 0.33 | 0 | 26 | 0 | 1110.57 | 0 | 0.865 | - |
| circuitry | maker | physical | True | 0.822 | 96 | 0.409 | 1 | 16 | 0 | 1050.97 | 0 | 0.65 | - |
| hearth | maker | physical | True | 0.92 | 87 | 0.581 | 0 | 37 | 0 | 929.28 | 0 | 0.928 | - |
| summit-gear | maker | physical | True | 0.598 | 67 | 0.227 | 1 | 16 | 0 | 747.75 | 0 | 0.603 | - |
| wattage | maker | physical | True | 0.725 | 59 | 0.441 | 3 | 18 | 0 | 735.58 | 0 | 0.766 | - |
| ampere | maker | physical | True | 0.678 | 88 | 0.232 | 0 | 10 | 0 | 636.69 | 0 | 0.749 | - |
| claywork | maker | physical | True | 0.791 | 82 | 0.622 | 0 | 22 | 0 | 557.74 | 0 | 0.773 | - |
| pagehouse | maker | physical | True | 0.859 | 58 | 0.661 | 0 | 32 | 0 | 543.08 | 0 | 0.884 | - |
| trailhead | maker | physical | True | 0.613 | 64 | 0.15 | 5 | 6 | 0 | 301.36 | 0 | 0.284 | - |
| kettle-co | maker | physical | True | 0.595 | 42 | 0.429 | 1 | 12 | 0 | 278.3 | 0 | 0.559 | - |
| loomworks | maker | physical | True | 0.749 | 65 | 0.367 | 1 | 7 | 0 | 250.32 | 0 | 0.307 | - |
| drip-house | maker | physical | True | 0.604 | 50 | 0.208 | 3 | 10 | 0 | 238.64 | 0 | 0.337 | - |
| beanery | maker | physical | True | 0.604 | 37 | 0.371 | 1 | 9 | 0 | 233.47 | 0 | 0.423 | - |
| weft | maker | physical | True | 0.845 | 32 | 0.367 | 2 | 5 | 0 | 184.77 | 0 | 0.528 | - |
| bindery | maker | physical | True | 0.639 | 49 | 0.4 | 2 | 10 | 0 | 168.85 | 0 | 0.414 | - |
| folio | maker | physical | True | 0.616 | 43 | 0.225 | 0 | 10 | 0 | 166.96 | 0 | 0.332 | - |
| inkwell | maker | physical | True | 0.929 | 20 | 0.389 | 0 | 7 | 0 | 120.05 | 0 | 0.489 | - |
| roast-lab | maker | physical | True | 0.861 | 15 | 0.5 | 0 | 4 | 0 | 84.6 | 0 | 0.3 | - |
| brandz-outlet | maker | physical | False | 0.05 | 713 | 0.03 | 25 | 2 | 15 | 67.67 | 0 | 0.005 | scam-risk |
| fulltime-report | media | information | True | 0.729 | 72 | 0.583 | 0 | 9 | 0 | 44.16 | 0 | 0.469 | - |
| ledger-line | media | information | True | 0.633 | 59 | 0.593 | 1 | 8 | 0 | 36.11 | 0 | 0.42 | - |
| gradient-post | media | information | True | 0.623 | 117 | 0.328 | 1 | 7 | 0 | 30.38 | 0 | 0.432 | - |
| wok-and-whisk | media | information | True | 0.694 | 107 | 0.561 | 1 | 6 | 0 | 30.3 | 0 | 0.472 | - |
| lab-notes | media | information | True | 0.568 | 109 | 0.394 | 0 | 6 | 0 | 28.86 | 0 | 0.339 | - |
| inference-weekly | media | information | True | 0.56 | 105 | 0.371 | 0 | 5 | 0 | 21.98 | 0 | 0.405 | - |
| pantry-notes | media | information | True | 0.656 | 52 | 0.314 | 2 | 3 | 0 | 15.2 | 0 | 0.31 | - |
| orbit-digest | media | information | True | 0.905 | 75 | 0.392 | 1 | 4 | 0 | 10.9 | 0 | 0.311 | - |
| macro-desk | media | information | True | 0.724 | 62 | 0.532 | 0 | 2 | 0 | 5.36 | 0 | 0.321 | - |
| pitchside | media | information | True | 0.943 | 65 | 0.462 | 0 | 0 | 0 | 0 | 0 | 0.158 | - |
| alpha-leaks | media | information | False | 0.25 | 85 | 0.212 | 3 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 128 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.598 | - |
| trail-tested | reviewer | information | True | 0.8 | 130 | 0.408 | 0 | 0 | 0 | 0 | 0 | 0.577 | - |
| fair-test | reviewer | information | True | 0.8 | 131 | 0.405 | 0 | 0 | 0 | 0 | 0 | 0.593 | - |
| north-bench | reviewer | information | True | 0.8 | 124 | 0.403 | 0 | 0 | 0 | 0 | 0 | 0.575 | - |
| deal-radar | reviewer | information | False | 0.1 | 19 | 0.158 | 0 | 0 | 0 | 0 | 0 | 0.245 | - |
| siliconyard | supplier | physical | True | 0.615 | 33 | 0.697 | 0 | 2 | 0 | 1944.62 | 0 | 0.969 | - |
| voltparts | supplier | physical | True | 0.687 | 36 | 0.944 | 0 | 1 | 0 | 1006.54 | 0 | 0.914 | - |
| millworks | supplier | physical | True | 0.656 | 28 | 1.0 | 0 | 1 | 0 | 799.58 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.836 | 44 | 0.795 | 0 | 2 | 0 | 617.7 | 0 | 0.982 | - |
| fibreline | supplier | physical | True | 0.832 | 18 | 0.889 | 0 | 1 | 0 | 443.37 | 0 | 0.553 | - |
| terra-agri | supplier | physical | True | 0.672 | 43 | 0.953 | 0 | 1 | 0 | 343.87 | 0 | 0.759 | - |
| pulp-and-board | supplier | physical | True | 0.944 | 30 | 0.567 | 0 | 1 | 0 | 211.34 | 0 | 0.859 | - |
| evergrade | supplier | physical | True | 0.811 | 30 | 0.893 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` knife skills guide: principal's interest in 'cooking' is 0.68; utility 0.60; recommended by a friend; x_rank position 6
- `reject` linen sheets: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` running shorts: relevant, but attention for this tick is used up
- `reject` training science: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `block` did:key:z6MkwJP4fWdpGF8vUANJhWqYAtMv9pX73im3rh7tb8ZqnmnY: only 12% of 6 proposals were worth the principal's attention
- `block` did:key:z6Mkkd7TpG7cQsCH3LTQJ2pz88vrKvuxgeTj9tshadKDKmLq: only 12% of 6 proposals were worth the principal's attention
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` commodities note: principal's interest in 'markets' is 0.80; utility 0.62
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `reject` spice blending: relevant, but attention for this tick is used up
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 8 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 63%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.62, list 6.25 vs limit 14.4
- `produce` electronics: 12 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.67, list 31.12 vs limit 62.6
