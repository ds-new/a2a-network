# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 260 | 12699.26 |
| buyer-pull | 119 | 4216.98 |
| friend | 49 | 1270.41 |
| reviewer | 36 | 1382.13 |

Sellers approached buyers 4277 times; 0.3931 of the answered proposals were let through; 16.4 proposals per deal that began with one.
Buyers went looking 564 times (local search 455, asked producers 30, asked friends 0, asked reviewers 70, broadcast 9 intents); 4.7 lookups per deal that began with one.
Persons' needs: 112 of 120 met (0.933), 0.893 of those in the round they came up. 27 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 250 | 250 | 9164.93 |
| physical | supplier -> maker | 12 | 480 | 6830.8 |
| physical | maker -> reviewer | 90 | 90 | 3277.53 |
| information | media -> person | 46 | 46 | 191.51 |
| information | creator -> person | 26 | 26 | 56.01 |
| information | data -> media | 40 | 40 | 48.0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 99, 'media': 343, 'reviewer': 213, 'creator': 146}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 107.25 | 0 | 0 | 23 | 0 | 30.25 |
| pagehouse | maker | 13 | 208.72 | 1 | 210.8 | 53 | 1 | 51.42 |
| voltmart | maker | 5 | 357.23 | 1 | 1080 | 49 | 0 | 109.73 |
| ridgeline | maker | 30 | 1357.44 | 0 | 0 | 109 | 0 | 491.19 |
| loomworks | maker | 12 | 395.99 | 0 | 0 | 70 | 0 | 98.99 |
| hearth | maker | 23 | 552.11 | 1 | 348 | 96 | 1 | 132.46 |
| kettle-co | maker | 32 | 911.45 | 1 | 342.8 | 93 | 1 | 333.95 |
| inkwell | maker | 9 | 154.61 | 0 | 0 | 53 | 0 | 45.71 |
| circuitry | maker | 9 | 664.86 | 1 | 1080 | 82 | 0 | 219.36 |
| summit-gear | maker | 24 | 1324.97 | 1 | 617.2 | 79 | 0 | 535.54 |
| roast-lab | maker | 9 | 206.51 | 0 | 0 | 28 | 0 | 67.91 |
| bindery | maker | 5 | 83.69 | 0 | 0 | 34 | 0 | 23.19 |
| ampere | maker | 10 | 728.4 | 0 | 0 | 80 | 0 | 233.4 |
| trailhead | maker | 24 | 1064.88 | 1 | 712.8 | 47 | 0 | 272.88 |
| weft | maker | 22 | 721.54 | 1 | 514 | 85 | 0 | 177.04 |
| claywork | maker | 22 | 611.9 | 1 | 393.2 | 79 | 0 | 190.41 |
| drip-house | maker | 34 | 839.37 | 1 | 360 | 102 | 0 | 217.82 |
| folio | maker | 22 | 344.42 | 1 | 262.8 | 63 | 0 | 78.22 |
| wattage | maker | 28 | 1555.07 | 1 | 909.2 | 93 | 1 | 411.07 |
| inference-weekly | media | 2 | 11.56 | 4 | 5.28 | 44 | 1 | - |
| macro-desk | media | 7 | 17.45 | 4 | 4.87 | 85 | 3 | - |
| lab-notes | media | 1 | 4.68 | 3 | 3.52 | 71 | 1 | - |
| pitchside | media | 8 | 28.61 | 4 | 4.28 | 86 | 3 | - |
| wok-and-whisk | media | 1 | 5.84 | 4 | 5.23 | 75 | 1 | - |
| gradient-post | media | 7 | 23.03 | 4 | 4.72 | 80 | 0 | - |
| ledger-line | media | 5 | 26.38 | 4 | 4.87 | 102 | 4 | - |
| orbit-digest | media | 4 | 21.34 | 4 | 4.6 | 70 | 0 | - |
| fulltime-report | media | 4 | 16.03 | 6 | 6.81 | 102 | 3 | - |
| pantry-notes | media | 7 | 32.27 | 3 | 3.82 | 89 | 9 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 790.91 | 130 | 41 | - |
| trail-tested | reviewer | 0 | 0 | 24 | 867.08 | 117 | 45 | - |
| fair-test | reviewer | 0 | 0 | 21 | 747.7 | 120 | 47 | - |
| north-bench | reviewer | 0 | 0 | 21 | 803.83 | 130 | 55 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 19 | 2 | - |
| c00 | creator | 3 | 5.52 | 11 | 300.09 | 68 | 4 | - |
| c08 | creator | 3 | 9.39 | 7 | 208.62 | 64 | 7 | - |
| c15 | creator | 7 | 10.12 | 10 | 207.46 | 69 | 6 | - |
| c23 | creator | 4 | 8.99 | 1 | 15.72 | 73 | 16 | - |
| c31 | creator | 9 | 20.15 | 4 | 73.72 | 78 | 4 | - |
| c38 | creator | 0 | 0 | 10 | 346.74 | 41 | 6 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 12
- goods_units: 480
- goods_spend: 6830.8
- datasets_bought: 40
- data_spend: 48.0
- mean_discount_off_list: 0.1822
- quotes_compared_per_order: 1.92
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 53
- orders_by_first_touch: {'seller-push': 52}
- makers_units_sold: 338
- makers_units_unsold: 749
- makers_unsold_at_cost: 19865.48
- makers_inputs_left: 833
- makers_markdowns: 209

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 790.91 | 22 | 0.043 | 42 | 17.1 | 14 | 41 | 0.689 |
| trail-tested | True | 24 | 867.08 | 24 | 0.035 | 54 | 31.32 | 17 | 30 | 0.652 |
| fair-test | True | 21 | 747.7 | 21 | 0.048 | 12 | 5.43 | 3 | 30 | 0.641 |
| north-bench | True | 21 | 803.83 | 21 | 0.048 | 32 | 16.12 | 10 | 30 | 0.636 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 64
- mean_true_quality_bought: 0.8258
- share_bought_with_test_results: 0.828
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 39
- evidence_requests: 70

