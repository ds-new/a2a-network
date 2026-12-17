# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 190 | 8282.78 |
| buyer-pull | 107 | 3428.98 |
| friend | 37 | 707.71 |
| reviewer | 29 | 1102.64 |

Sellers approached buyers 4018 times; 0.3951 of the answered proposals were let through; 21.1 proposals per deal that began with one.
Buyers went looking 508 times (local search 408, asked producers 29, asked friends 0, asked reviewers 63, broadcast 8 intents); 4.7 lookups per deal that began with one.
Persons' needs: 101 of 110 met (0.918), 0.871 of those in the round they came up. 20 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 170 | 170 | 6069.15 |
| physical | supplier -> maker | 6 | 240 | 4227.2 |
| physical | maker -> reviewer | 79 | 79 | 2929.43 |
| information | media -> person | 39 | 39 | 175.71 |
| information | creator -> person | 33 | 33 | 76.39 |
| information | data -> media | 36 | 36 | 44.23 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 109, 'media': 400, 'reviewer': 218, 'creator': 173}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 10 | 243.65 | 0 | 0 | 43 | 0 | 89.65 |
| pagehouse | maker | 14 | 220.16 | 0 | 0 | 42 | 0 | 50.76 |
| voltmart | maker | 19 | 1288.13 | 1 | 1011.6 | 83 | 0 | 347.63 |
| ridgeline | maker | 31 | 1370.14 | 0 | 0 | 100 | 0 | 495.64 |
| loomworks | maker | 10 | 346.11 | 0 | 0 | 67 | 0 | 98.61 |
| hearth | maker | 37 | 930.56 | 1 | 339.6 | 83 | 1 | 272.21 |
| kettle-co | maker | 16 | 399.58 | 0 | 0 | 34 | 0 | 99.28 |
| inkwell | maker | 11 | 180.85 | 0 | 0 | 18 | 0 | 47.75 |
| circuitry | maker | 18 | 1166.11 | 1 | 1138.4 | 93 | 0 | 275.11 |
| summit-gear | maker | 10 | 479.57 | 0 | 0 | 53 | 0 | 149.57 |
| roast-lab | maker | 4 | 89.72 | 0 | 0 | 15 | 0 | 28.12 |
| bindery | maker | 13 | 211.76 | 0 | 0 | 44 | 0 | 54.46 |
| ampere | maker | 4 | 243.21 | 0 | 0 | 88 | 0 | 45.21 |
| trailhead | maker | 6 | 294.63 | 0 | 0 | 58 | 0 | 96.63 |
| weft | maker | 6 | 210.94 | 1 | 475.2 | 36 | 1 | 64.06 |
| claywork | maker | 18 | 475.01 | 1 | 353.6 | 83 | 0 | 130.17 |
| drip-house | maker | 5 | 130.17 | 0 | 0 | 44 | 0 | 45.47 |
| folio | maker | 6 | 105.59 | 0 | 0 | 39 | 0 | 32.99 |
| wattage | maker | 9 | 425.38 | 1 | 908.8 | 36 | 1 | 131.13 |
| inference-weekly | media | 4 | 18.7 | 5 | 5.67 | 86 | 0 | - |
| macro-desk | media | 2 | 5.8 | 3 | 3.86 | 61 | 3 | - |
| lab-notes | media | 5 | 23.89 | 2 | 2.29 | 122 | 0 | - |
| pitchside | media | 1 | 5.67 | 3 | 3.96 | 84 | 1 | - |
| wok-and-whisk | media | 3 | 15.67 | 2 | 2.66 | 106 | 0 | - |
| gradient-post | media | 9 | 33.93 | 7 | 8.2 | 123 | 3 | - |
| ledger-line | media | 3 | 12.94 | 4 | 5.11 | 65 | 4 | - |
| orbit-digest | media | 3 | 8.49 | 4 | 4.81 | 82 | 3 | - |
| fulltime-report | media | 9 | 44.08 | 5 | 6.49 | 79 | 2 | - |
| pantry-notes | media | 0 | 0 | 1 | 1.18 | 46 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 21 | 775.05 | 127 | 47 | - |
| trail-tested | reviewer | 0 | 0 | 17 | 642.63 | 127 | 38 | - |
| fair-test | reviewer | 0 | 0 | 22 | 801.68 | 129 | 42 | - |
| north-bench | reviewer | 0 | 0 | 17 | 642.06 | 128 | 38 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 19 | 2 | - |
| c00 | creator | 1 | 3.22 | 5 | 137.51 | 54 | 6 | - |
| c08 | creator | 6 | 17.49 | 4 | 44.94 | 62 | 6 | - |
| c15 | creator | 6 | 13.98 | 9 | 299.19 | 72 | 8 | - |
| c23 | creator | 0 | 0 | 3 | 133.54 | 79 | 16 | - |
| c31 | creator | 9 | 19.67 | 6 | 388.68 | 67 | 7 | - |
| c38 | creator | 11 | 19.52 | 11 | 179.48 | 54 | 4 | - |

