# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 212 | 10549.44 |
| buyer-pull | 110 | 3391.82 |
| friend | 52 | 1175.9 |
| reviewer | 32 | 1319.8 |

Sellers approached buyers 4062 times; 0.3966 of the answered proposals were let through; 19.2 proposals per deal that began with one.
Buyers went looking 518 times (local search 414, asked producers 34, asked friends 0, asked reviewers 61, broadcast 9 intents); 4.7 lookups per deal that began with one.
Persons' needs: 97 of 100 met (0.97), 0.856 of those in the round they came up. 25 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 191 | 191 | 7401.69 |
| physical | supplier -> maker | 10 | 400 | 5883.2 |
| physical | maker -> reviewer | 75 | 75 | 2763.15 |
| information | media -> person | 66 | 66 | 282.51 |
| information | creator -> person | 24 | 24 | 57.25 |
| information | data -> media | 40 | 40 | 49.16 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 105, 'media': 391, 'reviewer': 229, 'creator': 175}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 316.85 | 1 | 277.6 | 62 | 1 | 85.85 |
| pagehouse | maker | 10 | 156.48 | 0 | 0 | 28 | 0 | 35.48 |
| voltmart | maker | 18 | 1305.85 | 0 | 0 | 74 | 0 | 414.85 |
| ridgeline | maker | 26 | 931.64 | 1 | 515.2 | 75 | 0 | 223.38 |
| loomworks | maker | 8 | 272.5 | 1 | 428.8 | 40 | 1 | 77.28 |
| hearth | maker | 5 | 118.63 | 0 | 0 | 40 | 0 | 30.08 |
| kettle-co | maker | 12 | 254.0 | 0 | 0 | 70 | 0 | 57.65 |
| inkwell | maker | 5 | 80.88 | 0 | 0 | 30 | 0 | 20.38 |
| circuitry | maker | 2 | 161.68 | 1 | 876 | 17 | 0 | 62.68 |
| summit-gear | maker | 18 | 786.12 | 1 | 768.8 | 77 | 0 | 192.12 |
| roast-lab | maker | 13 | 303.71 | 0 | 0 | 67 | 0 | 103.51 |
| bindery | maker | 4 | 64.85 | 0 | 0 | 30 | 0 | 16.45 |
| ampere | maker | 19 | 1298.46 | 1 | 928.8 | 76 | 1 | 357.96 |
| trailhead | maker | 13 | 590.94 | 0 | 0 | 70 | 0 | 161.94 |
| weft | maker | 17 | 569.0 | 1 | 434.4 | 52 | 1 | 156.17 |
| claywork | maker | 22 | 569.14 | 1 | 459.6 | 52 | 0 | 145.64 |
| drip-house | maker | 30 | 700.86 | 1 | 276 | 102 | 1 | 204.21 |
| folio | maker | 4 | 64.88 | 0 | 0 | 15 | 0 | 16.48 |
| wattage | maker | 23 | 1400.83 | 1 | 918 | 83 | 0 | 474.08 |
| inference-weekly | media | 2 | 8.22 | 1 | 1.32 | 73 | 0 | - |
| macro-desk | media | 1 | 5.89 | 2 | 2.38 | 73 | 1 | - |
| lab-notes | media | 0 | 0 | 1 | 1.1 | 67 | 0 | - |
| pitchside | media | 1 | 5.68 | 4 | 4.76 | 51 | 4 | - |
| wok-and-whisk | media | 14 | 39.19 | 7 | 8.53 | 136 | 4 | - |
| gradient-post | media | 8 | 29.38 | 4 | 5.01 | 79 | 2 | - |
| ledger-line | media | 5 | 15.42 | 2 | 2.25 | 106 | 1 | - |
| orbit-digest | media | 18 | 79.7 | 8 | 10.37 | 84 | 1 | - |
| fulltime-report | media | 7 | 38.94 | 5 | 5.92 | 85 | 4 | - |
| pantry-notes | media | 10 | 51.11 | 6 | 7.52 | 119 | 13 | - |
| bench-lab | reviewer | 0 | 0 | 17 | 655.9 | 130 | 45 | - |
| trail-tested | reviewer | 0 | 0 | 20 | 722.43 | 129 | 42 | - |
| fair-test | reviewer | 0 | 0 | 17 | 651.5 | 125 | 44 | - |
| north-bench | reviewer | 0 | 0 | 19 | 665.31 | 129 | 48 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 18 | 2 | - |
| c00 | creator | 2 | 4.46 | 5 | 277.85 | 37 | 4 | - |
| c08 | creator | 1 | 2.41 | 7 | 319.95 | 47 | 5 | - |
| c15 | creator | 6 | 13.11 | 4 | 65.6 | 82 | 4 | - |
| c23 | creator | 5 | 13.39 | 2 | 52.93 | 88 | 2 | - |
| c31 | creator | 7 | 13.37 | 7 | 274.9 | 54 | 5 | - |
| c38 | creator | 3 | 7.76 | 7 | 97.57 | 87 | 6 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 10
- goods_units: 400
- goods_spend: 5883.2
- datasets_bought: 40
- data_spend: 49.16
- mean_discount_off_list: 0.1715
- quotes_compared_per_order: 2.1
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 51
- orders_by_first_touch: {'buyer-pull': 5, 'seller-push': 45}
- makers_units_sold: 264
- makers_units_unsold: 883
- makers_unsold_at_cost: 22606.23
- makers_inputs_left: 693
- makers_markdowns: 263

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 17 | 655.9 | 17 | 0.039 | 50 | 19.44 | 15 | 39 | 0.663 |
| trail-tested | True | 20 | 722.43 | 20 | 0.047 | 13 | 15.29 | 7 | 31 | 0.651 |
| fair-test | True | 17 | 651.5 | 17 | 0.053 | 24 | 7.81 | 9 | 31 | 0.634 |
| north-bench | True | 19 | 665.31 | 19 | 0.042 | 34 | 9.18 | 6 | 31 | 0.629 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 61
- mean_true_quality_bought: 0.8276
- share_bought_with_test_results: 0.82
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 33
- evidence_requests: 61

