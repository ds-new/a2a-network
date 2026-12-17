# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 224 | 7234.54 |
| buyer-pull | 0 | 0 |
| friend | 56 | 1406.2 |
| reviewer | 0 | 0 |

Sellers approached buyers 3567 times; 0.4146 of the answered proposals were let through; 15.9 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 65 of 106 met (0.613), 0.554 of those in the round they came up. 15 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 171 | 171 | 6150.64 |
| physical | supplier -> maker | 2 | 80 | 2180.4 |
| information | media -> person | 49 | 49 | 193.83 |
| information | creator -> person | 26 | 26 | 76.68 |
| information | data -> media | 32 | 32 | 39.19 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 101, 'media': 395, 'reviewer': 0, 'creator': 174}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 313.29 | 0 | 0 | 80 | 0 | 82.29 |
| pagehouse | maker | 6 | 100.12 | 0 | 0 | 60 | 0 | 27.52 |
| voltmart | maker | 18 | 1410.03 | 1 | 1236.8 | 59 | 0 | 519.03 |
| ridgeline | maker | 20 | 813.64 | 0 | 0 | 114 | 0 | 203.14 |
| loomworks | maker | 3 | 111.8 | 0 | 0 | 30 | 0 | 37.55 |
| hearth | maker | 28 | 695.89 | 0 | 0 | 105 | 0 | 226.19 |
| kettle-co | maker | 6 | 137.46 | 0 | 0 | 85 | 0 | 33.51 |
| inkwell | maker | 11 | 186.52 | 0 | 0 | 68 | 0 | 53.42 |
| circuitry | maker | 1 | 60.78 | 0 | 0 | 25 | 0 | 11.28 |
| summit-gear | maker | 9 | 404.29 | 0 | 0 | 76 | 0 | 107.29 |
| roast-lab | maker | 7 | 137.06 | 0 | 0 | 75 | 0 | 29.26 |
| bindery | maker | 6 | 107.4 | 0 | 0 | 63 | 0 | 34.8 |
| ampere | maker | 12 | 771.39 | 1 | 943.6 | 45 | 0 | 177.39 |
| trailhead | maker | 6 | 241.72 | 0 | 0 | 31 | 0 | 43.72 |
| weft | maker | 1 | 35.53 | 0 | 0 | 9 | 0 | 10.78 |
| claywork | maker | 4 | 99.42 | 0 | 0 | 59 | 0 | 22.42 |
| drip-house | maker | 5 | 120.44 | 0 | 0 | 68 | 0 | 24.19 |
| folio | maker | 8 | 138.18 | 0 | 0 | 60 | 0 | 41.38 |
| wattage | maker | 5 | 192.28 | 0 | 0 | 95 | 0 | 35.53 |
| inference-weekly | media | 6 | 22.82 | 3 | 3.56 | 89 | 0 | - |
| macro-desk | media | 4 | 15.0 | 2 | 2.45 | 89 | 0 | - |
| lab-notes | media | 7 | 20.66 | 2 | 2.29 | 103 | 0 | - |
| pitchside | media | 0 | 0 | 4 | 5.08 | 22 | 0 | - |
| wok-and-whisk | media | 3 | 12.12 | 2 | 2.51 | 73 | 0 | - |
| gradient-post | media | 11 | 36.23 | 4 | 4.35 | 89 | 0 | - |
| ledger-line | media | 0 | 0 | 1 | 1.31 | 101 | 0 | - |
| orbit-digest | media | 4 | 20.35 | 5 | 5.4 | 74 | 0 | - |
| fulltime-report | media | 5 | 18.34 | 3 | 3.95 | 62 | 0 | - |
| pantry-notes | media | 9 | 41.08 | 6 | 8.29 | 69 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fair-test | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| north-bench | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 5 | 15.24 | 3 | 81.98 | 60 | 0 | - |
| c08 | creator | 2 | 3.26 | 8 | 290.77 | 74 | 0 | - |
| c15 | creator | 1 | 3.07 | 7 | 207.58 | 64 | 0 | - |
| c23 | creator | 2 | 5.9 | 0 | 0 | 71 | 0 | - |
| c31 | creator | 8 | 20.91 | 9 | 148.55 | 17 | 0 | - |
| c38 | creator | 8 | 24.16 | 3 | 58.75 | 83 | 0 | - |

