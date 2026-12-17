# Agora agent-network simulation report

80 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 161 | 8447.63 |
| buyer-pull | 73 | 2085.83 |
| friend | 27 | 498.05 |
| reviewer | 21 | 727.87 |

Sellers approached buyers 2716 times; 0.3863 of the answered proposals were let through; 16.9 proposals per deal that began with one.
Buyers went looking 373 times (local search 295, asked producers 22, asked friends 0, asked reviewers 49, broadcast 7 intents); 5.1 lookups per deal that began with one.
Persons' needs: 81 of 86 met (0.942), 0.827 of those in the round they came up. 20 of 31 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 9 | 360 | 5067.6 |
| physical | maker -> person | 140 | 140 | 4871.0 |
| physical | maker -> reviewer | 44 | 44 | 1586.34 |
| information | media -> person | 37 | 37 | 146.51 |
| information | creator -> person | 19 | 19 | 48.71 |
| information | data -> media | 33 | 33 | 39.22 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 75, 'media': 245, 'reviewer': 106, 'creator': 116}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 69.19 | 0 | 0 | 25 | 0 | 22.99 |
| pagehouse | maker | 22 | 356.06 | 1 | 210.8 | 53 | 1 | 89.86 |
| voltmart | maker | 19 | 1167.7 | 1 | 862 | 61 | 1 | 227.2 |
| ridgeline | maker | 16 | 639.08 | 1 | 443.2 | 75 | 1 | 210.08 |
| loomworks | maker | 6 | 197.95 | 1 | 447.2 | 23 | 1 | 51.77 |
| hearth | maker | 14 | 364.42 | 0 | 0 | 46 | 0 | 114.17 |
| kettle-co | maker | 23 | 572.31 | 1 | 267.2 | 49 | 0 | 183.46 |
| inkwell | maker | 13 | 224.58 | 0 | 0 | 47 | 0 | 67.28 |
| circuitry | maker | 4 | 286.5 | 1 | 872.4 | 55 | 1 | 88.5 |
| summit-gear | maker | 24 | 1072.08 | 1 | 652.4 | 60 | 0 | 280.08 |
| roast-lab | maker | 9 | 193.94 | 0 | 0 | 34 | 0 | 55.34 |
| bindery | maker | 10 | 172.05 | 0 | 0 | 32 | 0 | 51.05 |
| ampere | maker | 4 | 287.84 | 1 | 868.4 | 56 | 1 | 95.13 |
| trailhead | maker | 13 | 628.24 | 0 | 0 | 44 | 0 | 199.24 |
| weft | maker | 2 | 67.68 | 1 | 444 | 23 | 0 | 18.18 |
| inference-weekly | media | 2 | 7.24 | 5 | 6.06 | 70 | 1 | - |
| macro-desk | media | 6 | 18.6 | 5 | 5.52 | 48 | 2 | - |
| lab-notes | media | 2 | 7.11 | 6 | 7.3 | 83 | 1 | - |
| pitchside | media | 7 | 18.24 | 2 | 2.24 | 44 | 1 | - |
| wok-and-whisk | media | 5 | 26.35 | 3 | 3.7 | 72 | 6 | - |
| gradient-post | media | 8 | 33.7 | 4 | 4.62 | 88 | 2 | - |
| ledger-line | media | 3 | 16.55 | 3 | 3.28 | 43 | 1 | - |
| orbit-digest | media | 4 | 14.52 | 5 | 6.5 | 51 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 12 | 423.76 | 72 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 18 | 664.57 | 114 | 39 | - |
| fair-test | reviewer | 0 | 0 | 12 | 430.0 | 68 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 12 | 2 | - |
| c00 | creator | 2 | 2.68 | 1 | 37.57 | 46 | 4 | - |
| c09 | creator | 0 | 0 | 3 | 139.49 | 67 | 4 | - |
| c18 | creator | 8 | 27.39 | 7 | 239.45 | 86 | 7 | - |
| c27 | creator | 9 | 16.54 | 2 | 63.8 | 41 | 4 | - |

## Supply chain (derived demand)

- input_orders: 42
- goods_lots: 9
- goods_units: 360
- goods_spend: 5067.6
- datasets_bought: 33
- data_spend: 39.22
- mean_discount_off_list: 0.1627
- quotes_compared_per_order: 2.11
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 43
- orders_by_first_touch: {'buyer-pull': 6, 'seller-push': 36}
- makers_units_sold: 182
- makers_units_unsold: 670
- makers_unsold_at_cost: 18243.42
- makers_inputs_left: 588
- makers_markdowns: 236

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 12 | 423.76 | 12 | 0.024 | 35 | 11.2 | 6 | 31 | 0.649 |
| trail-tested | True | 18 | 664.57 | 18 | 0.041 | 26 | 8.54 | 7 | 24 | 0.632 |
| fair-test | True | 12 | 430.0 | 12 | 0.04 | 32 | 16.06 | 12 | 24 | 0.611 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 5 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 48
- mean_true_quality_bought: 0.7839
- share_bought_with_test_results: 0.854
- refunded_need_purchases: 8
- bought_via_reviewer_endorsement: 22
- evidence_requests: 49

