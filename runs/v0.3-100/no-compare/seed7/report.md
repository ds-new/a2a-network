# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 192 | 7784.41 |
| buyer-pull | 115 | 3705.22 |
| friend | 46 | 577.42 |
| reviewer | 28 | 1051.25 |

Sellers approached buyers 4088 times; 0.3891 of the answered proposals were let through; 21.3 proposals per deal that began with one.
Buyers went looking 513 times (local search 416, asked producers 32, asked friends 0, asked reviewers 57, broadcast 8 intents); 4.5 lookups per deal that began with one.
Persons' needs: 98 of 104 met (0.942), 0.847 of those in the round they came up. 25 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 163 | 163 | 5271.73 |
| physical | supplier -> maker | 10 | 400 | 4420.0 |
| physical | maker -> reviewer | 79 | 79 | 3069.23 |
| information | media -> person | 60 | 60 | 216.52 |
| information | creator -> person | 35 | 35 | 96.92 |
| information | data -> media | 34 | 34 | 43.9 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 104, 'media': 433, 'reviewer': 221, 'creator': 195}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 24 | 544.65 | 1 | 293.6 | 92 | 0 | 177.17 |
| pagehouse | maker | 17 | 277.0 | 1 | 234.4 | 52 | 1 | 71.3 |
| voltmart | maker | 17 | 1122.27 | 0 | 0 | 66 | 0 | 280.77 |
| ridgeline | maker | 37 | 1378.03 | 2 | 1035.2 | 117 | 1 | 379.78 |
| loomworks | maker | 12 | 397.24 | 1 | 444.4 | 42 | 1 | 100.24 |
| hearth | maker | 7 | 158.95 | 0 | 0 | 37 | 0 | 43.45 |
| kettle-co | maker | 22 | 556.04 | 0 | 0 | 104 | 0 | 194.14 |
| inkwell | maker | 18 | 314.09 | 1 | 234.4 | 78 | 1 | 96.29 |
| circuitry | maker | 7 | 499.42 | 0 | 0 | 75 | 0 | 152.92 |
| summit-gear | maker | 11 | 481.16 | 1 | 586.8 | 64 | 0 | 118.16 |
| roast-lab | maker | 10 | 212.43 | 1 | 271.2 | 43 | 0 | 58.43 |
| bindery | maker | 6 | 92.35 | 0 | 0 | 42 | 0 | 19.75 |
| ampere | maker | 6 | 377.74 | 0 | 0 | 64 | 0 | 80.74 |
| trailhead | maker | 5 | 231.4 | 0 | 0 | 50 | 0 | 66.4 |
| weft | maker | 9 | 327.38 | 1 | 450 | 27 | 1 | 106.88 |
| claywork | maker | 12 | 322.5 | 0 | 0 | 49 | 0 | 91.5 |
| drip-house | maker | 5 | 134.29 | 0 | 0 | 37 | 0 | 49.59 |
| folio | maker | 2 | 35.14 | 0 | 0 | 16 | 0 | 10.94 |
| wattage | maker | 13 | 714.91 | 1 | 870 | 78 | 0 | 252.91 |
| inference-weekly | media | 2 | 11.84 | 5 | 7.07 | 87 | 0 | - |
| macro-desk | media | 4 | 14.68 | 4 | 4.9 | 54 | 3 | - |
| lab-notes | media | 2 | 7.4 | 2 | 2.65 | 98 | 1 | - |
| pitchside | media | 20 | 57.16 | 6 | 7.44 | 89 | 1 | - |
| wok-and-whisk | media | 1 | 3.18 | 3 | 3.78 | 116 | 3 | - |
| gradient-post | media | 13 | 50.86 | 5 | 6.87 | 119 | 2 | - |
| ledger-line | media | 1 | 4.49 | 1 | 1.18 | 59 | 1 | - |
| orbit-digest | media | 9 | 25.06 | 2 | 2.59 | 79 | 0 | - |
| fulltime-report | media | 6 | 24.53 | 2 | 2.42 | 89 | 0 | - |
| pantry-notes | media | 2 | 9.86 | 4 | 5.0 | 45 | 15 | - |
| bench-lab | reviewer | 0 | 0 | 17 | 674.97 | 128 | 44 | - |
| trail-tested | reviewer | 0 | 0 | 21 | 806.58 | 132 | 44 | - |
| fair-test | reviewer | 0 | 0 | 18 | 713.53 | 127 | 38 | - |
| north-bench | reviewer | 0 | 0 | 21 | 806.14 | 130 | 41 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 16 | 2 | - |
| c00 | creator | 8 | 15.44 | 4 | 92.49 | 57 | 5 | - |
| c08 | creator | 11 | 35.89 | 3 | 74.88 | 74 | 5 | - |
| c15 | creator | 3 | 6.83 | 3 | 65.97 | 45 | 6 | - |
| c23 | creator | 4 | 8.12 | 6 | 48.41 | 67 | 6 | - |
| c31 | creator | 4 | 9.1 | 6 | 184.24 | 75 | 7 | - |
| c38 | creator | 5 | 16.79 | 6 | 62.72 | 72 | 7 | - |