## Supply chain (derived demand)

- input_orders: 42
- goods_lots: 6
- goods_units: 240
- goods_spend: 4227.2
- datasets_bought: 36
- data_spend: 44.23
- mean_discount_off_list: 0.1834
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 42
- orders_by_first_touch: {'buyer-pull': 3, 'seller-push': 39}
- makers_units_sold: 247
- makers_units_unsold: 731
- makers_unsold_at_cost: 19415.09
- makers_inputs_left: 702
- makers_markdowns: 208

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 21 | 775.05 | 21 | 0.043 | 46 | 24.02 | 23 | 40 | 0.634 |
| trail-tested | True | 17 | 642.63 | 17 | 0.05 | 36 | 4.74 | 3 | 31 | 0.601 |
| fair-test | True | 22 | 801.68 | 22 | 0.039 | 18 | 8.22 | 7 | 31 | 0.576 |
| north-bench | True | 17 | 642.06 | 17 | 0.03 | 26 | 7.79 | 4 | 31 | 0.601 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 57
- mean_true_quality_bought: 0.7886
- share_bought_with_test_results: 0.789
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 31
- evidence_requests: 63

## Totals

| metric | value |
|---|---|
| gmv | 13522.11 |
| deals_completed | 363 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 74.66 |
| deals_by_escrow | {'escrow-a': 288, 'escrow-b': 75} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 75.53 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 717 |
| needs_created | 124 |
| a2a_messages | 18953 |
| intents | 8 |
| forwards | 1247 |
| blocks | 62 |
| subscriptions | 312 |
| honest_proposals | 3197 |
| honest_acceptance | 0.4824 |
| reputation_vs_quality_spearman | 0.449 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5735 | 0.6805 | 0.0138 | 3.93 | 0.879 | 0.0 | 5.22 | 69.53 |
| base skills only | 23 | 0.5636 | 0.6841 | 0.0144 | 3.53 | 0.962 | 0.0 | 5.3 | 62.28 |

