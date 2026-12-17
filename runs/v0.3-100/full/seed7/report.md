# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 203 | 7515.14 |
| buyer-pull | 112 | 3745.05 |
| friend | 47 | 900.77 |
| reviewer | 24 | 939.62 |

Sellers approached buyers 4071 times; 0.3905 of the answered proposals were let through; 20.1 proposals per deal that began with one.
Buyers went looking 483 times (local search 394, asked producers 24, asked friends 0, asked reviewers 57, broadcast 8 intents); 4.3 lookups per deal that began with one.
Persons' needs: 97 of 100 met (0.97), 0.825 of those in the round they came up. 22 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 178 | 178 | 6099.06 |
| physical | supplier -> maker | 7 | 280 | 3586.0 |
| physical | maker -> reviewer | 76 | 76 | 3080.48 |
| information | media -> person | 58 | 58 | 205.01 |
| information | creator -> person | 29 | 29 | 84.52 |
| information | data -> media | 38 | 38 | 45.51 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 94, 'media': 417, 'reviewer': 203, 'creator': 216}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 23 | 535.09 | 1 | 282 | 78 | 0 | 180.89 |
| pagehouse | maker | 11 | 193.73 | 0 | 0 | 56 | 0 | 60.63 |
| voltmart | maker | 12 | 809.95 | 1 | 865.6 | 65 | 1 | 215.95 |
| ridgeline | maker | 45 | 1744.31 | 2 | 1042.8 | 129 | 1 | 492.48 |
| loomworks | maker | 12 | 381.5 | 0 | 0 | 47 | 0 | 84.5 |
| hearth | maker | 9 | 218.58 | 0 | 0 | 41 | 0 | 60.73 |
| kettle-co | maker | 20 | 516.46 | 0 | 0 | 87 | 0 | 185.36 |
| inkwell | maker | 20 | 332.51 | 0 | 0 | 65 | 0 | 90.51 |
| circuitry | maker | 8 | 592.69 | 0 | 0 | 65 | 0 | 196.69 |
| summit-gear | maker | 10 | 454.41 | 1 | 586.8 | 59 | 0 | 124.41 |
| roast-lab | maker | 12 | 238.67 | 1 | 270.8 | 41 | 0 | 53.87 |
| bindery | maker | 7 | 115.63 | 0 | 0 | 36 | 0 | 30.93 |
| ampere | maker | 16 | 1140.61 | 0 | 0 | 79 | 0 | 348.61 |
| trailhead | maker | 7 | 362.75 | 0 | 0 | 57 | 0 | 131.75 |
| weft | maker | 5 | 185.19 | 1 | 538 | 24 | 0 | 61.49 |
| claywork | maker | 13 | 336.75 | 0 | 0 | 44 | 0 | 86.5 |
| drip-house | maker | 6 | 160.99 | 0 | 0 | 37 | 0 | 60.89 |
| folio | maker | 5 | 79.33 | 0 | 0 | 16 | 0 | 18.83 |
| wattage | maker | 11 | 605.59 | 0 | 0 | 67 | 0 | 212.34 |
| inference-weekly | media | 1 | 5.92 | 3 | 3.5 | 89 | 1 | - |
| macro-desk | media | 1 | 3.66 | 4 | 4.84 | 52 | 3 | - |
| lab-notes | media | 1 | 4.36 | 2 | 2.14 | 97 | 1 | - |
| pitchside | media | 19 | 55.26 | 4 | 4.64 | 96 | 2 | - |
| wok-and-whisk | media | 10 | 30.33 | 4 | 4.93 | 118 | 1 | - |
| gradient-post | media | 10 | 37.02 | 5 | 5.86 | 142 | 5 | - |
| ledger-line | media | 1 | 4.1 | 2 | 2.36 | 59 | 2 | - |
| orbit-digest | media | 7 | 18.65 | 3 | 3.8 | 63 | 0 | - |
| fulltime-report | media | 2 | 7.89 | 4 | 4.64 | 84 | 4 | - |
| pantry-notes | media | 6 | 30.46 | 7 | 8.8 | 48 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 17 | 697.84 | 126 | 44 | - |
| trail-tested | reviewer | 0 | 0 | 20 | 812.08 | 130 | 46 | - |
| fair-test | reviewer | 0 | 0 | 17 | 702.55 | 124 | 43 | - |
| north-bench | reviewer | 0 | 0 | 20 | 800.0 | 132 | 41 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 16 | 2 | - |
| c00 | creator | 4 | 8.04 | 9 | 170.01 | 56 | 9 | - |
| c08 | creator | 9 | 30.6 | 5 | 117.81 | 76 | 2 | - |
| c15 | creator | 4 | 9.1 | 7 | 61.8 | 51 | 4 | - |
| c23 | creator | 3 | 6.01 | 4 | 34.0 | 72 | 6 | - |
| c31 | creator | 4 | 9.58 | 7 | 155.03 | 79 | 7 | - |
| c38 | creator | 5 | 18.12 | 5 | 35.48 | 71 | 4 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 7
- goods_units: 280
- goods_spend: 3586.0
- datasets_bought: 38
- data_spend: 45.51
- mean_discount_off_list: 0.1688
- quotes_compared_per_order: 2.43
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 45
- orders_by_first_touch: {'buyer-pull': 5, 'seller-push': 40}
- makers_units_sold: 252
- makers_units_unsold: 751
- makers_unsold_at_cost: 18757.46
- makers_inputs_left: 717
- makers_markdowns: 234

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 17 | 697.84 | 17 | 0.024 | 44 | 8.73 | 12 | 36 | 0.648 |
| trail-tested | True | 20 | 812.08 | 20 | 0.04 | 46 | 14.67 | 11 | 26 | 0.572 |
| fair-test | True | 17 | 702.55 | 17 | 0.045 | 10 | 5.73 | 4 | 26 | 0.568 |
| north-bench | True | 20 | 800.0 | 20 | 0.033 | 14 | 2.51 | 3 | 26 | 0.541 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 57
- mean_true_quality_bought: 0.7963
- share_bought_with_test_results: 0.684
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 29
- evidence_requests: 57

