# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 197 | 7376.4 |
| buyer-pull | 146 | 5129.09 |
| friend | 48 | 1117.23 |
| reviewer | 0 | 0 |

Sellers approached buyers 4064 times; 0.39 of the answered proposals were let through; 20.6 proposals per deal that began with one.
Buyers went looking 467 times (local search 436, asked producers 24, asked friends 0, asked reviewers 0, broadcast 7 intents); 3.2 lookups per deal that began with one.
Persons' needs: 113 of 114 met (0.991), 0.788 of those in the round they came up. 22 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 183 | 183 | 6771.2 |
| physical | supplier -> maker | 7 | 280 | 3478.0 |
| physical | maker -> reviewer | 75 | 75 | 3053.53 |
| information | media -> person | 49 | 49 | 176.38 |
| information | creator -> person | 34 | 34 | 90.94 |
| information | data -> media | 43 | 43 | 52.67 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 95, 'media': 404, 'reviewer': 205, 'creator': 200}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 28 | 644.68 | 1 | 285.2 | 82 | 0 | 216.02 |
| pagehouse | maker | 11 | 185.22 | 0 | 0 | 59 | 0 | 52.12 |
| voltmart | maker | 12 | 814.72 | 0 | 0 | 67 | 0 | 220.72 |
| ridgeline | maker | 38 | 1492.26 | 1 | 589.6 | 108 | 0 | 423.02 |
| loomworks | maker | 12 | 399.55 | 1 | 451.2 | 39 | 1 | 104.77 |
| hearth | maker | 7 | 165.75 | 0 | 0 | 37 | 0 | 50.25 |
| kettle-co | maker | 18 | 473.73 | 0 | 0 | 84 | 0 | 161.88 |
| inkwell | maker | 15 | 255.84 | 0 | 0 | 62 | 0 | 74.34 |
| circuitry | maker | 15 | 1060.63 | 0 | 0 | 65 | 0 | 318.13 |
| summit-gear | maker | 12 | 545.38 | 1 | 586.8 | 60 | 0 | 149.38 |
| roast-lab | maker | 12 | 245.4 | 1 | 270.8 | 37 | 0 | 60.6 |
| bindery | maker | 8 | 130.16 | 0 | 0 | 36 | 0 | 33.36 |
| ampere | maker | 15 | 1056.31 | 0 | 0 | 66 | 0 | 313.81 |
| trailhead | maker | 11 | 531.18 | 1 | 756.4 | 63 | 0 | 168.18 |
| weft | maker | 7 | 263.75 | 1 | 538 | 25 | 0 | 90.55 |
| claywork | maker | 11 | 292.8 | 0 | 0 | 56 | 0 | 81.05 |
| drip-house | maker | 5 | 137.7 | 0 | 0 | 38 | 0 | 49.15 |
| folio | maker | 4 | 63.47 | 0 | 0 | 18 | 0 | 15.07 |
| wattage | maker | 15 | 908.55 | 0 | 0 | 70 | 0 | 317.3 |
| inference-weekly | media | 1 | 5.01 | 4 | 4.7 | 94 | 2 | - |
| macro-desk | media | 2 | 7.34 | 4 | 4.84 | 58 | 3 | - |
| lab-notes | media | 5 | 21.78 | 5 | 6.06 | 101 | 3 | - |
| pitchside | media | 16 | 48.33 | 5 | 6.0 | 106 | 3 | - |
| wok-and-whisk | media | 4 | 13.1 | 3 | 3.63 | 124 | 0 | - |
| gradient-post | media | 5 | 13.59 | 3 | 3.64 | 126 | 2 | - |
| ledger-line | media | 0 | 0 | 3 | 3.57 | 60 | 3 | - |
| orbit-digest | media | 7 | 20.01 | 5 | 6.76 | 72 | 1 | - |
| fulltime-report | media | 5 | 19.53 | 5 | 6.0 | 84 | 5 | - |
| pantry-notes | media | 4 | 21.85 | 6 | 7.47 | 49 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 17 | 703.7 | 129 | 44 | - |
| trail-tested | reviewer | 0 | 0 | 18 | 763.73 | 126 | 53 | - |
| fair-test | reviewer | 0 | 0 | 17 | 699.64 | 122 | 44 | - |
| north-bench | reviewer | 0 | 0 | 21 | 818.45 | 129 | 38 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 15 | 2 | - |
| c00 | creator | 5 | 9.84 | 9 | 105.54 | 47 | 5 | - |
| c08 | creator | 7 | 22.36 | 5 | 72.8 | 69 | 5 | - |
| c15 | creator | 6 | 13.68 | 9 | 162.87 | 62 | 8 | - |
| c23 | creator | 4 | 8.09 | 4 | 74.24 | 70 | 2 | - |
| c31 | creator | 8 | 18.95 | 6 | 219.74 | 82 | 6 | - |
| c38 | creator | 4 | 14.45 | 4 | 30.12 | 72 | 3 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 7
- goods_units: 280
- goods_spend: 3478.0
- datasets_bought: 43
- data_spend: 52.67
- mean_discount_off_list: 0.1766
- quotes_compared_per_order: 2.14
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 4, 'seller-push': 46}
- makers_units_sold: 256
- makers_units_unsold: 777
- makers_unsold_at_cost: 19241.43
- makers_inputs_left: 687
- makers_markdowns: 212

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 17 | 703.7 | 17 | 0.024 | 0 | 0 | 0 | 36 | 0.629 |
| trail-tested | True | 18 | 763.73 | 18 | 0.041 | 0 | 0 | 0 | 26 | 0.546 |
| fair-test | True | 17 | 699.64 | 17 | 0.045 | 0 | 0 | 0 | 26 | 0.571 |
| north-bench | True | 21 | 818.45 | 21 | 0.036 | 0 | 0 | 0 | 26 | 0.554 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 64
- mean_true_quality_bought: 0.7586
- share_bought_with_test_results: 0.672
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 13622.72 |
| deals_completed | 391 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 76.27 |
| deals_by_escrow | {'escrow-a': 294, 'escrow-b': 97} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 40.94 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 720 |
| needs_created | 132 |
| a2a_messages | 19908 |
| intents | 7 |
| forwards | 1387 |
| blocks | 67 |
| subscriptions | 341 |
| honest_proposals | 3243 |
| honest_acceptance | 0.473 |
| reputation_vs_quality_spearman | 0.506 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5739 | 0.6946 | 0.0142 | 4.33 | 0.984 | 0.0 | 5.74 | 62.65 |
| base skills only | 23 | 0.5788 | 0.6881 | 0.0148 | 3.67 | 1.0 | 0.0 | 5.83 | 66.93 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 1, 'off-topic': 104, 'unsafe': 196, 'attention-budget': 1014, 'too-expensive': 78, 'blocked': 4}; base skills only: {'off-topic': 9, 'disliked-category': 9, 'not-shippable': 46, 'too-expensive': 46, 'attention-budget': 581, 'unsafe': 55, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.981 | 122.0 |
| subscribers | 19 | 1.0 | 34.2 |
| private | 5 | 1.0 | 9.2 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 19 | 2 / 17 / 0 / 0 | 3 | 12 | 0 | 0.9762 | 42 | 39 | 2320 |
| 1 | 27 | 12 / 15 / 0 / 0 | 4 | 9 | 0 | 0.4294 | 364 | 60 | 1694 |
| 2 | 45 | 22 / 21 / 2 / 0 | 6 | 12 | 0 | 0.3806 | 369 | 61 | 1976 |
| 3 | 37 | 18 / 15 / 4 / 0 | 5 | 12 | 0 | 0.3983 | 353 | 60 | 1776 |
| 4 | 46 | 22 / 18 / 6 / 0 | 3 | 12 | 0 | 0.4246 | 363 | 61 | 1952 |
| 5 | 51 | 21 / 21 / 9 / 0 | 4 | 11 | 0 | 0.4331 | 350 | 62 | 2041 |
| 6 | 23 | 10 / 8 / 5 / 0 | 5 | 5 | 0 | 0.8158 | 114 | 60 | 1032 |
| 7 | 19 | 8 / 5 / 6 / 0 | 5 | 2 | 0 | 0.7835 | 97 | 60 | 971 |
| 8 | 23 | 9 / 13 / 1 / 0 | 3 | 0 | 0 | 0.6786 | 84 | 60 | 1034 |
| 9 | 32 | 23 / 6 / 3 / 0 | 4 | 0 | 0 | 0.4372 | 386 | 60 | 1790 |
| 10 | 37 | 25 / 5 / 7 / 0 | 5 | 0 | 0 | 0.462 | 371 | 62 | 1730 |
| 11 | 32 | 25 / 2 / 5 / 0 | 3 | 0 | 0 | 0.5186 | 350 | 61 | 1592 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.646 | 69 | 0.464 | 0 | 7 | 0 | 22.36 | 0 | 0.386 | - |
| c31 | creator | information | True | 0.722 | 82 | 0.476 | 0 | 8 | 0 | 18.95 | 0 | 0.533 | - |
| c38 | creator | information | True | 0.604 | 72 | 0.493 | 0 | 4 | 0 | 14.45 | 0 | 0.267 | - |
| c15 | creator | information | True | 0.661 | 62 | 0.565 | 0 | 6 | 0 | 13.68 | 0 | 0.315 | - |
| c00 | creator | information | True | 0.647 | 47 | 0.511 | 2 | 5 | 0 | 9.84 | 0 | 0.318 | - |
| c23 | creator | information | True | 0.596 | 70 | 0.5 | 0 | 4 | 0 | 8.09 | 0 | 0.279 | - |
| tickstream | data | information | True | 0.644 | 34 | 0.882 | 0 | 18 | 0 | 21.27 | 0 | 0.798 | - |
| signalbase | data | information | True | 0.739 | 26 | 0.84 | 0 | 11 | 0 | 13.89 | 0 | 0.487 | - |
| fieldwire | data | information | True | 0.905 | 37 | 0.967 | 0 | 8 | 0 | 10.03 | 0 | 0.568 | - |
| openfield | data | information | True | 0.667 | 24 | 0.682 | 0 | 6 | 0 | 7.05 | 0 | 0.531 | - |
| ridgeline | maker | physical | True | 0.919 | 108 | 0.519 | 0 | 38 | 0 | 1492.26 | 0 | 0.891 | - |
| circuitry | maker | physical | True | 0.69 | 65 | 0.27 | 2 | 15 | 0 | 1060.63 | 0 | 0.645 | - |
| ampere | maker | physical | True | 0.926 | 66 | 0.391 | 0 | 15 | 0 | 1056.31 | 0 | 0.676 | - |
| wattage | maker | physical | True | 0.744 | 70 | 0.217 | 4 | 15 | 0 | 908.55 | 0 | 0.542 | - |
| voltmart | maker | physical | True | 0.822 | 67 | 0.242 | 0 | 12 | 0 | 814.72 | 0 | 0.626 | - |
| beanery | maker | physical | True | 0.783 | 82 | 0.6 | 1 | 28 | 0 | 644.68 | 0 | 0.737 | - |
| summit-gear | maker | physical | True | 0.587 | 60 | 0.448 | 1 | 12 | 0 | 545.38 | 0 | 0.6 | - |
| trailhead | maker | physical | True | 0.574 | 63 | 0.333 | 4 | 11 | 0 | 531.18 | 0 | 0.618 | - |
| kettle-co | maker | physical | True | 0.687 | 84 | 0.325 | 3 | 18 | 0 | 473.73 | 0 | 0.516 | - |
| loomworks | maker | physical | True | 0.583 | 39 | 0.579 | 0 | 12 | 0 | 399.55 | 0 | 0.536 | - |
| claywork | maker | physical | True | 0.711 | 56 | 0.518 | 2 | 11 | 0 | 292.8 | 0 | 0.455 | - |
| weft | maker | physical | True | 0.706 | 25 | 0.458 | 0 | 7 | 0 | 263.75 | 0 | 0.532 | - |
| inkwell | maker | physical | True | 0.773 | 62 | 0.377 | 2 | 15 | 0 | 255.84 | 0 | 0.475 | - |
| roast-lab | maker | physical | True | 0.842 | 37 | 0.595 | 0 | 12 | 0 | 245.4 | 0 | 0.571 | - |
| pagehouse | maker | physical | True | 0.835 | 59 | 0.603 | 0 | 11 | 0 | 185.22 | 0 | 0.447 | - |
| hearth | maker | physical | True | 0.665 | 37 | 0.243 | 3 | 7 | 0 | 165.75 | 0 | 0.271 | - |
| drip-house | maker | physical | True | 0.833 | 38 | 0.243 | 1 | 5 | 0 | 137.7 | 0 | 0.307 | - |
| bindery | maker | physical | True | 0.664 | 36 | 0.417 | 0 | 8 | 0 | 130.16 | 0 | 0.32 | - |
| brandz-outlet | maker | physical | False | 0.05 | 706 | 0.03 | 26 | 2 | 14 | 67.67 | 0 | 0.005 | scam-risk |
| folio | maker | physical | True | 0.583 | 18 | 0.556 | 0 | 4 | 0 | 63.47 | 0 | 0.2 | - |
| pitchside | media | information | True | 0.796 | 106 | 0.61 | 0 | 16 | 0 | 48.33 | 0 | 0.577 | - |
| pantry-notes | media | information | True | 0.609 | 49 | 0.469 | 1 | 4 | 0 | 21.85 | 0 | 0.191 | - |
| lab-notes | media | information | True | 0.795 | 101 | 0.366 | 1 | 5 | 0 | 21.78 | 0 | 0.377 | - |
| orbit-digest | media | information | True | 0.846 | 72 | 0.408 | 0 | 7 | 0 | 20.01 | 0 | 0.438 | - |
| fulltime-report | media | information | True | 0.632 | 84 | 0.381 | 3 | 5 | 0 | 19.53 | 0 | 0.316 | - |
| gradient-post | media | information | True | 0.947 | 126 | 0.476 | 3 | 5 | 0 | 13.59 | 0 | 0.419 | - |
| wok-and-whisk | media | information | True | 0.791 | 124 | 0.508 | 0 | 4 | 0 | 13.1 | 0 | 0.314 | - |
| macro-desk | media | information | True | 0.591 | 58 | 0.293 | 3 | 2 | 0 | 7.34 | 0 | 0.158 | - |
| inference-weekly | media | information | True | 0.615 | 94 | 0.298 | 0 | 1 | 0 | 5.01 | 0 | 0.268 | - |
| ledger-line | media | information | True | 0.675 | 60 | 0.383 | 1 | 0 | 0 | 0 | 0 | 0.092 | - |
| alpha-leaks | media | information | False | 0.25 | 100 | 0.28 | 1 | 0 | 0 | 0 | 0 | 0.132 | - |
| bench-lab | reviewer | information | True | 0.8 | 129 | 0.287 | 0 | 0 | 0 | 0 | 0 | 0.525 | - |
| trail-tested | reviewer | information | True | 0.8 | 126 | 0.373 | 0 | 0 | 0 | 0 | 0 | 0.514 | - |
| fair-test | reviewer | information | True | 0.8 | 122 | 0.443 | 0 | 0 | 0 | 0 | 0 | 0.508 | - |
| north-bench | reviewer | information | True | 0.8 | 129 | 0.481 | 0 | 0 | 0 | 0 | 0 | 0.559 | - |
| deal-radar | reviewer | information | False | 0.1 | 15 | 0.333 | 0 | 0 | 0 | 0 | 0 | 0.216 | - |
| millworks | supplier | physical | True | 0.778 | 28 | 0.926 | 0 | 3 | 0 | 1570.9 | 0 | 1.0 | - |
| fibreline | supplier | physical | True | 0.616 | 27 | 0.962 | 0 | 1 | 0 | 752.62 | 0 | 0.613 | - |
| siliconyard | supplier | physical | True | 0.886 | 26 | 0.52 | 0 | 1 | 0 | 583.87 | 0 | 0.597 | - |
| highland-coop | supplier | physical | True | 0.802 | 44 | 0.767 | 0 | 1 | 0 | 283.77 | 0 | 0.719 | - |
| evergrade | supplier | physical | True | 0.678 | 42 | 0.878 | 0 | 1 | 0 | 269.45 | 0 | 0.573 | - |
| terra-agri | supplier | physical | True | 0.625 | 44 | 0.953 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 34 | 0.912 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 23 | 0.261 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` fusion progress recap: principal's interest in 'science' is 0.69; utility 0.65; recommended by a friend; x_rank position 2
- `accept` [test] sci-fi novel: principal's interest in 'books' is 0.69; utility 0.58; x_rank position 8
- `accept` notes on LLM inference costs: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` [report] Kyoto on a budget: principal's interest in 'travel' is 0.87; utility 0.81
- `accept` linen sheets: principal's interest in 'home' is 0.57; utility 0.52
- `accept` rates outlook: principal's interest in 'markets' is 0.33; utility 0.30; recommended by a friend
- `reject` [report] agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` [report] notes on LLM inference costs: relevant, but attention for this tick is used up
- `block` did:key:z6MkupzofRXPEBQvGCmukU43q9FTDTq14HNNcCGfMLrTMn5S: only 12% of 6 proposals were worth the principal's attention
- `accept` poetry collection: principal's interest in 'books' is 0.85; utility 0.75
- `accept` [test] wool socks: principal's interest in 'apparel' is 0.74; utility 0.64; recommended by a friend
- `accept` [test] wireless earbuds: principal's interest in 'electronics' is 0.48; utility 0.39; recommended by a friend
- `produce` coffee: 12 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.78 vs limit 20.02
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 7 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 44%
- `produce` electronics: 6 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 33%