Rejection reasons the agents sent back: with X skills: {'too-expensive': 66, 'unsafe': 121, 'attention-budget': 883, 'off-topic': 98, 'blocked': 2}; base skills only: {'off-topic': 24, 'not-shippable': 13, 'attention-budget': 635, 'too-expensive': 50, 'disliked-category': 12, 'unsafe': 57, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.887 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.915 | 124.2 |
| subscribers | 19 | 0.946 | 28.7 |
| private | 5 | 0.857 | 12.8 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 23 | 4 / 17 / 2 / 0 | 2 | 8 | 0 | 0.8413 | 63 | 45 | 2451 |
| 1 | 31 | 15 / 12 / 4 / 0 | 3 | 10 | 0 | 0.3957 | 374 | 60 | 1747 |
| 2 | 39 | 14 / 17 / 7 / 1 | 2 | 12 | 0 | 0.3995 | 373 | 61 | 1821 |
| 3 | 38 | 17 / 13 / 4 / 4 | 3 | 12 | 0 | 0.4045 | 356 | 62 | 1779 |
| 4 | 40 | 21 / 12 / 5 / 2 | 3 | 12 | 0 | 0.414 | 343 | 61 | 1771 |
| 5 | 48 | 31 / 12 / 0 / 5 | 5 | 12 | 0 | 0.4602 | 339 | 64 | 1847 |
| 6 | 34 | 20 / 9 / 2 / 3 | 5 | 7 | 0 | 0.8485 | 132 | 60 | 1283 |
| 7 | 16 | 7 / 8 / 0 / 1 | 4 | 6 | 0 | 0.8354 | 79 | 60 | 773 |
| 8 | 16 | 4 / 4 / 0 / 8 | 2 | 0 | 0 | 0.809 | 89 | 60 | 843 |
| 9 | 21 | 13 / 1 / 4 / 3 | 4 | 0 | 0 | 0.4818 | 359 | 60 | 1504 |
| 10 | 31 | 24 / 1 / 5 / 1 | 5 | 0 | 0 | 0.4415 | 345 | 60 | 1541 |
| 11 | 26 | 20 / 1 / 4 / 1 | 4 | 0 | 0 | 0.5073 | 345 | 60 | 1593 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c31 | creator | information | True | 0.65 | 67 | 0.478 | 0 | 9 | 0 | 19.67 | 0 | 0.517 | - |
| c38 | creator | information | True | 0.852 | 54 | 0.463 | 2 | 11 | 0 | 19.52 | 0 | 0.497 | - |
| c08 | creator | information | True | 0.886 | 62 | 0.5 | 0 | 6 | 0 | 17.49 | 0 | 0.427 | - |
| c15 | creator | information | True | 0.89 | 72 | 0.5 | 0 | 6 | 0 | 13.98 | 0 | 0.435 | - |
| c00 | creator | information | True | 0.761 | 54 | 0.389 | 2 | 1 | 0 | 3.22 | 0 | 0.293 | - |
| c23 | creator | information | True | 0.64 | 79 | 0.354 | 0 | 0 | 0 | 0 | 0 | 0.388 | - |
| tickstream | data | information | True | 0.761 | 30 | 0.9 | 0 | 14 | 0 | 16.27 | 0 | 0.694 | - |
| openfield | data | information | True | 0.825 | 31 | 0.839 | 0 | 13 | 0 | 16.05 | 0 | 0.748 | - |
| fieldwire | data | information | True | 0.844 | 32 | 0.938 | 0 | 7 | 0 | 9.15 | 0 | 0.413 | - |
| signalbase | data | information | True | 0.654 | 30 | 0.867 | 0 | 2 | 0 | 2.4 | 0 | 0.332 | - |
| ridgeline | maker | physical | True | 0.751 | 100 | 0.35 | 0 | 31 | 0 | 1370.14 | 0 | 0.861 | - |
| voltmart | maker | physical | True | 0.724 | 83 | 0.512 | 0 | 19 | 0 | 1288.13 | 0 | 0.842 | - |
| circuitry | maker | physical | True | 0.822 | 93 | 0.446 | 0 | 18 | 0 | 1166.11 | 0 | 0.669 | - |
| hearth | maker | physical | True | 0.92 | 83 | 0.687 | 0 | 37 | 0 | 930.56 | 0 | 0.899 | - |
| summit-gear | maker | physical | True | 0.598 | 53 | 0.151 | 3 | 10 | 0 | 479.57 | 0 | 0.48 | - |
| claywork | maker | physical | True | 0.791 | 83 | 0.578 | 0 | 18 | 0 | 475.01 | 0 | 0.679 | - |
| wattage | maker | physical | True | 0.725 | 36 | 0.314 | 0 | 9 | 0 | 425.38 | 0 | 0.707 | - |
| kettle-co | maker | physical | True | 0.595 | 34 | 0.559 | 0 | 16 | 0 | 399.58 | 0 | 0.457 | - |
| loomworks | maker | physical | True | 0.749 | 67 | 0.358 | 1 | 10 | 0 | 346.11 | 0 | 0.35 | - |
| trailhead | maker | physical | True | 0.613 | 58 | 0.224 | 4 | 6 | 0 | 294.63 | 0 | 0.274 | - |
| beanery | maker | physical | True | 0.604 | 43 | 0.512 | 1 | 10 | 0 | 243.65 | 0 | 0.319 | - |
| ampere | maker | physical | True | 0.678 | 88 | 0.25 | 2 | 4 | 0 | 243.21 | 0 | 0.193 | - |
| pagehouse | maker | physical | True | 0.859 | 42 | 0.381 | 1 | 14 | 0 | 220.16 | 0 | 0.486 | - |
| bindery | maker | physical | True | 0.639 | 44 | 0.659 | 1 | 13 | 0 | 211.76 | 0 | 0.36 | - |
| weft | maker | physical | True | 0.845 | 36 | 0.306 | 1 | 6 | 0 | 210.94 | 0 | 0.524 | - |
| inkwell | maker | physical | True | 0.929 | 18 | 0.667 | 0 | 11 | 0 | 180.85 | 0 | 0.512 | - |
| drip-house | maker | physical | True | 0.604 | 44 | 0.182 | 4 | 5 | 0 | 130.17 | 0 | 0.261 | - |
| folio | maker | physical | True | 0.616 | 39 | 0.385 | 0 | 6 | 0 | 105.59 | 0 | 0.193 | - |
| roast-lab | maker | physical | True | 0.861 | 15 | 0.6 | 0 | 4 | 0 | 89.72 | 0 | 0.271 | - |
| brandz-outlet | maker | physical | False | 0.05 | 713 | 0.031 | 24 | 2 | 13 | 67.67 | 0 | 0.006 | scam-risk |
| fulltime-report | media | information | True | 0.729 | 79 | 0.519 | 0 | 9 | 0 | 44.08 | 0 | 0.395 | - |
| gradient-post | media | information | True | 0.623 | 123 | 0.423 | 0 | 9 | 0 | 33.93 | 0 | 0.293 | - |
| lab-notes | media | information | True | 0.568 | 122 | 0.459 | 1 | 5 | 0 | 23.89 | 0 | 0.413 | - |
| inference-weekly | media | information | True | 0.56 | 86 | 0.384 | 1 | 4 | 0 | 18.7 | 0 | 0.302 | - |
| wok-and-whisk | media | information | True | 0.694 | 106 | 0.528 | 0 | 3 | 0 | 15.67 | 0 | 0.412 | - |
| ledger-line | media | information | True | 0.633 | 65 | 0.446 | 0 | 3 | 0 | 12.94 | 0 | 0.243 | - |
| orbit-digest | media | information | True | 0.905 | 82 | 0.366 | 2 | 3 | 0 | 8.49 | 0 | 0.293 | - |
| macro-desk | media | information | True | 0.724 | 61 | 0.377 | 1 | 2 | 0 | 5.8 | 0 | 0.223 | - |
| pitchside | media | information | True | 0.943 | 84 | 0.476 | 2 | 1 | 0 | 5.67 | 0 | 0.35 | - |
| pantry-notes | media | information | True | 0.656 | 46 | 0.457 | 1 | 0 | 0 | 0 | 0 | 0.073 | - |
| alpha-leaks | media | information | False | 0.25 | 89 | 0.213 | 4 | 0 | 0 | 0 | 0 | 0.084 | - |
| bench-lab | reviewer | information | True | 0.8 | 127 | 0.457 | 0 | 0 | 0 | 0 | 0 | 0.546 | - |
| trail-tested | reviewer | information | True | 0.8 | 127 | 0.402 | 0 | 0 | 0 | 0 | 0 | 0.525 | - |
| fair-test | reviewer | information | True | 0.8 | 129 | 0.419 | 0 | 0 | 0 | 0 | 0 | 0.551 | - |
| north-bench | reviewer | information | True | 0.8 | 128 | 0.406 | 0 | 0 | 0 | 0 | 0 | 0.54 | - |
| deal-radar | reviewer | information | False | 0.1 | 19 | 0.158 | 0 | 0 | 0 | 0 | 0 | 0.227 | - |
| voltparts | supplier | physical | True | 0.687 | 36 | 0.944 | 0 | 3 | 0 | 3043.51 | 0 | 0.98 | - |
| highland-coop | supplier | physical | True | 0.836 | 44 | 0.841 | 0 | 2 | 0 | 689.73 | 0 | 0.985 | - |
| millworks | supplier | physical | True | 0.656 | 28 | 1.0 | 0 | 1 | 0 | 472.82 | 0 | 0.535 | - |
| terra-agri | supplier | physical | True | 0.672 | 43 | 0.953 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 30 | 0.9 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.832 | 18 | 0.889 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.944 | 30 | 0.567 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.615 | 33 | 0.606 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.83; utility 0.65
- `accept` [report] training science: principal's interest in 'sports' is 0.83; utility 0.64
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` [report] FX weekly: relevant, but attention for this tick is used up
- `reject` merino t-shirt: relevant, but attention for this tick is used up
- `reject` rates outlook: relevant, but attention for this tick is used up
- `reject` merino t-shirt: does not match what the principal likes
- `reject` running shorts: does not match what the principal likes
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` desk lamp: principal's interest in 'home' is 0.49; utility 0.45
- `accept` [report] sourdough troubleshooting: principal's interest in 'cooking' is 0.73; utility 0.70
- `accept` desk lamp: principal's interest in 'home' is 0.49; utility 0.45
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 4 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 37%
- `produce` electronics: 12 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 51%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.67, list 31.12 vs limit 57.73
