# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 237 | 12183.87 |
| buyer-pull | 155 | 5151.74 |
| friend | 58 | 1128.43 |
| reviewer | 0 | 0 |

Sellers approached buyers 4142 times; 0.3968 of the answered proposals were let through; 17.5 proposals per deal that began with one.
Buyers went looking 478 times (local search 441, asked producers 28, asked friends 0, asked reviewers 0, broadcast 9 intents); 3.1 lookups per deal that began with one.
Persons' needs: 122 of 125 met (0.976), 0.844 of those in the round they came up. 27 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 229 | 229 | 8463.26 |
| physical | supplier -> maker | 13 | 520 | 6861.6 |
| physical | maker -> reviewer | 72 | 72 | 2753.82 |
| information | media -> person | 59 | 59 | 249.42 |
| information | creator -> person | 38 | 38 | 88.83 |
| information | data -> media | 39 | 39 | 47.11 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 105, 'media': 404, 'reviewer': 199, 'creator': 182}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 12 | 267.66 | 0 | 0 | 51 | 0 | 82.86 |
| pagehouse | maker | 15 | 238.51 | 1 | 220.4 | 37 | 1 | 57.01 |
| voltmart | maker | 20 | 1555.33 | 1 | 1064 | 90 | 0 | 566.13 |
| ridgeline | maker | 17 | 637.12 | 1 | 515.2 | 71 | 0 | 166.87 |
| loomworks | maker | 16 | 533.84 | 1 | 428.8 | 37 | 1 | 140.62 |
| hearth | maker | 11 | 262.59 | 0 | 0 | 36 | 0 | 70.09 |
| kettle-co | maker | 9 | 206.23 | 0 | 0 | 64 | 0 | 52.23 |
| inkwell | maker | 14 | 235.75 | 1 | 220 | 45 | 0 | 66.35 |
| circuitry | maker | 3 | 240.0 | 1 | 876.4 | 29 | 0 | 91.5 |
| summit-gear | maker | 19 | 832.67 | 1 | 746.4 | 79 | 0 | 205.67 |
| roast-lab | maker | 19 | 439.4 | 0 | 0 | 65 | 0 | 146.8 |
| bindery | maker | 6 | 101.58 | 1 | 220.4 | 29 | 0 | 28.98 |
| ampere | maker | 15 | 1024.23 | 0 | 0 | 76 | 0 | 281.73 |
| trailhead | maker | 20 | 910.09 | 0 | 0 | 71 | 0 | 250.09 |
| weft | maker | 16 | 534.89 | 1 | 428.8 | 54 | 1 | 147.23 |
| claywork | maker | 23 | 602.15 | 1 | 473.6 | 57 | 0 | 159.4 |
| drip-house | maker | 36 | 835.48 | 2 | 749.6 | 106 | 1 | 219.48 |
| folio | maker | 4 | 62.37 | 0 | 0 | 14 | 0 | 13.97 |
| wattage | maker | 24 | 1535.51 | 1 | 918 | 78 | 0 | 529.01 |
| inference-weekly | media | 4 | 16.37 | 2 | 2.41 | 66 | 0 | - |
| macro-desk | media | 6 | 34.73 | 4 | 4.54 | 87 | 9 | - |
| lab-notes | media | 2 | 8.88 | 2 | 2.39 | 84 | 0 | - |
| pitchside | media | 0 | 0 | 3 | 3.6 | 55 | 3 | - |
| wok-and-whisk | media | 7 | 18.55 | 5 | 6.21 | 106 | 2 | - |
| gradient-post | media | 15 | 50.69 | 5 | 5.85 | 111 | 3 | - |
| ledger-line | media | 6 | 17.89 | 3 | 3.44 | 114 | 2 | - |
| orbit-digest | media | 8 | 35.44 | 6 | 7.55 | 84 | 1 | - |
| fulltime-report | media | 6 | 31.54 | 3 | 3.6 | 88 | 1 | - |
| pantry-notes | media | 5 | 26.37 | 6 | 7.52 | 118 | 6 | - |
| bench-lab | reviewer | 0 | 0 | 16 | 661.63 | 130 | 48 | - |
| trail-tested | reviewer | 0 | 0 | 18 | 677.29 | 128 | 44 | - |
| fair-test | reviewer | 0 | 0 | 17 | 681.03 | 125 | 42 | - |
| north-bench | reviewer | 0 | 0 | 19 | 665.86 | 131 | 47 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 18 | 2 | - |
| c00 | creator | 5 | 10.98 | 11 | 362.47 | 41 | 6 | - |
| c08 | creator | 5 | 11.55 | 10 | 357.49 | 55 | 5 | - |
| c15 | creator | 7 | 15.37 | 4 | 125.79 | 79 | 3 | - |
| c23 | creator | 6 | 15.33 | 5 | 150.28 | 81 | 3 | - |
| c31 | creator | 12 | 22.95 | 8 | 194.8 | 60 | 6 | - |
| c38 | creator | 3 | 8.05 | 10 | 329.11 | 88 | 5 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 13
- goods_units: 520
- goods_spend: 6861.6
- datasets_bought: 39
- data_spend: 47.11
- mean_discount_off_list: 0.1781
- quotes_compared_per_order: 1.69
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 54
- orders_by_first_touch: {'buyer-pull': 4, 'seller-push': 48}
- makers_units_sold: 299
- makers_units_unsold: 880
- makers_unsold_at_cost: 22320.27
- makers_inputs_left: 781
- makers_markdowns: 252

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 16 | 661.63 | 16 | 0.039 | 0 | 0 | 0 | 39 | 0.668 |
| trail-tested | True | 18 | 677.29 | 18 | 0.049 | 0 | 0 | 0 | 31 | 0.617 |
| fair-test | True | 17 | 681.03 | 17 | 0.059 | 0 | 0 | 0 | 31 | 0.612 |
| north-bench | True | 19 | 665.86 | 19 | 0.042 | 0 | 0 | 0 | 31 | 0.626 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 78
- mean_true_quality_bought: 0.7488
- share_bought_with_test_results: 0.795
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 18464.04 |
| deals_completed | 450 |
| deals_refunded | 16 |
| platform_fee | 0.0 |
| escrow_fees | 101.35 |
| deals_by_escrow | {'escrow-a': 339, 'escrow-b': 111} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 40.91 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 758 |
| needs_created | 146 |
| a2a_messages | 20950 |
| intents | 9 |
| forwards | 1296 |
| blocks | 72 |
| subscriptions | 338 |
| honest_proposals | 3323 |
| honest_acceptance | 0.4824 |
| reputation_vs_quality_spearman | 0.349 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5789 | 0.6918 | 0.0112 | 4.22 | 0.969 | 0.0 | 7.35 | 108.43 |
| base skills only | 23 | 0.5675 | 0.6876 | 0.0135 | 3.75 | 0.984 | 0.0 | 6.83 | 86.22 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 90, 'disliked-category': 1, 'attention-budget': 1013, 'too-expensive': 106, 'unsafe': 200, 'blocked': 4}; base skills only: {'not-shippable': 84, 'too-expensive': 55, 'off-topic': 20, 'attention-budget': 583, 'disliked-category': 6, 'unsafe': 63, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.875 after learning vs 0.893 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 1.0 | 124.4 |
| subscribers | 19 | 0.946 | 35.5 |
| private | 5 | 1.0 | 7.4 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 18 | 3 / 15 / 0 / 0 | 3 | 12 | 0 | 0.8197 | 61 | 48 | 2325 |
| 1 | 28 | 17 / 9 / 2 / 0 | 5 | 6 | 0 | 0.4243 | 345 | 60 | 1715 |
| 2 | 42 | 23 / 15 / 4 / 0 | 5 | 12 | 0 | 0.4056 | 366 | 60 | 1882 |
| 3 | 56 | 23 / 27 / 6 / 0 | 2 | 11 | 0 | 0.4211 | 346 | 61 | 2046 |
| 4 | 47 | 27 / 16 / 4 / 0 | 6 | 12 | 0 | 0.45 | 355 | 63 | 1984 |
| 5 | 48 | 31 / 13 / 4 / 0 | 4 | 10 | 0 | 0.4334 | 360 | 62 | 2023 |
| 6 | 45 | 19 / 14 / 12 / 0 | 9 | 8 | 0 | 0.7535 | 145 | 60 | 1392 |
| 7 | 39 | 12 / 22 / 5 / 0 | 9 | 1 | 0 | 0.7398 | 128 | 61 | 1381 |
| 8 | 17 | 5 / 9 / 3 / 0 | 1 | 0 | 0 | 0.6703 | 91 | 61 | 886 |
| 9 | 45 | 29 / 8 / 8 / 0 | 2 | 0 | 0 | 0.4637 | 390 | 60 | 1911 |
| 10 | 33 | 23 / 3 / 7 / 0 | 2 | 0 | 1 | 0.447 | 391 | 60 | 1709 |
| 11 | 32 | 25 / 4 / 3 / 0 | 4 | 0 | 1 | 0.5103 | 345 | 60 | 1696 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c31 | creator | information | True | 0.786 | 60 | 0.39 | 1 | 12 | 0 | 22.95 | 0 | 0.447 | - |
| c15 | creator | information | True | 0.6 | 79 | 0.538 | 0 | 7 | 0 | 15.37 | 0 | 0.398 | - |
| c23 | creator | information | True | 0.628 | 81 | 0.321 | 0 | 6 | 0 | 15.33 | 0 | 0.385 | - |
| c08 | creator | information | True | 0.685 | 55 | 0.473 | 0 | 5 | 0 | 11.55 | 0 | 0.428 | - |
| c00 | creator | information | True | 0.518 | 41 | 0.585 | 0 | 5 | 0 | 10.98 | 0 | 0.375 | - |
| c38 | creator | information | True | 0.701 | 88 | 0.471 | 0 | 3 | 0 | 8.05 | 0 | 0.461 | - |
| fieldwire | data | information | True | 0.627 | 42 | 0.949 | 0 | 18 | 0 | 22.22 | 0 | 0.746 | - |
| signalbase | data | information | True | 0.689 | 30 | 0.9 | 0 | 10 | 0 | 11.14 | 0 | 0.649 | - |
| tickstream | data | information | True | 0.655 | 33 | 0.714 | 0 | 7 | 0 | 8.5 | 0 | 0.565 | - |
| openfield | data | information | True | 0.917 | 35 | 0.7 | 0 | 4 | 0 | 4.86 | 0 | 0.453 | - |
| voltmart | maker | physical | True | 0.949 | 90 | 0.472 | 3 | 20 | 0 | 1555.33 | 0 | 0.806 | - |
| wattage | maker | physical | True | 0.78 | 78 | 0.446 | 1 | 24 | 0 | 1535.51 | 0 | 0.827 | - |
| ampere | maker | physical | True | 0.896 | 76 | 0.411 | 1 | 15 | 0 | 1024.23 | 0 | 0.667 | - |
| trailhead | maker | physical | True | 0.904 | 71 | 0.565 | 1 | 20 | 0 | 910.09 | 0 | 0.674 | - |
| drip-house | maker | physical | True | 0.58 | 106 | 0.534 | 0 | 36 | 0 | 835.48 | 0 | 0.742 | - |
| summit-gear | maker | physical | True | 0.869 | 79 | 0.532 | 1 | 19 | 0 | 832.67 | 0 | 0.681 | - |
| ridgeline | maker | physical | True | 0.853 | 71 | 0.515 | 2 | 17 | 0 | 637.12 | 0 | 0.636 | - |
| claywork | maker | physical | True | 0.859 | 57 | 0.518 | 1 | 23 | 0 | 602.15 | 0 | 0.646 | - |
| weft | maker | physical | True | 0.567 | 54 | 0.537 | 0 | 16 | 0 | 534.89 | 0 | 0.617 | - |
| loomworks | maker | physical | True | 0.593 | 37 | 0.657 | 0 | 16 | 0 | 533.84 | 0 | 0.549 | - |
| roast-lab | maker | physical | True | 0.754 | 65 | 0.477 | 1 | 19 | 0 | 439.4 | 0 | 0.54 | - |
| beanery | maker | physical | True | 0.887 | 51 | 0.4 | 2 | 12 | 0 | 267.66 | 0 | 0.475 | - |
| hearth | maker | physical | True | 0.635 | 36 | 0.324 | 2 | 11 | 0 | 262.59 | 0 | 0.36 | - |
| circuitry | maker | physical | True | 0.604 | 29 | 0.25 | 2 | 3 | 0 | 240.0 | 0 | 0.49 | - |
| pagehouse | maker | physical | True | 0.552 | 37 | 0.629 | 1 | 15 | 0 | 238.51 | 0 | 0.346 | - |
| inkwell | maker | physical | True | 0.585 | 45 | 0.545 | 0 | 14 | 0 | 235.75 | 0 | 0.495 | - |
| kettle-co | maker | physical | True | 0.718 | 64 | 0.197 | 4 | 9 | 0 | 206.23 | 0 | 0.269 | - |
| bindery | maker | physical | True | 0.704 | 29 | 0.231 | 2 | 6 | 0 | 101.58 | 0 | 0.387 | - |
| brandz-outlet | maker | physical | False | 0.05 | 716 | 0.027 | 32 | 2 | 16 | 67.67 | 0 | 0.004 | scam-risk |
| folio | maker | physical | True | 0.799 | 14 | 0.143 | 1 | 4 | 0 | 62.37 | 0 | 0.13 | - |
| gradient-post | media | information | True | 0.587 | 111 | 0.477 | 0 | 15 | 0 | 50.69 | 0 | 0.39 | - |
| orbit-digest | media | information | True | 0.786 | 84 | 0.536 | 0 | 8 | 0 | 35.44 | 0 | 0.427 | - |
| macro-desk | media | information | True | 0.641 | 87 | 0.356 | 1 | 6 | 0 | 34.73 | 0 | 0.308 | - |
| fulltime-report | media | information | True | 0.83 | 88 | 0.307 | 1 | 6 | 0 | 31.54 | 0 | 0.404 | - |
| pantry-notes | media | information | True | 0.789 | 118 | 0.374 | 2 | 5 | 0 | 26.37 | 0 | 0.375 | - |
| wok-and-whisk | media | information | True | 0.574 | 106 | 0.415 | 1 | 7 | 0 | 18.55 | 0 | 0.218 | - |
| ledger-line | media | information | True | 0.942 | 114 | 0.482 | 0 | 6 | 0 | 17.89 | 0 | 0.423 | - |
| inference-weekly | media | information | True | 0.922 | 66 | 0.591 | 0 | 4 | 0 | 16.37 | 0 | 0.281 | - |
| lab-notes | media | information | True | 0.662 | 84 | 0.476 | 0 | 2 | 0 | 8.88 | 0 | 0.27 | - |
| pitchside | media | information | True | 0.85 | 55 | 0.127 | 1 | 0 | 0 | 0 | 0 | 0.086 | - |
| alpha-leaks | media | information | False | 0.25 | 85 | 0.235 | 1 | 0 | 0 | 0 | 0 | 0.058 | - |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.362 | 0 | 0 | 0 | 0 | 0 | 0.511 | - |
| trail-tested | reviewer | information | True | 0.8 | 128 | 0.406 | 0 | 0 | 0 | 0 | 0 | 0.49 | - |
| fair-test | reviewer | information | True | 0.8 | 125 | 0.344 | 0 | 0 | 0 | 0 | 0 | 0.477 | - |
| north-bench | reviewer | information | True | 0.8 | 131 | 0.389 | 1 | 0 | 0 | 0 | 0 | 0.479 | - |
| deal-radar | reviewer | information | False | 0.1 | 18 | 0.333 | 0 | 0 | 0 | 0 | 0 | 0.201 | - |
| voltparts | supplier | physical | True | 0.633 | 34 | 0.941 | 0 | 2 | 0 | 1972.09 | 0 | 0.991 | - |
| evergrade | supplier | physical | True | 0.615 | 35 | 0.857 | 0 | 3 | 0 | 1127.94 | 0 | 0.957 | - |
| terra-agri | supplier | physical | True | 0.763 | 44 | 0.909 | 0 | 2 | 0 | 942.46 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.762 | 34 | 0.727 | 0 | 1 | 0 | 872.02 | 0 | 0.498 | - |
| millworks | supplier | physical | True | 0.779 | 28 | 1.0 | 0 | 1 | 0 | 742.67 | 0 | 0.223 | - |
| pulp-and-board | supplier | physical | True | 0.667 | 30 | 0.6 | 0 | 3 | 0 | 657.5 | 0 | 0.651 | - |
| fibreline | supplier | physical | True | 0.605 | 18 | 0.944 | 0 | 1 | 0 | 512.62 | 0 | 0.631 | - |
| highland-coop | supplier | physical | True | 0.829 | 40 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` economics primer: principal's interest in 'books' is 0.67; utility 0.60
- `accept` history of computing: principal's interest in 'books' is 0.67; utility 0.59
- `accept` [test] poetry collection: principal's interest in 'books' is 0.67; utility 0.57
- `accept` [test] wireless earbuds: exploring 'electronics', which the principal never rated
- `reject` [test] history of computing: relevant, but attention for this tick is used up
- `reject` [test] merino t-shirt: relevant, but attention for this tick is used up
- `reject` knife skills guide: relevant, but attention for this tick is used up
- `reject` knife skills guide: relevant, but attention for this tick is used up
- `block` did:key:z6MkmhiLK3Y5Uwrmay8yEWGWMRDf6rn988t523HTzDX77843: only 12% of 6 proposals were worth the principal's attention
- `accept` [test] history of computing: principal's interest in 'books' is 0.82; utility 0.66; recommended by a friend
- `accept` spice blending: principal's interest in 'cooking' is 0.61; utility 0.58; recommended by a friend
- `accept` [report] sourdough troubleshooting: principal's interest in 'cooking' is 0.61; utility 0.54; recommended by a friend
- `produce` coffee: 7 agents interested in coffee, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 7 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 58%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.79, list 6.77 vs limit 13.08; also asking 2 other seller(s) for a price
- `produce` electronics: 13 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.73, list 32.74 vs limit 63.82