## Supply chain (derived demand)

- input_orders: 44
- goods_lots: 10
- goods_units: 400
- goods_spend: 4420.0
- datasets_bought: 34
- data_spend: 43.9
- mean_discount_off_list: 0.171
- quotes_compared_per_order: 1.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 45
- orders_by_first_touch: {'buyer-pull': 4, 'seller-push': 40}
- makers_units_sold: 240
- makers_units_unsold: 774
- makers_unsold_at_cost: 18376.58
- makers_inputs_left: 826
- makers_markdowns: 242

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 17 | 674.97 | 17 | 0.024 | 37 | 7.83 | 9 | 36 | 0.604 |
| trail-tested | True | 21 | 806.58 | 21 | 0.038 | 46 | 15.49 | 12 | 26 | 0.577 |
| fair-test | True | 18 | 713.53 | 18 | 0.045 | 12 | 6.29 | 7 | 26 | 0.567 |
| north-bench | True | 21 | 806.14 | 21 | 0.035 | 17 | 6.45 | 6 | 26 | 0.593 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 57
- mean_true_quality_bought: 0.8038
- share_bought_with_test_results: 0.684
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 29
- evidence_requests: 57

## Totals

| metric | value |
|---|---|
| gmv | 13118.3 |
| deals_completed | 381 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 70.86 |
| deals_by_escrow | {'escrow-a': 296, 'escrow-b': 85} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 60.09 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 751 |
| needs_created | 129 |
| a2a_messages | 19368 |
| intents | 8 |
| forwards | 1368 |
| blocks | 84 |
| subscriptions | 318 |
| honest_proposals | 3272 |
| honest_acceptance | 0.4696 |
| reputation_vs_quality_spearman | 0.588 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5722 | 0.7005 | 0.0151 | 4.32 | 0.906 | 0.0 | 5.26 | 58.1 |
| base skills only | 23 | 0.5726 | 0.6994 | 0.0182 | 3.58 | 0.98 | 0.0 | 5.96 | 53.55 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 115, 'unsafe': 118, 'attention-budget': 1067, 'too-expensive': 53, 'blocked': 1}; base skills only: {'off-topic': 10, 'disliked-category': 9, 'not-shippable': 27, 'too-expensive': 53, 'attention-budget': 619, 'unsafe': 54, 'blocked': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.9 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.913 | 123.0 |
| subscribers | 19 | 0.956 | 33.9 |
| private | 5 | 1.0 | 10.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 20 | 2 / 18 / 0 / 0 | 3 | 12 | 0 | 0.9762 | 42 | 39 | 2289 |
| 1 | 31 | 12 / 17 / 2 / 0 | 5 | 9 | 0 | 0.4286 | 364 | 60 | 1717 |
| 2 | 43 | 22 / 17 / 1 / 3 | 6 | 12 | 0 | 0.4091 | 374 | 61 | 1901 |
| 3 | 31 | 13 / 12 / 5 / 1 | 3 | 11 | 0 | 0.4016 | 366 | 60 | 1729 |
| 4 | 48 | 25 / 15 / 5 / 3 | 4 | 11 | 1 | 0.4286 | 357 | 61 | 1880 |
| 5 | 39 | 20 / 12 / 5 / 2 | 3 | 10 | 0 | 0.4082 | 343 | 61 | 1749 |
| 6 | 32 | 7 / 11 / 7 / 7 | 4 | 9 | 0 | 0.7679 | 112 | 60 | 1169 |
| 7 | 13 | 4 / 5 / 2 / 2 | 2 | 4 | 0 | 0.7802 | 92 | 60 | 830 |
| 8 | 10 | 3 / 3 / 2 / 2 | 1 | 0 | 0 | 0.7831 | 83 | 62 | 809 |
| 9 | 34 | 27 / 1 / 3 / 3 | 4 | 1 | 0 | 0.4422 | 398 | 61 | 1775 |
| 10 | 33 | 23 / 1 / 7 / 2 | 2 | 0 | 0 | 0.4235 | 392 | 61 | 1702 |
| 11 | 47 | 34 / 3 / 7 / 3 | 7 | 0 | 0 | 0.5215 | 349 | 60 | 1818 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.646 | 74 | 0.568 | 0 | 11 | 0 | 35.89 | 0 | 0.418 | - |
| c38 | creator | information | True | 0.604 | 72 | 0.583 | 0 | 5 | 0 | 16.79 | 0 | 0.372 | - |
| c00 | creator | information | True | 0.647 | 57 | 0.404 | 1 | 8 | 0 | 15.44 | 0 | 0.344 | - |
| c31 | creator | information | True | 0.722 | 75 | 0.533 | 0 | 4 | 0 | 9.1 | 0 | 0.446 | - |
| c23 | creator | information | True | 0.596 | 67 | 0.522 | 0 | 4 | 0 | 8.12 | 0 | 0.313 | - |
| c15 | creator | information | True | 0.661 | 45 | 0.289 | 3 | 3 | 0 | 6.83 | 0 | 0.233 | - |
| signalbase | data | information | True | 0.739 | 31 | 0.774 | 0 | 11 | 0 | 15.87 | 0 | 0.496 | - |
| fieldwire | data | information | True | 0.905 | 38 | 0.838 | 0 | 9 | 0 | 11.01 | 0 | 0.576 | - |
| openfield | data | information | True | 0.667 | 21 | 0.714 | 0 | 7 | 0 | 8.69 | 0 | 0.565 | - |
| tickstream | data | information | True | 0.644 | 34 | 1.0 | 0 | 7 | 0 | 7.99 | 0 | 0.712 | - |
| ridgeline | maker | physical | True | 0.919 | 117 | 0.436 | 3 | 37 | 0 | 1378.03 | 0 | 0.908 | - |
| voltmart | maker | physical | True | 0.822 | 66 | 0.258 | 1 | 17 | 0 | 1122.27 | 0 | 0.634 | - |
| wattage | maker | physical | True | 0.744 | 78 | 0.077 | 4 | 13 | 0 | 714.91 | 0 | 0.675 | - |
| kettle-co | maker | physical | True | 0.687 | 104 | 0.404 | 1 | 22 | 0 | 556.04 | 0 | 0.563 | - |
| beanery | maker | physical | True | 0.783 | 92 | 0.467 | 0 | 24 | 0 | 544.65 | 0 | 0.7 | - |
| circuitry | maker | physical | True | 0.69 | 75 | 0.24 | 4 | 7 | 0 | 499.42 | 0 | 0.382 | - |
| summit-gear | maker | physical | True | 0.587 | 64 | 0.438 | 3 | 11 | 0 | 481.16 | 0 | 0.6 | - |
| loomworks | maker | physical | True | 0.583 | 42 | 0.667 | 0 | 12 | 0 | 397.24 | 0 | 0.452 | - |
| ampere | maker | physical | True | 0.926 | 64 | 0.125 | 3 | 6 | 0 | 377.74 | 0 | 0.331 | - |
| weft | maker | physical | True | 0.706 | 27 | 0.407 | 0 | 9 | 0 | 327.38 | 0 | 0.521 | - |
| claywork | maker | physical | True | 0.711 | 49 | 0.429 | 3 | 12 | 0 | 322.5 | 0 | 0.398 | - |
| inkwell | maker | physical | True | 0.773 | 78 | 0.462 | 2 | 18 | 0 | 314.09 | 0 | 0.478 | - |
| pagehouse | maker | physical | True | 0.835 | 52 | 0.346 | 4 | 17 | 0 | 277.0 | 0 | 0.626 | - |
| trailhead | maker | physical | True | 0.574 | 50 | 0.2 | 5 | 5 | 0 | 231.4 | 0 | 0.233 | - |
| roast-lab | maker | physical | True | 0.842 | 43 | 0.465 | 0 | 10 | 0 | 212.43 | 0 | 0.507 | - |
| hearth | maker | physical | True | 0.665 | 37 | 0.216 | 2 | 7 | 0 | 158.95 | 0 | 0.25 | - |
| drip-house | maker | physical | True | 0.833 | 37 | 0.243 | 1 | 5 | 0 | 134.29 | 0 | 0.291 | - |
| bindery | maker | physical | True | 0.664 | 42 | 0.357 | 1 | 6 | 0 | 92.35 | 0 | 0.232 | - |
| brandz-outlet | maker | physical | False | 0.05 | 706 | 0.034 | 25 | 2 | 13 | 67.67 | 0 | 0.006 | scam-risk |
| folio | maker | physical | True | 0.583 | 16 | 0.375 | 0 | 2 | 0 | 35.14 | 0 | 0.087 | - |
| pitchside | media | information | True | 0.796 | 89 | 0.573 | 0 | 20 | 0 | 57.16 | 0 | 0.532 | - |
| gradient-post | media | information | True | 0.947 | 119 | 0.546 | 0 | 13 | 0 | 50.86 | 0 | 0.513 | - |
| orbit-digest | media | information | True | 0.846 | 79 | 0.456 | 1 | 9 | 0 | 25.06 | 0 | 0.412 | - |
| fulltime-report | media | information | True | 0.632 | 89 | 0.506 | 1 | 6 | 0 | 24.53 | 0 | 0.257 | - |
| macro-desk | media | information | True | 0.591 | 54 | 0.407 | 0 | 4 | 0 | 14.68 | 0 | 0.186 | - |
| inference-weekly | media | information | True | 0.615 | 87 | 0.356 | 1 | 2 | 0 | 11.84 | 0 | 0.231 | - |
| pantry-notes | media | information | True | 0.609 | 45 | 0.378 | 2 | 2 | 0 | 9.86 | 0 | 0.157 | - |
| lab-notes | media | information | True | 0.795 | 98 | 0.408 | 0 | 2 | 0 | 7.4 | 0 | 0.356 | - |
| ledger-line | media | information | True | 0.675 | 59 | 0.644 | 0 | 1 | 0 | 4.49 | 0 | 0.156 | - |
| wok-and-whisk | media | information | True | 0.791 | 116 | 0.569 | 0 | 1 | 0 | 3.18 | 0 | 0.266 | - |
| alpha-leaks | media | information | False | 0.25 | 94 | 0.234 | 1 | 0 | 0 | 0 | 0 | 0.089 | - |
| bench-lab | reviewer | information | True | 0.8 | 128 | 0.438 | 0 | 0 | 0 | 0 | 0 | 0.519 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.348 | 0 | 0 | 0 | 0 | 0 | 0.531 | - |
| fair-test | reviewer | information | True | 0.8 | 127 | 0.512 | 0 | 0 | 0 | 0 | 0 | 0.563 | - |
| north-bench | reviewer | information | True | 0.8 | 130 | 0.369 | 0 | 0 | 0 | 0 | 0 | 0.549 | - |
| deal-radar | reviewer | information | False | 0.1 | 16 | 0.375 | 0 | 0 | 0 | 0 | 0 | 0.217 | - |
| siliconyard | supplier | physical | True | 0.886 | 38 | 0.868 | 0 | 3 | 0 | 2034.58 | 0 | 1.0 | - |
| evergrade | supplier | physical | True | 0.678 | 42 | 0.857 | 0 | 3 | 0 | 1159.77 | 0 | 0.719 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 23 | 0.261 | 0 | 2 | 0 | 466.46 | 0 | 0.616 | - |
| fibreline | supplier | physical | True | 0.616 | 24 | 0.917 | 0 | 1 | 0 | 444.96 | 0 | 0.499 | - |
| highland-coop | supplier | physical | True | 0.802 | 44 | 0.773 | 0 | 1 | 0 | 292.13 | 0 | 0.682 | - |
| terra-agri | supplier | physical | True | 0.625 | 44 | 0.955 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 28 | 0.964 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 30 | 0.533 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` economics primer: principal's interest in 'books' is 0.80; utility 0.71
- `accept` history of computing: principal's interest in 'books' is 0.80; utility 0.68
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.64; utility 0.58; recommended by a friend
- `accept` poetry collection: exploring 'books', which the principal never rated
- `reject` [test] trail running shoes: relevant, but attention for this tick is used up
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` [test] running shorts: relevant, but attention for this tick is used up
- `reject` [test] rain jacket: relevant, but attention for this tick is used up
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.82; utility 0.77
- `accept` [test] portable ssd: principal's interest in 'electronics' is 0.63; utility 0.58; recommended by a friend
- `accept` economics primer: principal's interest in 'books' is 0.65; utility 0.57
- `produce` coffee: 13 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 45%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 9.04 vs limit 20.02
- `produce` books: 7 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 26%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.62, list 7.21 vs limit 13.7
- `produce` electronics: 6 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 24%