## Totals

| metric | value |
|---|---|
| gmv | 19568.78 |
| deals_completed | 464 |
| deals_refunded | 15 |
| platform_fee | 0.0 |
| escrow_fees | 105.61 |
| deals_by_escrow | {'escrow-a': 370, 'escrow-b': 94} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 119.48 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 752 |
| needs_created | 143 |
| a2a_messages | 21729 |
| intents | 9 |
| forwards | 1288 |
| blocks | 86 |
| subscriptions | 356 |
| honest_proposals | 3442 |
| honest_acceptance | 0.4751 |
| reputation_vs_quality_spearman | 0.207 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.6039 | 0.723 | 0.0181 | 4.2 | 0.966 | 0.0 | 7.3 | 107.34 |
| base skills only | 23 | 0.5864 | 0.6683 | 0.015 | 3.63 | 0.902 | 0.0 | 6.7 | 95.09 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'attention-budget': 969, 'off-topic': 51, 'unsafe': 111, 'too-expensive': 76, 'blocked': 7}; base skills only: {'off-topic': 23, 'attention-budget': 625, 'disliked-category': 33, 'too-expensive': 31, 'unsafe': 36, 'blocked': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.887 after learning vs 0.89 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.923 | 128.8 |
| subscribers | 19 | 0.944 | 34.8 |
| private | 5 | 0.929 | 11.6 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 27 | 12 / 14 / 1 / 0 | 2 | 9 | 0 | 0.7742 | 62 | 57 | 2544 |
| 1 | 46 | 23 / 18 / 4 / 1 | 4 | 11 | 0 | 0.4075 | 382 | 60 | 2016 |
| 2 | 53 | 29 / 17 / 4 / 3 | 5 | 11 | 0 | 0.4158 | 397 | 60 | 2090 |
| 3 | 51 | 36 / 12 / 2 / 1 | 7 | 11 | 0 | 0.4238 | 368 | 63 | 1969 |
| 4 | 44 | 23 / 11 / 4 / 6 | 3 | 11 | 0 | 0.4615 | 342 | 60 | 1885 |
| 5 | 50 | 27 / 13 / 7 / 3 | 6 | 12 | 0 | 0.4329 | 371 | 61 | 2079 |
| 6 | 31 | 12 / 13 / 4 / 2 | 4 | 11 | 0 | 0.7095 | 149 | 62 | 1215 |
| 7 | 36 | 11 / 13 / 3 / 9 | 5 | 12 | 0 | 0.7094 | 120 | 60 | 1332 |
| 8 | 21 | 8 / 5 / 5 / 3 | 4 | 2 | 0 | 0.6848 | 93 | 62 | 1082 |
| 9 | 33 | 29 / 0 / 2 / 2 | 3 | 0 | 0 | 0.4527 | 399 | 60 | 1831 |
| 10 | 33 | 20 / 1 / 7 / 5 | 6 | 0 | 1 | 0.4456 | 404 | 60 | 1842 |
| 11 | 39 | 30 / 2 / 6 / 1 | 3 | 0 | 1 | 0.4971 | 355 | 60 | 1844 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c31 | creator | information | True | 0.835 | 78 | 0.538 | 0 | 9 | 0 | 20.15 | 0 | 0.35 | - |
| c15 | creator | information | True | 0.882 | 69 | 0.609 | 0 | 7 | 0 | 10.12 | 0 | 0.348 | - |
| c08 | creator | information | True | 0.592 | 64 | 0.281 | 3 | 3 | 0 | 9.39 | 0 | 0.284 | - |
| c23 | creator | information | True | 0.878 | 73 | 0.178 | 3 | 4 | 0 | 8.99 | 0 | 0.265 | - |
| c00 | creator | information | True | 0.693 | 68 | 0.309 | 0 | 3 | 0 | 5.52 | 0 | 0.314 | - |
| c38 | creator | information | True | 0.793 | 41 | 0.263 | 1 | 0 | 0 | 0 | 0 | 0.307 | - |
| fieldwire | data | information | True | 0.901 | 34 | 0.929 | 0 | 14 | 0 | 16.54 | 0 | 0.655 | - |
| openfield | data | information | True | 0.66 | 33 | 0.812 | 0 | 13 | 0 | 14.95 | 0 | 0.481 | - |
| signalbase | data | information | True | 0.895 | 34 | 0.912 | 0 | 11 | 0 | 13.73 | 0 | 0.562 | - |
| tickstream | data | information | True | 0.858 | 33 | 0.64 | 0 | 2 | 0 | 2.38 | 0 | 0.084 | - |
| wattage | maker | physical | True | 0.757 | 93 | 0.341 | 3 | 28 | 0 | 1555.07 | 0 | 0.72 | - |
| ridgeline | maker | physical | True | 0.645 | 109 | 0.561 | 0 | 30 | 0 | 1357.44 | 0 | 0.608 | - |
| summit-gear | maker | physical | True | 0.823 | 79 | 0.701 | 0 | 24 | 0 | 1324.97 | 0 | 0.628 | - |
| trailhead | maker | physical | True | 0.86 | 47 | 0.478 | 0 | 24 | 0 | 1064.88 | 0 | 0.699 | - |
| kettle-co | maker | physical | True | 0.749 | 93 | 0.62 | 0 | 32 | 0 | 911.45 | 0 | 0.676 | - |
| drip-house | maker | physical | True | 0.793 | 102 | 0.592 | 1 | 34 | 0 | 839.37 | 0 | 0.615 | - |
| ampere | maker | physical | True | 0.844 | 80 | 0.194 | 4 | 10 | 0 | 728.4 | 0 | 0.375 | - |
| weft | maker | physical | True | 0.903 | 85 | 0.471 | 1 | 22 | 0 | 721.54 | 0 | 0.555 | - |
| circuitry | maker | physical | True | 0.794 | 82 | 0.351 | 2 | 9 | 0 | 664.86 | 0 | 0.435 | - |
| claywork | maker | physical | True | 0.944 | 79 | 0.513 | 2 | 22 | 0 | 611.9 | 0 | 0.604 | - |
| hearth | maker | physical | True | 0.907 | 96 | 0.415 | 1 | 23 | 0 | 552.11 | 0 | 0.54 | - |
| loomworks | maker | physical | True | 0.856 | 70 | 0.42 | 0 | 12 | 0 | 395.99 | 0 | 0.397 | - |
| voltmart | maker | physical | True | 0.572 | 49 | 0.318 | 2 | 5 | 0 | 357.23 | 0 | 0.467 | - |
| folio | maker | physical | True | 0.68 | 63 | 0.587 | 1 | 22 | 0 | 344.42 | 0 | 0.491 | - |
| pagehouse | maker | physical | True | 0.687 | 53 | 0.58 | 1 | 13 | 0 | 208.72 | 0 | 0.474 | - |
| roast-lab | maker | physical | True | 0.948 | 28 | 0.5 | 0 | 9 | 0 | 206.51 | 0 | 0.32 | - |
| inkwell | maker | physical | True | 0.856 | 53 | 0.235 | 2 | 9 | 0 | 154.61 | 0 | 0.294 | - |
| beanery | maker | physical | True | 0.585 | 23 | 0.238 | 1 | 5 | 0 | 107.25 | 0 | 0.13 | - |
| bindery | maker | physical | True | 0.93 | 34 | 0.394 | 2 | 5 | 0 | 83.69 | 0 | 0.203 | - |
| brandz-outlet | maker | physical | False | 0.05 | 725 | 0.024 | 29 | 2 | 12 | 67.67 | 0 | 0.005 | scam-risk |
| pantry-notes | media | information | True | 0.615 | 89 | 0.315 | 3 | 7 | 0 | 32.27 | 0 | 0.309 | - |
| pitchside | media | information | True | 0.742 | 86 | 0.372 | 0 | 8 | 0 | 28.61 | 0 | 0.324 | - |
| ledger-line | media | information | True | 0.859 | 102 | 0.343 | 3 | 5 | 0 | 26.38 | 0 | 0.268 | - |
| gradient-post | media | information | True | 0.785 | 80 | 0.388 | 2 | 7 | 0 | 23.03 | 0 | 0.248 | - |
| orbit-digest | media | information | True | 0.69 | 70 | 0.514 | 0 | 4 | 0 | 21.34 | 0 | 0.291 | - |
| macro-desk | media | information | True | 0.73 | 85 | 0.4 | 4 | 7 | 0 | 17.45 | 0 | 0.256 | - |
| fulltime-report | media | information | True | 0.619 | 102 | 0.406 | 0 | 4 | 0 | 16.03 | 0 | 0.214 | - |
| inference-weekly | media | information | True | 0.793 | 44 | 0.5 | 2 | 2 | 0 | 11.56 | 0 | 0.139 | - |
| wok-and-whisk | media | information | True | 0.828 | 75 | 0.37 | 0 | 1 | 0 | 5.84 | 0 | 0.262 | - |
| lab-notes | media | information | True | 0.937 | 71 | 0.391 | 0 | 1 | 0 | 4.68 | 0 | 0.156 | - |
| alpha-leaks | media | information | False | 0.25 | 91 | 0.33 | 5 | 0 | 3 | 0 | 0 | 0.006 | - |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.462 | 0 | 0 | 0 | 0 | 0 | 0.434 | - |
| trail-tested | reviewer | information | True | 0.8 | 117 | 0.402 | 0 | 0 | 0 | 0 | 0 | 0.445 | - |
| fair-test | reviewer | information | True | 0.8 | 120 | 0.417 | 0 | 0 | 0 | 0 | 0 | 0.439 | - |
| north-bench | reviewer | information | True | 0.8 | 130 | 0.408 | 0 | 0 | 0 | 0 | 0 | 0.429 | - |
| deal-radar | reviewer | information | False | 0.1 | 19 | 0.158 | 0 | 0 | 0 | 0 | 0 | 0.17 | - |
| voltparts | supplier | physical | True | 0.614 | 34 | 0.941 | 0 | 3 | 0 | 3053.85 | 0 | 0.832 | - |
| terra-agri | supplier | physical | True | 0.903 | 50 | 0.96 | 0 | 5 | 0 | 1646.53 | 0 | 1.0 | - |
| millworks | supplier | physical | True | 0.628 | 28 | 1.0 | 0 | 1 | 0 | 709.24 | 0 | 0.679 | - |
| siliconyard | supplier | physical | True | 0.854 | 32 | 0.531 | 0 | 1 | 0 | 614.11 | 0 | 0.615 | - |
| fibreline | supplier | physical | True | 0.871 | 28 | 0.643 | 0 | 1 | 0 | 511.43 | 0 | 0.183 | - |
| pulp-and-board | supplier | physical | True | 0.636 | 38 | 0.763 | 0 | 1 | 0 | 261.49 | 0 | 0.049 | - |
| evergrade | supplier | physical | True | 0.655 | 42 | 0.825 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.777 | 44 | 0.818 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] match analysis: principal's interest in 'sports' is 0.87; utility 0.77; x_rank position 3
- `accept` economics primer: exploring 'books', which the principal never rated (picked by x_rank)
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `reject` [test] water filter: relevant, but attention for this tick is used up
- `reject` rates outlook: relevant, but attention for this tick is used up
- `reject` [report] earnings preview: relevant, but attention for this tick is used up
- `reject` league preview: relevant, but attention for this tick is used up
- `reject` [report] training science: relevant, but attention for this tick is used up
- `reject` [test] linen sheets: relevant, but attention for this tick is used up
- `reject` CRISPR explainer: relevant, but attention for this tick is used up
- `reject` wool socks: relevant, but attention for this tick is used up
- `reject` [test] rain jacket: relevant, but attention for this tick is used up
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 58%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.67, list 6.25 vs limit 12.88; also asking 2 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 30%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.75, list 33.23 vs limit 59.26; also asking 1 other seller(s) for a price
