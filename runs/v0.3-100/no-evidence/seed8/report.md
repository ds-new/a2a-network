# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 265 | 13804.39 |
| buyer-pull | 146 | 4849.95 |
| friend | 60 | 1692.27 |
| reviewer | 0 | 0 |

Sellers approached buyers 4147 times; 0.3889 of the answered proposals were let through; 15.6 proposals per deal that began with one.
Buyers went looking 471 times (local search 435, asked producers 28, asked friends 0, asked reviewers 0, broadcast 8 intents); 3.2 lookups per deal that began with one.
Persons' needs: 109 of 110 met (0.991), 0.817 of those in the round they came up. 28 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 255 | 255 | 9163.06 |
| physical | supplier -> maker | 14 | 560 | 7854.0 |
| physical | maker -> reviewer | 85 | 85 | 2996.33 |
| information | media -> person | 50 | 50 | 216.88 |
| information | creator -> person | 26 | 26 | 66.84 |
| information | data -> media | 41 | 41 | 49.5 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 102, 'media': 328, 'reviewer': 235, 'creator': 143}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 20 | 461.62 | 1 | 264.8 | 61 | 1 | 155.4 |
| pagehouse | maker | 6 | 105.55 | 0 | 0 | 62 | 0 | 32.95 |
| voltmart | maker | 18 | 1278.55 | 1 | 1200.4 | 61 | 0 | 387.55 |
| ridgeline | maker | 38 | 1525.54 | 1 | 435.2 | 115 | 1 | 436.54 |
| loomworks | maker | 11 | 389.52 | 0 | 0 | 35 | 0 | 117.27 |
| hearth | maker | 38 | 1040.06 | 1 | 381.6 | 100 | 0 | 351.87 |
| kettle-co | maker | 25 | 564.26 | 0 | 0 | 74 | 0 | 144.61 |
| inkwell | maker | 11 | 189.44 | 1 | 240 | 57 | 1 | 56.34 |
| circuitry | maker | 6 | 437.52 | 1 | 916 | 37 | 0 | 140.52 |
| summit-gear | maker | 28 | 1270.31 | 1 | 655.6 | 89 | 0 | 351.14 |
| roast-lab | maker | 16 | 345.81 | 0 | 0 | 76 | 0 | 99.41 |
| bindery | maker | 19 | 319.95 | 1 | 278.4 | 67 | 0 | 90.05 |
| ampere | maker | 18 | 1162.64 | 1 | 1236.8 | 54 | 0 | 271.64 |
| trailhead | maker | 11 | 483.12 | 1 | 737.6 | 28 | 0 | 120.12 |
| weft | maker | 2 | 68.95 | 1 | 434.8 | 11 | 1 | 19.45 |
| claywork | maker | 19 | 520.89 | 1 | 440 | 75 | 0 | 155.14 |
| drip-house | maker | 13 | 324.36 | 1 | 392.8 | 70 | 0 | 89.51 |
| folio | maker | 19 | 335.93 | 1 | 240 | 74 | 1 | 106.03 |
| wattage | maker | 20 | 1150.76 | 0 | 0 | 56 | 0 | 342.26 |
| inference-weekly | media | 7 | 25.86 | 6 | 7.17 | 76 | 1 | - |
| macro-desk | media | 7 | 27.55 | 3 | 3.59 | 99 | 2 | - |
| lab-notes | media | 1 | 4.28 | 4 | 4.67 | 91 | 1 | - |
| pitchside | media | 0 | 0 | 5 | 5.94 | 24 | 3 | - |
| wok-and-whisk | media | 1 | 3.17 | 1 | 1.18 | 77 | 0 | - |
| gradient-post | media | 5 | 22.84 | 5 | 5.93 | 86 | 1 | - |
| ledger-line | media | 5 | 24.66 | 4 | 4.9 | 95 | 4 | - |
| orbit-digest | media | 2 | 10.17 | 4 | 4.38 | 81 | 1 | - |
| fulltime-report | media | 10 | 36.63 | 5 | 6.38 | 82 | 2 | - |
| pantry-notes | media | 12 | 54.02 | 4 | 5.36 | 66 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 21 | 779.24 | 130 | 40 | - |
| trail-tested | reviewer | 0 | 0 | 21 | 691.43 | 132 | 50 | - |
| fair-test | reviewer | 0 | 0 | 20 | 720.09 | 132 | 47 | - |
| north-bench | reviewer | 0 | 0 | 21 | 737.56 | 130 | 50 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 3 | 9.2 | 9 | 324.59 | 66 | 5 | - |
| c08 | creator | 7 | 10.61 | 10 | 163.25 | 78 | 5 | - |
| c15 | creator | 2 | 6.14 | 10 | 392.81 | 67 | 3 | - |
| c23 | creator | 0 | 0 | 2 | 5.47 | 73 | 2 | - |
| c31 | creator | 7 | 18.27 | 12 | 312.28 | 24 | 8 | - |
| c38 | creator | 7 | 20.5 | 11 | 194.13 | 84 | 4 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 14
- goods_units: 560
- goods_spend: 7854.0
- datasets_bought: 41
- data_spend: 49.5
- mean_discount_off_list: 0.178
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 55
- orders_by_first_touch: {'seller-push': 54, 'buyer-pull': 1}
- makers_units_sold: 338
- makers_units_unsold: 827
- makers_unsold_at_cost: 21398.58
- makers_inputs_left: 835
- makers_markdowns: 214

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 21 | 779.24 | 21 | 0.035 | 0 | 0 | 0 | 34 | 0.629 |
| trail-tested | True | 21 | 691.43 | 21 | 0.032 | 0 | 0 | 0 | 23 | 0.587 |
| fair-test | True | 20 | 720.09 | 20 | 0.026 | 0 | 0 | 0 | 23 | 0.601 |
| north-bench | True | 21 | 737.56 | 21 | 0.037 | 0 | 0 | 0 | 23 | 0.607 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 63
- mean_true_quality_bought: 0.7342
- share_bought_with_test_results: 0.714
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 20346.61 |
| deals_completed | 471 |
| deals_refunded | 20 |
| platform_fee | 0.0 |
| escrow_fees | 112.66 |
| deals_by_escrow | {'escrow-a': 343, 'escrow-b': 128} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 53.77 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 740 |
| needs_created | 133 |
| a2a_messages | 21160 |
| intents | 8 |
| forwards | 1263 |
| blocks | 82 |
| subscriptions | 338 |
| honest_proposals | 3299 |
| honest_acceptance | 0.474 |
| reputation_vs_quality_spearman | 0.284 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5662 | 0.6834 | 0.0112 | 4.19 | 1.0 | 0.0 | 7.83 | 91.64 |
| base skills only | 23 | 0.5665 | 0.6984 | 0.0174 | 3.54 | 0.981 | 0.0 | 6.57 | 84.34 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 2, 'off-topic': 44, 'too-expensive': 117, 'unsafe': 167, 'attention-budget': 978, 'blocked': 3}; base skills only: {'off-topic': 13, 'too-expensive': 69, 'not-shippable': 23, 'attention-budget': 605, 'disliked-category': 4, 'unsafe': 37, 'blocked': 2, 'low-trust': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.895 after learning vs 0.901 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.981 | 126.8 |
| subscribers | 19 | 1.0 | 31.8 |
| private | 5 | 1.0 | 5.4 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 26 | 5 / 19 / 2 / 0 | 0 | 13 | 0 | 0.875 | 40 | 48 | 2403 |
| 1 | 27 | 20 / 5 / 2 / 0 | 4 | 5 | 0 | 0.3825 | 409 | 60 | 1813 |
| 2 | 55 | 30 / 18 / 7 / 0 | 7 | 12 | 0 | 0.3832 | 379 | 60 | 2067 |
| 3 | 48 | 29 / 16 / 3 / 0 | 3 | 12 | 0 | 0.4315 | 341 | 61 | 1884 |
| 4 | 51 | 28 / 16 / 7 / 0 | 4 | 11 | 0 | 0.4218 | 362 | 63 | 2034 |
| 5 | 37 | 21 / 13 / 3 / 0 | 2 | 10 | 0 | 0.4199 | 335 | 61 | 1708 |
| 6 | 39 | 13 / 18 / 8 / 0 | 7 | 10 | 0 | 0.7258 | 126 | 60 | 1323 |
| 7 | 38 | 11 / 20 / 7 / 0 | 7 | 11 | 0 | 0.7196 | 107 | 62 | 1264 |
| 8 | 27 | 16 / 6 / 5 / 0 | 4 | 1 | 0 | 0.7364 | 111 | 61 | 1078 |
| 9 | 41 | 28 / 5 / 8 / 0 | 3 | 0 | 0 | 0.4852 | 375 | 60 | 1947 |
| 10 | 41 | 32 / 2 / 7 / 0 | 9 | 0 | 0 | 0.4654 | 366 | 60 | 1836 |
| 11 | 41 | 32 / 8 / 1 / 0 | 5 | 0 | 0 | 0.5248 | 348 | 60 | 1803 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c38 | creator | information | True | 0.893 | 84 | 0.512 | 0 | 7 | 0 | 20.5 | 0 | 0.479 | - |
| c31 | creator | information | True | 0.631 | 24 | 0.5 | 0 | 7 | 0 | 18.27 | 0 | 0.396 | - |
| c08 | creator | information | True | 0.793 | 78 | 0.5 | 0 | 7 | 0 | 10.61 | 0 | 0.489 | - |
| c00 | creator | information | True | 0.707 | 66 | 0.333 | 0 | 3 | 0 | 9.2 | 0 | 0.414 | - |
| c15 | creator | information | True | 0.655 | 67 | 0.164 | 4 | 2 | 0 | 6.14 | 0 | 0.371 | - |
| c23 | creator | information | True | 0.79 | 73 | 0.219 | 2 | 0 | 0 | 0 | 0 | 0.129 | - |
| openfield | data | information | True | 0.877 | 38 | 0.892 | 0 | 19 | 0 | 22.16 | 0 | 0.719 | - |
| fieldwire | data | information | True | 0.886 | 27 | 0.958 | 0 | 9 | 0 | 11.72 | 0 | 0.639 | - |
| signalbase | data | information | True | 0.642 | 30 | 0.897 | 0 | 9 | 0 | 10.37 | 0 | 0.64 | - |
| tickstream | data | information | True | 0.775 | 32 | 0.8 | 0 | 4 | 0 | 4.84 | 0 | 0.489 | - |
| ridgeline | maker | physical | True | 0.894 | 115 | 0.393 | 1 | 38 | 0 | 1525.54 | 0 | 0.885 | - |
| voltmart | maker | physical | True | 0.928 | 61 | 0.617 | 0 | 18 | 0 | 1278.55 | 0 | 0.709 | - |
| summit-gear | maker | physical | True | 0.657 | 89 | 0.529 | 1 | 28 | 0 | 1270.31 | 0 | 0.751 | - |
| ampere | maker | physical | True | 0.857 | 54 | 0.5 | 2 | 18 | 0 | 1162.64 | 0 | 0.691 | - |
| wattage | maker | physical | True | 0.606 | 56 | 0.429 | 1 | 20 | 0 | 1150.76 | 0 | 0.576 | - |
| hearth | maker | physical | True | 0.791 | 100 | 0.622 | 0 | 38 | 0 | 1040.06 | 0 | 0.791 | - |
| kettle-co | maker | physical | True | 0.751 | 74 | 0.437 | 3 | 25 | 0 | 564.26 | 0 | 0.613 | - |
| claywork | maker | physical | True | 0.578 | 75 | 0.493 | 1 | 19 | 0 | 520.89 | 0 | 0.66 | - |
| trailhead | maker | physical | True | 0.687 | 28 | 0.571 | 0 | 11 | 0 | 483.12 | 0 | 0.522 | - |
| beanery | maker | physical | True | 0.827 | 61 | 0.625 | 0 | 20 | 0 | 461.62 | 0 | 0.664 | - |
| circuitry | maker | physical | True | 0.688 | 37 | 0.611 | 1 | 6 | 0 | 437.52 | 0 | 0.611 | - |
| loomworks | maker | physical | True | 0.693 | 35 | 0.394 | 1 | 11 | 0 | 389.52 | 0 | 0.402 | - |
| roast-lab | maker | physical | True | 0.832 | 76 | 0.542 | 2 | 16 | 0 | 345.81 | 0 | 0.349 | - |
| folio | maker | physical | True | 0.609 | 74 | 0.514 | 2 | 19 | 0 | 335.93 | 0 | 0.544 | - |
| drip-house | maker | physical | True | 0.593 | 70 | 0.188 | 1 | 13 | 0 | 324.36 | 0 | 0.388 | - |
| bindery | maker | physical | True | 0.616 | 67 | 0.515 | 0 | 19 | 0 | 319.95 | 0 | 0.575 | - |
| inkwell | maker | physical | True | 0.813 | 57 | 0.25 | 3 | 11 | 0 | 189.44 | 0 | 0.518 | - |
| pagehouse | maker | physical | True | 0.633 | 62 | 0.246 | 1 | 6 | 0 | 105.55 | 0 | 0.231 | - |
| weft | maker | physical | True | 0.714 | 11 | 0.2 | 0 | 2 | 0 | 68.95 | 0 | 0.421 | - |
| brandz-outlet | maker | physical | False | 0.05 | 716 | 0.023 | 35 | 2 | 19 | 67.67 | 0 | 0.003 | scam-risk |
| pantry-notes | media | information | True | 0.847 | 66 | 0.409 | 3 | 12 | 0 | 54.02 | 0 | 0.438 | - |
| fulltime-report | media | information | True | 0.553 | 82 | 0.561 | 0 | 10 | 0 | 36.63 | 0 | 0.472 | - |
| macro-desk | media | information | True | 0.838 | 99 | 0.414 | 0 | 7 | 0 | 27.55 | 0 | 0.451 | - |
| inference-weekly | media | information | True | 0.782 | 76 | 0.351 | 4 | 7 | 0 | 25.86 | 0 | 0.299 | - |
| ledger-line | media | information | True | 0.941 | 95 | 0.389 | 1 | 5 | 0 | 24.66 | 0 | 0.403 | - |
| gradient-post | media | information | True | 0.812 | 86 | 0.256 | 1 | 5 | 0 | 22.84 | 0 | 0.305 | - |
| orbit-digest | media | information | True | 0.751 | 81 | 0.272 | 4 | 2 | 0 | 10.17 | 0 | 0.199 | - |
| lab-notes | media | information | True | 0.776 | 91 | 0.264 | 0 | 1 | 0 | 4.28 | 0 | 0.189 | - |
| wok-and-whisk | media | information | True | 0.634 | 77 | 0.584 | 0 | 1 | 0 | 3.17 | 0 | 0.263 | - |
| pitchside | media | information | True | 0.64 | 24 | 0.208 | 1 | 0 | 0 | 0 | 0 | 0.088 | - |
| alpha-leaks | media | information | False | 0.25 | 123 | 0.27 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.492 | 0 | 0 | 0 | 0 | 0 | 0.547 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.485 | 0 | 0 | 0 | 0 | 0 | 0.54 | - |
| fair-test | reviewer | information | True | 0.8 | 132 | 0.447 | 0 | 0 | 0 | 0 | 0 | 0.543 | - |
| north-bench | reviewer | information | True | 0.8 | 130 | 0.354 | 0 | 0 | 0 | 0 | 0 | 0.504 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.222 | 0 | 0 | 0 | 0 | 0 | 0.208 | - |
| voltparts | supplier | physical | True | 0.759 | 36 | 0.971 | 0 | 2 | 0 | 2425.02 | 0 | 0.15 | - |
| millworks | supplier | physical | True | 0.673 | 29 | 0.931 | 0 | 5 | 0 | 1620.26 | 0 | 1.0 | - |
| fibreline | supplier | physical | True | 0.64 | 26 | 0.923 | 0 | 2 | 0 | 1386.23 | 0 | 0.791 | - |
| siliconyard | supplier | physical | True | 0.831 | 30 | 0.7 | 0 | 1 | 0 | 911.42 | 0 | 0.613 | - |
| pulp-and-board | supplier | physical | True | 0.622 | 39 | 0.615 | 0 | 2 | 0 | 770.53 | 0 | 0.781 | - |
| terra-agri | supplier | physical | True | 0.847 | 39 | 0.892 | 0 | 1 | 0 | 437.8 | 0 | 0.632 | - |
| highland-coop | supplier | physical | True | 0.743 | 42 | 0.762 | 0 | 1 | 0 | 263.48 | 0 | 0.658 | - |
| evergrade | supplier | physical | True | 0.682 | 36 | 0.743 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` ceramic mug set: principal's interest in 'home' is 0.75; utility 0.70
- `accept` battery chemistry: principal's interest in 'science' is 0.62; utility 0.50
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` earnings preview: relevant, but attention for this tick is used up
- `reject` [report] rates outlook: relevant, but attention for this tick is used up
- `reject` [test] single-origin beans: relevant, but attention for this tick is used up
- `reject` [test] ceramic mug set: relevant, but attention for this tick is used up
- `reject` [report] GPU market weekly: relevant, but attention for this tick is used up
- `reject` linen sheets: relevant, but attention for this tick is used up
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.79; utility 0.73
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.79; utility 0.73
- `accept` [test] ceramic mug set: principal's interest in 'home' is 0.73; utility 0.62
- `produce` coffee: 10 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 63%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.67, list 7.76 vs limit 19.16; also asking 2 other seller(s) for a price
- `produce` books: 7 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 53%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 36.94 vs limit 61.41