## Totals

| metric | value |
|---|---|
| gmv | 11759.38 |
| deals_completed | 282 |
| deals_refunded | 19 |
| platform_fee | 0.0 |
| escrow_fees | 63.68 |
| deals_by_escrow | {'escrow-a': 222, 'escrow-b': 60} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 58.34 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 626 |
| needs_created | 103 |
| a2a_messages | 14179 |
| intents | 7 |
| forwards | 837 |
| blocks | 52 |
| subscriptions | 210 |
| honest_proposals | 1936 |
| honest_acceptance | 0.5263 |
| reputation_vs_quality_spearman | 0.369 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 18 | 0.5592 | 0.7004 | 0.0093 | 3.48 | 1.0 | 0.0 | 5.78 | 66.78 |
| base skills only | 18 | 0.5661 | 0.6801 | 0.0201 | 3.0 | 0.891 | 0.0 | 5.11 | 59.08 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 50, 'too-expensive': 50, 'attention-budget': 549, 'disliked-category': 3, 'unsafe': 111, 'blocked': 1}; base skills only: {'disliked-category': 8, 'too-expensive': 28, 'attention-budget': 266, 'off-topic': 16, 'not-shippable': 29, 'unsafe': 53, 'low-trust': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 15 | 0.976 | 106.9 |
| subscribers | 17 | 0.967 | 29.9 |
| private | 4 | 0.8 | 10.5 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 1 / 13 / 2 / 0 | 2 | 7 | 0 | 0.7 | 60 | 39 | 2008 |
| 1 | 31 | 15 / 12 / 3 / 1 | 6 | 7 | 0 | 0.4978 | 233 | 60 | 1387 |
| 2 | 32 | 15 / 12 / 4 / 1 | 4 | 9 | 0 | 0.4653 | 208 | 56 | 1322 |
| 3 | 34 | 19 / 11 / 3 / 1 | 4 | 9 | 0 | 0.4742 | 216 | 63 | 1334 |
| 4 | 28 | 14 / 10 / 1 / 3 | 3 | 7 | 0 | 0.4643 | 227 | 61 | 1267 |
| 5 | 27 | 20 / 3 / 2 / 2 | 4 | 3 | 0 | 0.4836 | 216 | 62 | 1285 |
| 6 | 15 | 6 / 5 / 3 / 1 | 5 | 1 | 0 | 0.6949 | 59 | 60 | 718 |
| 7 | 18 | 8 / 3 / 2 / 5 | 4 | 0 | 0 | 0.7174 | 47 | 60 | 808 |
| 8 | 10 | 6 / 1 / 0 / 3 | 3 | 0 | 0 | 0.8462 | 39 | 60 | 568 |
| 9 | 28 | 25 / 1 / 1 / 1 | 3 | 1 | 0 | 0.5614 | 232 | 60 | 1271 |
| 10 | 23 | 16 / 2 / 3 / 2 | 2 | 0 | 0 | 0.4929 | 213 | 60 | 1116 |
| 11 | 20 | 16 / 0 / 3 / 1 | 2 | 0 | 0 | 0.5833 | 186 | 60 | 1095 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c18 | creator | information | True | 0.646 | 86 | 0.581 | 0 | 8 | 0 | 27.39 | 0 | 0.52 | - |
| c27 | creator | information | True | 0.862 | 41 | 0.659 | 0 | 9 | 0 | 16.54 | 0 | 0.377 | - |
| c00 | creator | information | True | 0.561 | 46 | 0.413 | 1 | 2 | 0 | 2.68 | 0 | 0.249 | - |
| c09 | creator | information | True | 0.845 | 67 | 0.299 | 0 | 0 | 0 | 0 | 0 | 0.333 | - |
| fieldwire | data | information | True | 0.751 | 35 | 0.8 | 0 | 14 | 0 | 15.73 | 0 | 0.694 | - |
| tickstream | data | information | True | 0.921 | 30 | 0.963 | 0 | 12 | 0 | 14.06 | 0 | 0.547 | - |
| signalbase | data | information | True | 0.839 | 29 | 0.913 | 0 | 7 | 0 | 9.1 | 0 | 0.351 | - |
| voltmart | maker | physical | True | 0.625 | 61 | 0.426 | 0 | 19 | 0 | 1167.7 | 0 | 0.656 | - |
| summit-gear | maker | physical | True | 0.9 | 60 | 0.7 | 0 | 24 | 0 | 1072.08 | 0 | 0.785 | - |
| ridgeline | maker | physical | True | 0.574 | 75 | 0.414 | 2 | 16 | 0 | 639.08 | 0 | 0.566 | - |
| trailhead | maker | physical | True | 0.704 | 44 | 0.683 | 1 | 13 | 0 | 628.24 | 0 | 0.504 | - |
| kettle-co | maker | physical | True | 0.9 | 49 | 0.612 | 0 | 23 | 0 | 572.31 | 0 | 0.74 | - |
| hearth | maker | physical | True | 0.622 | 46 | 0.378 | 1 | 14 | 0 | 364.42 | 0 | 0.372 | - |
| pagehouse | maker | physical | True | 0.876 | 53 | 0.745 | 0 | 22 | 0 | 356.06 | 0 | 0.608 | - |
| ampere | maker | physical | True | 0.809 | 56 | 0.308 | 2 | 4 | 0 | 287.84 | 0 | 0.501 | - |
| circuitry | maker | physical | True | 0.566 | 55 | 0.216 | 3 | 4 | 0 | 286.5 | 0 | 0.472 | - |
| inkwell | maker | physical | True | 0.717 | 47 | 0.711 | 0 | 13 | 0 | 224.58 | 0 | 0.353 | - |
| loomworks | maker | physical | True | 0.784 | 23 | 0.217 | 0 | 6 | 0 | 197.95 | 0 | 0.489 | - |
| roast-lab | maker | physical | True | 0.749 | 34 | 0.455 | 1 | 9 | 0 | 193.94 | 0 | 0.288 | - |
| bindery | maker | physical | True | 0.74 | 32 | 0.75 | 0 | 10 | 0 | 172.05 | 0 | 0.368 | - |
| beanery | maker | physical | True | 0.718 | 25 | 0.391 | 1 | 3 | 0 | 69.19 | 0 | 0.213 | - |
| weft | maker | physical | True | 0.617 | 23 | 0.136 | 2 | 2 | 0 | 67.68 | 0 | 0.412 | - |
| brandz-outlet | maker | physical | False | 0.05 | 701 | 0.022 | 20 | 2 | 19 | 67.67 | 0 | 0.003 | scam-risk |
| gradient-post | media | information | True | 0.733 | 88 | 0.391 | 4 | 8 | 0 | 33.7 | 0 | 0.334 | - |
| wok-and-whisk | media | information | True | 0.826 | 72 | 0.597 | 0 | 5 | 0 | 26.35 | 0 | 0.416 | - |
| macro-desk | media | information | True | 0.813 | 48 | 0.417 | 0 | 6 | 0 | 18.6 | 0 | 0.226 | - |
| pitchside | media | information | True | 0.764 | 44 | 0.727 | 0 | 7 | 0 | 18.24 | 0 | 0.357 | - |
| ledger-line | media | information | True | 0.709 | 43 | 0.349 | 0 | 3 | 0 | 16.55 | 0 | 0.19 | - |
| orbit-digest | media | information | True | 0.804 | 51 | 0.58 | 0 | 4 | 0 | 14.52 | 0 | 0.297 | - |
| inference-weekly | media | information | True | 0.61 | 70 | 0.414 | 1 | 2 | 0 | 7.24 | 0 | 0.218 | - |
| lab-notes | media | information | True | 0.655 | 83 | 0.325 | 4 | 2 | 0 | 7.11 | 0 | 0.183 | - |
| alpha-leaks | media | information | False | 0.25 | 67 | 0.239 | 3 | 0 | 0 | 0 | 0 | 0.039 | - |
| bench-lab | reviewer | information | True | 0.8 | 72 | 0.292 | 0 | 0 | 0 | 0 | 0 | 0.419 | - |
| trail-tested | reviewer | information | True | 0.8 | 114 | 0.535 | 0 | 0 | 0 | 0 | 0 | 0.535 | - |
| fair-test | reviewer | information | True | 0.8 | 68 | 0.309 | 0 | 0 | 0 | 0 | 0 | 0.403 | - |
| deal-radar | reviewer | information | False | 0.1 | 12 | 0.25 | 0 | 0 | 0 | 0 | 0 | 0.191 | - |
| evergrade | supplier | physical | True | 0.678 | 31 | 0.935 | 0 | 5 | 0 | 3296.63 | 0 | 1.0 | - |
| fibreline | supplier | physical | True | 0.616 | 24 | 0.667 | 0 | 3 | 0 | 1535.88 | 0 | 0.889 | - |
| millworks | supplier | physical | True | 0.778 | 29 | 1.0 | 0 | 1 | 0 | 209.75 | 0 | 0.599 | - |
| terra-agri | supplier | physical | True | 0.625 | 29 | 0.964 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 25 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.802 | 28 | 0.929 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [test] cast iron pan: principal's interest in 'home' is 0.88; utility 0.73
- `accept` [report] night train guide: principal's interest in 'travel' is 0.72; utility 0.69; recommended by a friend
- `accept` training science: principal's interest in 'sports' is 0.57; utility 0.54; recommended by a friend
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.79; utility 0.74; recommended by a friend
- `accept` agent protocol deep dive: exploring 'ai', which the principal never rated
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` [report] commodities note: relevant, but attention for this tick is used up
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` FX weekly: relevant, but attention for this tick is used up
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.83; utility 0.77; recommended by a friend
- `reject` economics primer: relevant, but attention for this tick is used up
- `reject` [report] knife skills guide: above the principal's price ceiling
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 9 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 73%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 6.15 vs limit 17.23; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 4 not reached yet, 0 open intents, acceptance so far 38%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.82, list 25.51 vs limit 53.75; also asking 1 other seller(s) for a price