## Supply chain (derived demand)

- input_orders: 34
- goods_lots: 2
- goods_units: 80
- goods_spend: 2180.4
- datasets_bought: 32
- data_spend: 39.19
- mean_discount_off_list: 0.1875
- quotes_compared_per_order: 1.5
- production_blocked: 9
- shortages_reported: 9
- input_needs_opened: 39
- orders_by_first_touch: {'seller-push': 34}
- makers_units_sold: 171
- makers_units_unsold: 719
- makers_unsold_at_cost: 18042.2
- makers_inputs_left: 630
- makers_markdowns: 234

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 34 | 0.47 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 23 | 0.35 |
| fair-test | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 23 | 0.35 |
| north-bench | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 23 | 0.35 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 43
- mean_true_quality_bought: 0.7546
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8640.74 |
| deals_completed | 280 |
| deals_refunded | 9 |
| platform_fee | 0.0 |
| escrow_fees | 51.23 |
| deals_by_escrow | {'escrow-a': 189, 'escrow-b': 91} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 44.76 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 645 |
| needs_created | 133 |
| a2a_messages | 16128 |
| intents | 0 |
| forwards | 999 |
| blocks | 81 |
| subscriptions | 230 |
| honest_proposals | 2753 |
| honest_acceptance | 0.5216 |
| reputation_vs_quality_spearman | 0.603 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.6176 | 0.7402 | 0.0048 | 3.04 | 0.787 | 0.0 | 6.26 | 71.82 |
| base skills only | 23 | 0.6341 | 0.7334 | 0.0307 | 2.24 | 0.475 | 0.0 | 4.43 | 65.03 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 6, 'off-topic': 11, 'attention-budget': 715, 'too-expensive': 24, 'unsafe': 103}; base skills only: {'off-topic': 21, 'too-expensive': 64, 'attention-budget': 425, 'disliked-category': 4, 'unsafe': 48, 'not-shippable': 2, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.901 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.792 | 112.5 |
| subscribers | 19 | 0.622 | 21.4 |
| private | 5 | 0.0 | 9.2 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 4 / 0 / 2 / 0 | 0 | 0 | 0 | 0.875 | 40 | 48 | 2036 |
| 1 | 25 | 22 / 0 / 3 / 0 | 4 | 0 | 0 | 0.4752 | 356 | 60 | 1587 |
| 2 | 41 | 33 / 0 / 8 / 0 | 5 | 0 | 0 | 0.4639 | 335 | 60 | 1753 |
| 3 | 28 | 24 / 0 / 4 / 0 | 2 | 0 | 0 | 0.4831 | 304 | 60 | 1457 |
| 4 | 22 | 20 / 0 / 2 / 0 | 3 | 0 | 1 | 0.4857 | 320 | 60 | 1382 |
| 5 | 27 | 26 / 0 / 1 / 0 | 4 | 0 | 3 | 0.4903 | 312 | 60 | 1489 |
| 6 | 15 | 5 / 0 / 10 / 0 | 2 | 0 | 1 | 0.863 | 73 | 60 | 740 |
| 7 | 4 | 2 / 0 / 2 / 0 | 0 | 0 | 1 | 0.7632 | 38 | 60 | 457 |
| 8 | 10 | 7 / 0 / 3 / 0 | 1 | 0 | 3 | 0.9688 | 32 | 60 | 501 |
| 9 | 38 | 35 / 0 / 3 / 0 | 9 | 0 | 0 | 0.5457 | 328 | 60 | 1683 |
| 10 | 30 | 23 / 0 / 7 / 0 | 2 | 0 | 0 | 0.489 | 328 | 60 | 1554 |
| 11 | 34 | 23 / 0 / 11 / 0 | 2 | 0 | 0 | 0.5464 | 287 | 60 | 1489 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c38 | creator | information | True | 0.893 | 83 | 0.627 | 0 | 8 | 0 | 24.16 | 0 | 0.645 | - |
| c31 | creator | information | True | 0.631 | 17 | 0.824 | 0 | 8 | 0 | 20.91 | 0 | 0.53 | - |
| c00 | creator | information | True | 0.707 | 60 | 0.45 | 0 | 5 | 0 | 15.24 | 0 | 0.497 | - |
| c23 | creator | information | True | 0.79 | 71 | 0.366 | 0 | 2 | 0 | 5.9 | 0 | 0.281 | - |
| c08 | creator | information | True | 0.793 | 74 | 0.514 | 0 | 2 | 0 | 3.26 | 0 | 0.569 | - |
| c15 | creator | information | True | 0.655 | 64 | 0.266 | 2 | 1 | 0 | 3.07 | 0 | 0.485 | - |
| openfield | data | information | True | 0.877 | 35 | 0.824 | 0 | 14 | 0 | 16.28 | 0 | 0.869 | - |
| fieldwire | data | information | True | 0.886 | 27 | 0.958 | 0 | 10 | 0 | 13.33 | 0 | 0.847 | - |
| tickstream | data | information | True | 0.775 | 32 | 0.931 | 0 | 5 | 0 | 5.85 | 0 | 0.75 | - |
| signalbase | data | information | True | 0.642 | 30 | 0.92 | 0 | 3 | 0 | 3.41 | 0 | 0.42 | - |
| voltmart | maker | physical | True | 0.928 | 59 | 0.763 | 0 | 18 | 0 | 1410.03 | 0 | 0.937 | - |
| ridgeline | maker | physical | True | 0.894 | 114 | 0.557 | 2 | 20 | 0 | 813.64 | 0 | 0.895 | - |
| ampere | maker | physical | True | 0.857 | 45 | 0.614 | 1 | 12 | 0 | 771.39 | 0 | 0.993 | - |
| hearth | maker | physical | True | 0.791 | 105 | 0.654 | 0 | 28 | 0 | 695.89 | 0 | 0.965 | - |
| summit-gear | maker | physical | True | 0.657 | 76 | 0.5 | 1 | 9 | 0 | 404.29 | 0 | 0.659 | - |
| beanery | maker | physical | True | 0.827 | 80 | 0.528 | 2 | 15 | 0 | 313.29 | 0 | 0.667 | - |
| trailhead | maker | physical | True | 0.687 | 31 | 0.667 | 0 | 6 | 0 | 241.72 | 0 | 0.305 | - |
| wattage | maker | physical | True | 0.606 | 95 | 0.266 | 4 | 5 | 0 | 192.28 | 0 | 0.388 | - |
| inkwell | maker | physical | True | 0.813 | 68 | 0.554 | 3 | 11 | 0 | 186.52 | 0 | 0.666 | - |
| folio | maker | physical | True | 0.609 | 60 | 0.411 | 3 | 8 | 0 | 138.18 | 0 | 0.393 | - |
| kettle-co | maker | physical | True | 0.751 | 85 | 0.312 | 1 | 6 | 0 | 137.46 | 0 | 0.469 | - |
| roast-lab | maker | physical | True | 0.832 | 75 | 0.306 | 3 | 7 | 0 | 137.06 | 0 | 0.29 | - |
| drip-house | maker | physical | True | 0.593 | 68 | 0.303 | 3 | 5 | 0 | 120.44 | 0 | 0.228 | - |
| loomworks | maker | physical | True | 0.693 | 30 | 0.308 | 2 | 3 | 0 | 111.8 | 0 | 0.265 | - |
| bindery | maker | physical | True | 0.616 | 63 | 0.407 | 1 | 6 | 0 | 107.4 | 0 | 0.451 | - |
| pagehouse | maker | physical | True | 0.633 | 60 | 0.351 | 3 | 6 | 0 | 100.12 | 0 | 0.325 | - |
| claywork | maker | physical | True | 0.578 | 59 | 0.276 | 1 | 4 | 0 | 99.42 | 0 | 0.315 | - |
| circuitry | maker | physical | True | 0.688 | 25 | 0.56 | 0 | 1 | 0 | 60.78 | 0 | 0.079 | - |
| weft | maker | physical | True | 0.714 | 9 | 0.222 | 0 | 1 | 0 | 35.53 | 0 | 0.121 | - |
| brandz-outlet | maker | physical | False | 0.05 | 708 | 0.031 | 24 | 0 | 8 | 0 | 0 | 0.0 | scam-risk |
| pantry-notes | media | information | True | 0.847 | 69 | 0.631 | 0 | 9 | 0 | 41.08 | 0 | 0.48 | - |
| gradient-post | media | information | True | 0.812 | 89 | 0.472 | 0 | 11 | 0 | 36.23 | 0 | 0.587 | - |
| inference-weekly | media | information | True | 0.782 | 89 | 0.483 | 0 | 6 | 0 | 22.82 | 0 | 0.535 | - |
| lab-notes | media | information | True | 0.776 | 103 | 0.437 | 0 | 7 | 0 | 20.66 | 0 | 0.483 | - |
| orbit-digest | media | information | True | 0.751 | 74 | 0.392 | 3 | 4 | 0 | 20.35 | 0 | 0.358 | - |
| fulltime-report | media | information | True | 0.553 | 62 | 0.59 | 0 | 5 | 0 | 18.34 | 0 | 0.411 | - |
| macro-desk | media | information | True | 0.838 | 89 | 0.461 | 1 | 4 | 0 | 15.0 | 0 | 0.49 | - |
| wok-and-whisk | media | information | True | 0.634 | 73 | 0.616 | 0 | 3 | 0 | 12.12 | 0 | 0.477 | - |
| pitchside | media | information | True | 0.64 | 22 | 0.091 | 2 | 0 | 0 | 0 | 0 | 0.105 | - |
| ledger-line | media | information | True | 0.941 | 101 | 0.436 | 2 | 0 | 0 | 0 | 0 | 0.42 | - |
| alpha-leaks | media | information | False | 0.25 | 106 | 0.255 | 2 | 0 | 1 | 0 | 0 | 0.006 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.759 | 36 | 1.0 | 0 | 1 | 0 | 1230.62 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.831 | 30 | 0.667 | 0 | 1 | 0 | 938.88 | 0 | 0.926 | - |
| terra-agri | supplier | physical | True | 0.847 | 44 | 0.795 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.673 | 29 | 0.931 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.682 | 36 | 0.75 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.743 | 42 | 0.786 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.64 | 26 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.622 | 39 | 0.692 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` ultralight tent: principal's interest in 'outdoor' is 0.67; utility 0.64
- `accept` exoplanet roundup: principal's interest in 'science' is 0.51; utility 0.49; recommended by a friend
- `accept` [report] fusion progress recap: principal's interest in 'science' is 0.51; utility 0.47; recommended by a friend
- `accept` [report] knife skills guide: principal's interest in 'cooking' is 0.80; utility 0.76
- `accept` rain jacket: principal's interest in 'apparel' is 0.80; utility 0.74; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `reject` RL fine-tuning tricks: relevant, but attention for this tick is used up
- `reject` [report] RL fine-tuning tricks: relevant, but attention for this tick is used up
- `accept` fusion progress recap: principal's interest in 'science' is 0.53; utility 0.49; recommended by a friend
- `accept` usb-c hub: principal's interest in 'electronics' is 0.70; utility 0.42
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 9 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 54%
- `produce` books: 7 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 72%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 38.05 vs limit 83.8