## Totals

| metric | value |
|---|---|
| gmv | 13100.58 |
| deals_completed | 386 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 72.24 |
| deals_by_escrow | {'escrow-a': 287, 'escrow-b': 99} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 63.63 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 740 |
| needs_created | 119 |
| a2a_messages | 19747 |
| intents | 8 |
| forwards | 1391 |
| blocks | 75 |
| subscriptions | 326 |
| honest_proposals | 3247 |
| honest_acceptance | 0.474 |
| reputation_vs_quality_spearman | 0.615 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5711 | 0.6891 | 0.0129 | 4.2 | 0.962 | 0.0 | 5.61 | 62.13 |
| base skills only | 23 | 0.5817 | 0.6853 | 0.0158 | 3.44 | 0.979 | 0.0 | 5.91 | 67.83 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 1, 'off-topic': 102, 'unsafe': 135, 'attention-budget': 952, 'too-expensive': 72, 'blocked': 2}; base skills only: {'off-topic': 17, 'disliked-category': 9, 'not-shippable': 24, 'too-expensive': 52, 'attention-budget': 592, 'unsafe': 51, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.903 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.977 | 125.1 |
| subscribers | 19 | 0.977 | 31.1 |
| private | 5 | 0.929 | 9.2 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 19 | 2 / 17 / 0 / 0 | 3 | 12 | 0 | 0.9762 | 42 | 39 | 2334 |
| 1 | 27 | 12 / 15 / 0 / 0 | 4 | 9 | 0 | 0.4294 | 364 | 60 | 1694 |
| 2 | 46 | 20 / 19 / 4 / 3 | 6 | 12 | 0 | 0.3889 | 369 | 61 | 2003 |
| 3 | 38 | 19 / 13 / 4 / 2 | 5 | 12 | 0 | 0.4018 | 345 | 60 | 1749 |
| 4 | 58 | 28 / 20 / 8 / 2 | 5 | 12 | 0 | 0.4404 | 367 | 61 | 2147 |
| 5 | 38 | 18 / 12 / 4 / 4 | 2 | 11 | 0 | 0.4273 | 348 | 62 | 1803 |
| 6 | 35 | 18 / 7 / 7 / 3 | 6 | 5 | 0 | 0.7333 | 135 | 60 | 1278 |
| 7 | 18 | 11 / 5 / 2 / 0 | 4 | 3 | 0 | 0.76 | 100 | 60 | 901 |
| 8 | 13 | 4 / 2 / 5 / 2 | 2 | 0 | 0 | 0.7703 | 74 | 61 | 774 |
| 9 | 29 | 26 / 1 / 1 / 1 | 4 | 0 | 0 | 0.474 | 386 | 60 | 1655 |
| 10 | 28 | 20 / 0 / 5 / 3 | 2 | 0 | 0 | 0.4331 | 381 | 60 | 1656 |
| 11 | 37 | 25 / 1 / 7 / 4 | 2 | 0 | 0 | 0.4985 | 336 | 61 | 1753 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.646 | 76 | 0.592 | 0 | 9 | 0 | 30.6 | 0 | 0.456 | - |
| c38 | creator | information | True | 0.604 | 71 | 0.551 | 0 | 5 | 0 | 18.12 | 0 | 0.3 | - |
| c31 | creator | information | True | 0.722 | 79 | 0.532 | 0 | 4 | 0 | 9.58 | 0 | 0.482 | - |
| c15 | creator | information | True | 0.661 | 51 | 0.51 | 1 | 4 | 0 | 9.1 | 0 | 0.278 | - |
| c00 | creator | information | True | 0.647 | 56 | 0.482 | 1 | 4 | 0 | 8.04 | 0 | 0.364 | - |
| c23 | creator | information | True | 0.596 | 72 | 0.528 | 0 | 3 | 0 | 6.01 | 0 | 0.31 | - |
| tickstream | data | information | True | 0.644 | 34 | 0.909 | 0 | 14 | 0 | 15.85 | 0 | 0.823 | - |
| signalbase | data | information | True | 0.739 | 26 | 0.76 | 0 | 12 | 0 | 15.07 | 0 | 0.614 | - |
| openfield | data | information | True | 0.667 | 24 | 0.727 | 0 | 7 | 0 | 8.28 | 0 | 0.562 | - |
| fieldwire | data | information | True | 0.905 | 37 | 0.935 | 0 | 5 | 0 | 5.93 | 0 | 0.421 | - |
| ridgeline | maker | physical | True | 0.919 | 129 | 0.589 | 1 | 45 | 0 | 1744.31 | 0 | 0.981 | - |
| ampere | maker | physical | True | 0.926 | 79 | 0.308 | 0 | 16 | 0 | 1140.61 | 0 | 0.638 | - |
| voltmart | maker | physical | True | 0.822 | 65 | 0.188 | 2 | 12 | 0 | 809.95 | 0 | 0.751 | - |
| wattage | maker | physical | True | 0.744 | 67 | 0.169 | 5 | 11 | 0 | 605.59 | 0 | 0.424 | - |
| circuitry | maker | physical | True | 0.69 | 65 | 0.172 | 2 | 8 | 0 | 592.69 | 0 | 0.475 | - |
| beanery | maker | physical | True | 0.783 | 78 | 0.506 | 1 | 23 | 0 | 535.09 | 0 | 0.788 | - |
| kettle-co | maker | physical | True | 0.687 | 87 | 0.337 | 1 | 20 | 0 | 516.46 | 0 | 0.525 | - |
| summit-gear | maker | physical | True | 0.587 | 59 | 0.362 | 1 | 10 | 0 | 454.41 | 0 | 0.613 | - |
| loomworks | maker | physical | True | 0.583 | 47 | 0.783 | 0 | 12 | 0 | 381.5 | 0 | 0.394 | - |
| trailhead | maker | physical | True | 0.574 | 57 | 0.143 | 4 | 7 | 0 | 362.75 | 0 | 0.362 | - |
| claywork | maker | physical | True | 0.711 | 44 | 0.256 | 3 | 13 | 0 | 336.75 | 0 | 0.53 | - |
| inkwell | maker | physical | True | 0.773 | 65 | 0.438 | 1 | 20 | 0 | 332.51 | 0 | 0.492 | - |
| roast-lab | maker | physical | True | 0.842 | 41 | 0.6 | 0 | 12 | 0 | 238.67 | 0 | 0.554 | - |
| hearth | maker | physical | True | 0.665 | 41 | 0.439 | 0 | 9 | 0 | 218.58 | 0 | 0.266 | - |
| pagehouse | maker | physical | True | 0.835 | 56 | 0.556 | 1 | 11 | 0 | 193.73 | 0 | 0.456 | - |
| weft | maker | physical | True | 0.706 | 24 | 0.478 | 0 | 5 | 0 | 185.19 | 0 | 0.482 | - |
| drip-house | maker | physical | True | 0.833 | 37 | 0.194 | 3 | 6 | 0 | 160.99 | 0 | 0.266 | - |
| bindery | maker | physical | True | 0.664 | 36 | 0.229 | 2 | 7 | 0 | 115.63 | 0 | 0.294 | - |
| folio | maker | physical | True | 0.583 | 16 | 0.5 | 0 | 5 | 0 | 79.33 | 0 | 0.211 | - |
| brandz-outlet | maker | physical | False | 0.05 | 705 | 0.031 | 24 | 2 | 13 | 67.67 | 0 | 0.007 | scam-risk |
| pitchside | media | information | True | 0.796 | 96 | 0.547 | 0 | 19 | 0 | 55.26 | 0 | 0.601 | - |
| gradient-post | media | information | True | 0.947 | 142 | 0.556 | 0 | 10 | 0 | 37.02 | 0 | 0.526 | - |
| pantry-notes | media | information | True | 0.609 | 48 | 0.521 | 1 | 6 | 0 | 30.46 | 0 | 0.295 | - |
| wok-and-whisk | media | information | True | 0.791 | 118 | 0.508 | 0 | 10 | 0 | 30.33 | 0 | 0.455 | - |
| orbit-digest | media | information | True | 0.846 | 63 | 0.397 | 1 | 7 | 0 | 18.65 | 0 | 0.362 | - |
| fulltime-report | media | information | True | 0.632 | 84 | 0.434 | 2 | 2 | 0 | 7.89 | 0 | 0.246 | - |
| inference-weekly | media | information | True | 0.615 | 89 | 0.404 | 2 | 1 | 0 | 5.92 | 0 | 0.185 | - |
| lab-notes | media | information | True | 0.795 | 97 | 0.361 | 0 | 1 | 0 | 4.36 | 0 | 0.302 | - |
| ledger-line | media | information | True | 0.675 | 59 | 0.475 | 2 | 1 | 0 | 4.1 | 0 | 0.152 | - |
| macro-desk | media | information | True | 0.591 | 52 | 0.288 | 1 | 1 | 0 | 3.66 | 0 | 0.13 | - |
| alpha-leaks | media | information | False | 0.25 | 103 | 0.252 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 126 | 0.333 | 0 | 0 | 0 | 0 | 0 | 0.506 | - |
| trail-tested | reviewer | information | True | 0.8 | 130 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0.524 | - |
| fair-test | reviewer | information | True | 0.8 | 124 | 0.427 | 0 | 0 | 0 | 0 | 0 | 0.531 | - |
| north-bench | reviewer | information | True | 0.8 | 132 | 0.386 | 0 | 0 | 0 | 0 | 0 | 0.556 | - |
| deal-radar | reviewer | information | False | 0.1 | 16 | 0.312 | 0 | 0 | 0 | 0 | 0 | 0.224 | - |
| millworks | supplier | physical | True | 0.778 | 28 | 0.963 | 0 | 3 | 0 | 1572.89 | 0 | 1.0 | - |
| evergrade | supplier | physical | True | 0.678 | 42 | 0.878 | 0 | 2 | 0 | 1130.72 | 0 | 0.853 | - |
| siliconyard | supplier | physical | True | 0.886 | 26 | 0.56 | 0 | 1 | 0 | 583.87 | 0 | 0.61 | - |
| terra-agri | supplier | physical | True | 0.625 | 44 | 0.977 | 0 | 1 | 0 | 280.59 | 0 | 0.765 | - |
| voltparts | supplier | physical | True | 0.624 | 34 | 0.882 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.802 | 44 | 0.767 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.616 | 27 | 0.885 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 23 | 0.261 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` exoplanet roundup: principal's interest in 'science' is 0.55; utility 0.52; recommended by a friend
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.55; utility 0.51; recommended by a friend
- `accept` league preview: principal's interest in 'sports' is 0.33; utility 0.31; recommended by a friend
- `accept` [report] Kyoto on a budget: principal's interest in 'travel' is 0.73; utility 0.71; recommended by a friend
- `accept` [test] usb-c hub: principal's interest in 'electronics' is 0.82; utility 0.67
- `accept` match analysis: exploring 'sports', which the principal never rated
- `reject` [test] trail running shoes: relevant, but attention for this tick is used up
- `reject` FX weekly: relevant, but attention for this tick is used up
- `block` did:key:z6Mki2YeQeNJvwT73KvoL1b5mCE4oSefPK8UYd4r5mpPGzCK: only 12% of 6 proposals were worth the principal's attention
- `accept` Premium usb-c hub: principal's interest in 'electronics' is 0.74; utility 0.50
- `accept` [test] merino t-shirt: principal's interest in 'apparel' is 0.33; utility 0.28; recommended by a friend
- `accept` match analysis: exploring 'sports', which the principal never rated
- `produce` coffee: 11 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 39%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.52 vs limit 20.02
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 7 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 43%
- `produce` electronics: 8 agents interested in electronics, 1 not reached yet, 0 open intents, acceptance so far 20%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 25.51 vs limit 47.8; also asking 2 other seller(s) for a price