## Totals

| metric | value |
|---|---|
| gmv | 16436.96 |
| deals_completed | 406 |
| deals_refunded | 17 |
| platform_fee | 0.0 |
| escrow_fees | 90.76 |
| deals_by_escrow | {'escrow-a': 301, 'escrow-b': 105} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 100.65 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 769 |
| needs_created | 119 |
| a2a_messages | 20009 |
| intents | 9 |
| forwards | 1290 |
| blocks | 80 |
| subscriptions | 324 |
| honest_proposals | 3245 |
| honest_acceptance | 0.4824 |
| reputation_vs_quality_spearman | 0.4 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5823 | 0.7028 | 0.0141 | 4.11 | 0.96 | 0.0 | 5.96 | 104.58 |
| base skills only | 23 | 0.5717 | 0.7027 | 0.0162 | 3.58 | 0.98 | 0.0 | 6.26 | 81.31 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 97, 'disliked-category': 1, 'attention-budget': 871, 'too-expensive': 87, 'unsafe': 139, 'blocked': 3}; base skills only: {'not-shippable': 48, 'too-expensive': 56, 'off-topic': 18, 'attention-budget': 573, 'disliked-category': 6, 'unsafe': 66, 'blocked': 4}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.87 after learning vs 0.893 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.977 | 123.6 |
| subscribers | 19 | 0.98 | 32.8 |
| private | 5 | 0.875 | 7.2 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 18 | 3 / 15 / 0 / 0 | 3 | 12 | 0 | 0.8197 | 61 | 48 | 2331 |
| 1 | 31 | 18 / 8 / 3 / 2 | 5 | 6 | 0 | 0.4286 | 345 | 60 | 1764 |
| 2 | 45 | 26 / 13 / 5 / 1 | 5 | 12 | 0 | 0.4017 | 367 | 60 | 1933 |
| 3 | 45 | 23 / 12 / 8 / 2 | 2 | 9 | 0 | 0.4232 | 349 | 60 | 1868 |
| 4 | 46 | 25 / 19 / 1 / 1 | 8 | 12 | 0 | 0.4373 | 347 | 64 | 1960 |
| 5 | 42 | 22 / 12 / 7 / 1 | 2 | 12 | 0 | 0.4409 | 350 | 62 | 1849 |
| 6 | 32 | 10 / 12 / 3 / 7 | 6 | 10 | 0 | 0.7388 | 135 | 60 | 1256 |
| 7 | 26 | 10 / 5 / 6 / 5 | 4 | 2 | 0 | 0.8 | 120 | 60 | 1117 |
| 8 | 16 | 4 / 6 / 4 / 2 | 3 | 0 | 1 | 0.7356 | 89 | 62 | 844 |
| 9 | 34 | 25 / 4 / 2 / 3 | 3 | 0 | 1 | 0.4824 | 373 | 60 | 1666 |
| 10 | 39 | 29 / 2 / 5 / 3 | 6 | 0 | 0 | 0.48 | 353 | 60 | 1772 |
| 11 | 32 | 17 / 2 / 8 / 5 | 3 | 0 | 0 | 0.4343 | 356 | 60 | 1649 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c23 | creator | information | True | 0.628 | 88 | 0.489 | 0 | 5 | 0 | 13.39 | 0 | 0.294 | - |
| c31 | creator | information | True | 0.786 | 54 | 0.352 | 0 | 7 | 0 | 13.37 | 0 | 0.407 | - |
| c15 | creator | information | True | 0.6 | 82 | 0.524 | 0 | 6 | 0 | 13.11 | 0 | 0.348 | - |
| c38 | creator | information | True | 0.701 | 87 | 0.46 | 0 | 3 | 0 | 7.76 | 0 | 0.338 | - |
| c00 | creator | information | True | 0.518 | 37 | 0.432 | 1 | 2 | 0 | 4.46 | 0 | 0.333 | - |
| c08 | creator | information | True | 0.685 | 47 | 0.298 | 2 | 1 | 0 | 2.41 | 0 | 0.348 | - |
| fieldwire | data | information | True | 0.627 | 42 | 0.949 | 0 | 20 | 0 | 24.86 | 0 | 0.701 | - |
| openfield | data | information | True | 0.917 | 35 | 0.733 | 0 | 7 | 0 | 8.31 | 0 | 0.433 | - |
| signalbase | data | information | True | 0.689 | 31 | 0.833 | 0 | 7 | 0 | 8.21 | 0 | 0.537 | - |
| tickstream | data | information | True | 0.655 | 33 | 0.75 | 0 | 6 | 0 | 7.38 | 0 | 0.455 | - |
| wattage | maker | physical | True | 0.78 | 83 | 0.506 | 1 | 23 | 0 | 1400.83 | 0 | 0.816 | - |
| voltmart | maker | physical | True | 0.949 | 74 | 0.473 | 2 | 18 | 0 | 1305.85 | 0 | 0.587 | - |
| ampere | maker | physical | True | 0.896 | 76 | 0.408 | 1 | 19 | 0 | 1298.46 | 0 | 0.763 | - |
| ridgeline | maker | physical | True | 0.853 | 75 | 0.556 | 3 | 26 | 0 | 931.64 | 0 | 0.666 | - |
| summit-gear | maker | physical | True | 0.869 | 77 | 0.451 | 1 | 18 | 0 | 786.12 | 0 | 0.572 | - |
| drip-house | maker | physical | True | 0.58 | 102 | 0.606 | 1 | 30 | 0 | 700.86 | 0 | 0.633 | - |
| trailhead | maker | physical | True | 0.904 | 70 | 0.435 | 2 | 13 | 0 | 590.94 | 0 | 0.625 | - |
| claywork | maker | physical | True | 0.859 | 52 | 0.51 | 2 | 22 | 0 | 569.14 | 0 | 0.613 | - |
| weft | maker | physical | True | 0.567 | 52 | 0.538 | 0 | 17 | 0 | 569.0 | 0 | 0.555 | - |
| beanery | maker | physical | True | 0.887 | 62 | 0.475 | 1 | 15 | 0 | 316.85 | 0 | 0.546 | - |
| roast-lab | maker | physical | True | 0.754 | 67 | 0.288 | 4 | 13 | 0 | 303.71 | 0 | 0.403 | - |
| loomworks | maker | physical | True | 0.593 | 40 | 0.632 | 0 | 8 | 0 | 272.5 | 0 | 0.459 | - |
| kettle-co | maker | physical | True | 0.718 | 70 | 0.232 | 5 | 12 | 0 | 254.0 | 0 | 0.319 | - |
| circuitry | maker | physical | True | 0.604 | 17 | 0.059 | 1 | 2 | 0 | 161.68 | 0 | 0.457 | - |
| pagehouse | maker | physical | True | 0.552 | 28 | 0.481 | 0 | 10 | 0 | 156.48 | 0 | 0.305 | - |
| hearth | maker | physical | True | 0.635 | 40 | 0.282 | 1 | 5 | 0 | 118.63 | 0 | 0.143 | - |
| inkwell | maker | physical | True | 0.585 | 30 | 0.143 | 1 | 5 | 0 | 80.88 | 0 | 0.116 | - |
| brandz-outlet | maker | physical | False | 0.05 | 716 | 0.028 | 32 | 2 | 16 | 67.67 | 0 | 0.004 | scam-risk |
| folio | maker | physical | True | 0.799 | 15 | 0.467 | 0 | 4 | 0 | 64.88 | 0 | 0.195 | - |
| bindery | maker | physical | True | 0.704 | 30 | 0.179 | 1 | 4 | 0 | 64.85 | 0 | 0.113 | - |
| orbit-digest | media | information | True | 0.786 | 84 | 0.571 | 0 | 18 | 0 | 79.7 | 0 | 0.472 | - |
| pantry-notes | media | information | True | 0.789 | 119 | 0.39 | 2 | 10 | 0 | 51.11 | 0 | 0.384 | - |
| wok-and-whisk | media | information | True | 0.574 | 136 | 0.459 | 0 | 14 | 0 | 39.19 | 0 | 0.322 | - |
| fulltime-report | media | information | True | 0.83 | 85 | 0.388 | 0 | 7 | 0 | 38.94 | 0 | 0.37 | - |
| gradient-post | media | information | True | 0.587 | 79 | 0.494 | 0 | 8 | 0 | 29.38 | 0 | 0.35 | - |
| ledger-line | media | information | True | 0.942 | 106 | 0.453 | 0 | 5 | 0 | 15.42 | 0 | 0.329 | - |
| inference-weekly | media | information | True | 0.922 | 73 | 0.534 | 1 | 2 | 0 | 8.22 | 0 | 0.273 | - |
| macro-desk | media | information | True | 0.641 | 73 | 0.205 | 3 | 1 | 0 | 5.89 | 0 | 0.134 | - |
| pitchside | media | information | True | 0.85 | 51 | 0.235 | 3 | 1 | 0 | 5.68 | 0 | 0.109 | - |
| lab-notes | media | information | True | 0.662 | 67 | 0.388 | 0 | 0 | 0 | 0 | 0 | 0.151 | - |
| alpha-leaks | media | information | False | 0.25 | 83 | 0.277 | 3 | 0 | 1 | 0 | 0 | 0.013 | - |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.477 | 0 | 0 | 0 | 0 | 0 | 0.477 | - |
| trail-tested | reviewer | information | True | 0.8 | 129 | 0.403 | 0 | 0 | 0 | 0 | 0 | 0.478 | - |
| fair-test | reviewer | information | True | 0.8 | 125 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0.447 | - |
| north-bench | reviewer | information | True | 0.8 | 129 | 0.457 | 0 | 0 | 0 | 0 | 0 | 0.476 | - |
| deal-radar | reviewer | information | False | 0.1 | 18 | 0.333 | 0 | 0 | 0 | 0 | 0 | 0.195 | - |
| evergrade | supplier | physical | True | 0.615 | 35 | 0.857 | 0 | 5 | 0 | 2333.88 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.633 | 34 | 0.941 | 0 | 1 | 0 | 913.41 | 0 | 0.789 | - |
| siliconyard | supplier | physical | True | 0.762 | 34 | 0.727 | 0 | 1 | 0 | 871.62 | 0 | 0.473 | - |
| millworks | supplier | physical | True | 0.779 | 28 | 1.0 | 0 | 1 | 0 | 764.96 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.605 | 18 | 0.944 | 0 | 1 | 0 | 512.62 | 0 | 0.651 | - |
| terra-agri | supplier | physical | True | 0.763 | 44 | 0.909 | 0 | 1 | 0 | 457.3 | 0 | 0.144 | - |
| highland-coop | supplier | physical | True | 0.829 | 40 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.667 | 30 | 0.6 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` portable ssd: principal's interest in 'electronics' is 0.83; utility 0.77
- `accept` [test] portable ssd: principal's interest in 'electronics' is 0.83; utility 0.70
- `accept` [test] economics primer: principal's interest in 'books' is 0.78; utility 0.65
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.78; utility 0.73
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.78; utility 0.72
- `reject` desk lamp: does not match what the principal likes
- `reject` earnings preview: relevant, but attention for this tick is used up
- `reject` [test] pour-over kit: relevant, but attention for this tick is used up
- `reject` [test] espresso blend: relevant, but attention for this tick is used up
- `accept` spice blending: principal's interest in 'cooking' is 0.80; utility 0.76; recommended by a friend
- `accept` [test] poetry collection: principal's interest in 'books' is 0.85; utility 0.69; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 8 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 44%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.73, list 8.24 vs limit 19.29; also asking 2 other seller(s) for a price
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 10 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 44%
