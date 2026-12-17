# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 202 | 6817.68 |
| buyer-pull | 0 | 0 |
| friend | 54 | 1244.9 |
| reviewer | 0 | 0 |

Sellers approached buyers 3438 times; 0.4469 of the answered proposals were let through; 17.0 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 61 of 93 met (0.656), 0.672 of those in the round they came up. 17 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 142 | 142 | 5807.39 |
| physical | supplier -> maker | 3 | 120 | 1938.8 |
| information | media -> person | 51 | 51 | 202.37 |
| information | creator -> person | 32 | 32 | 78.52 |
| information | data -> media | 28 | 28 | 35.5 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 108, 'media': 451, 'reviewer': 0, 'creator': 207}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 13 | 259.1 | 0 | 0 | 70 | 0 | 58.9 |
| pagehouse | maker | 3 | 47.13 | 0 | 0 | 27 | 0 | 10.83 |
| voltmart | maker | 12 | 810.16 | 0 | 0 | 78 | 0 | 216.16 |
| ridgeline | maker | 13 | 525.04 | 1 | 569.2 | 74 | 0 | 137.29 |
| loomworks | maker | 4 | 125.18 | 0 | 0 | 32 | 0 | 26.18 |
| hearth | maker | 6 | 138.95 | 0 | 0 | 41 | 0 | 31.15 |
| kettle-co | maker | 1 | 28.03 | 0 | 0 | 59 | 0 | 8.78 |
| inkwell | maker | 5 | 79.7 | 0 | 0 | 30 | 0 | 19.2 |
| circuitry | maker | 0 | 0 | 0 | 0 | 15 | 0 | 0 |
| summit-gear | maker | 5 | 214.09 | 0 | 0 | 67 | 0 | 49.09 |
| roast-lab | maker | 8 | 181.54 | 0 | 0 | 68 | 0 | 58.34 |
| bindery | maker | 2 | 34.14 | 0 | 0 | 29 | 0 | 9.94 |
| ampere | maker | 23 | 1762.49 | 1 | 1076.8 | 87 | 0 | 623.99 |
| trailhead | maker | 6 | 253.12 | 0 | 0 | 70 | 0 | 55.12 |
| weft | maker | 7 | 226.16 | 0 | 0 | 49 | 0 | 52.91 |
| claywork | maker | 8 | 195.78 | 0 | 0 | 55 | 0 | 41.78 |
| drip-house | maker | 17 | 394.55 | 1 | 292.8 | 121 | 0 | 109.65 |
| folio | maker | 2 | 33.22 | 0 | 0 | 14 | 0 | 9.02 |
| wattage | maker | 7 | 418.37 | 0 | 0 | 67 | 0 | 102.12 |
| inference-weekly | media | 1 | 4.87 | 2 | 2.52 | 47 | 0 | - |
| macro-desk | media | 1 | 5.87 | 1 | 1.19 | 73 | 0 | - |
| lab-notes | media | 3 | 13.32 | 3 | 3.84 | 90 | 0 | - |
| pitchside | media | 0 | 0 | 0 | 0 | 54 | 0 | - |
| wok-and-whisk | media | 12 | 30.82 | 5 | 6.36 | 115 | 0 | - |
| gradient-post | media | 2 | 7.16 | 4 | 5.27 | 61 | 0 | - |
| ledger-line | media | 11 | 32.66 | 1 | 1.19 | 104 | 0 | - |
| orbit-digest | media | 14 | 59.4 | 6 | 7.67 | 78 | 0 | - |
| fulltime-report | media | 5 | 26.72 | 3 | 3.57 | 82 | 0 | - |
| pantry-notes | media | 2 | 11.07 | 3 | 3.89 | 108 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fair-test | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| north-bench | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 3 | 6.47 | 1 | 65.43 | 30 | 0 | - |
| c08 | creator | 7 | 16.37 | 5 | 293.66 | 55 | 0 | - |
| c15 | creator | 8 | 17.68 | 7 | 306.76 | 76 | 0 | - |
| c23 | creator | 4 | 10.66 | 0 | 0 | 82 | 0 | - |
| c31 | creator | 4 | 7.4 | 7 | 344.33 | 48 | 0 | - |
| c38 | creator | 6 | 16.67 | 5 | 104.49 | 87 | 0 | - |

## Supply chain (derived demand)

- input_orders: 31
- goods_lots: 3
- goods_units: 120
- goods_spend: 1938.8
- datasets_bought: 28
- data_spend: 35.5
- mean_discount_off_list: 0.1738
- quotes_compared_per_order: 1.67
- production_blocked: 15
- shortages_reported: 15
- input_needs_opened: 38
- orders_by_first_touch: {'seller-push': 31}
- makers_units_sold: 142
- makers_units_unsold: 781
- makers_unsold_at_cost: 19147.15
- makers_inputs_left: 637
- makers_markdowns: 244

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 39 | 0.524 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| fair-test | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| north-bench | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 31 | 0.437 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 35
- mean_true_quality_bought: 0.8032
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8062.58 |
| deals_completed | 256 |
| deals_refunded | 3 |
| platform_fee | 0.0 |
| escrow_fees | 46.62 |
| deals_by_escrow | {'escrow-a': 183, 'escrow-b': 73} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 57.74 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 640 |
| needs_created | 114 |
| a2a_messages | 15570 |
| intents | 0 |
| forwards | 960 |
| blocks | 64 |
| subscriptions | 239 |
| honest_proposals | 2644 |
| honest_acceptance | 0.5614 |
| reputation_vs_quality_spearman | 0.437 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.61 | 0.7393 | 0.0115 | 3.14 | 0.721 | 0.0 | 5.61 | 81.88 |
| base skills only | 23 | 0.5955 | 0.7161 | 0.0202 | 2.51 | 0.6 | 0.0 | 4.17 | 60.6 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 6, 'disliked-category': 1, 'attention-budget': 580, 'too-expensive': 52, 'unsafe': 108, 'blocked': 2}; base skills only: {'too-expensive': 36, 'off-topic': 22, 'attention-budget': 350, 'disliked-category': 7, 'not-shippable': 11, 'unsafe': 30, 'blocked': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.893 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.804 | 103.8 |
| subscribers | 19 | 0.552 | 22.7 |
| private | 5 | 0.0 | 11.4 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 3 / 0 / 1 / 0 | 1 | 0 | 0 | 0.8033 | 61 | 48 | 2082 |
| 1 | 23 | 21 / 0 / 2 / 0 | 6 | 0 | 1 | 0.5208 | 300 | 60 | 1378 |
| 2 | 21 | 18 / 0 / 3 / 0 | 4 | 0 | 0 | 0.5 | 313 | 60 | 1400 |
| 3 | 37 | 27 / 0 / 10 / 0 | 4 | 0 | 0 | 0.5017 | 293 | 60 | 1549 |
| 4 | 28 | 21 / 0 / 7 / 0 | 2 | 0 | 0 | 0.5 | 298 | 60 | 1447 |
| 5 | 34 | 32 / 0 / 2 / 0 | 4 | 0 | 2 | 0.554 | 289 | 60 | 1482 |
| 6 | 10 | 5 / 0 / 5 / 0 | 0 | 0 | 1 | 0.8514 | 74 | 60 | 686 |
| 7 | 11 | 5 / 0 / 6 / 0 | 2 | 0 | 1 | 0.8936 | 48 | 60 | 551 |
| 8 | 10 | 4 / 0 / 6 / 0 | 0 | 0 | 4 | 0.9714 | 35 | 60 | 494 |
| 9 | 31 | 26 / 0 / 5 / 0 | 3 | 0 | 3 | 0.58 | 319 | 60 | 1618 |
| 10 | 20 | 17 / 0 / 3 / 0 | 3 | 0 | 1 | 0.5286 | 315 | 60 | 1393 |
| 11 | 27 | 23 / 0 / 4 / 0 | 2 | 0 | 2 | 0.5813 | 299 | 60 | 1490 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c15 | creator | information | True | 0.6 | 76 | 0.6 | 0 | 8 | 0 | 17.68 | 0 | 0.522 | - |
| c38 | creator | information | True | 0.701 | 87 | 0.586 | 0 | 6 | 0 | 16.67 | 0 | 0.513 | - |
| c08 | creator | information | True | 0.685 | 55 | 0.564 | 0 | 7 | 0 | 16.37 | 0 | 0.471 | - |
| c23 | creator | information | True | 0.628 | 82 | 0.573 | 0 | 4 | 0 | 10.66 | 0 | 0.364 | - |
| c31 | creator | information | True | 0.786 | 48 | 0.375 | 1 | 4 | 0 | 7.4 | 0 | 0.507 | - |
| c00 | creator | information | True | 0.518 | 30 | 0.5 | 1 | 3 | 0 | 6.47 | 0 | 0.332 | - |
| fieldwire | data | information | True | 0.627 | 41 | 1.0 | 0 | 16 | 0 | 20.47 | 0 | 0.878 | - |
| tickstream | data | information | True | 0.655 | 32 | 0.962 | 0 | 7 | 0 | 8.76 | 0 | 0.706 | - |
| signalbase | data | information | True | 0.689 | 30 | 0.852 | 0 | 3 | 0 | 3.66 | 0 | 0.171 | - |
| openfield | data | information | True | 0.917 | 35 | 0.741 | 0 | 2 | 0 | 2.33 | 0 | 0.423 | - |
| ampere | maker | physical | True | 0.896 | 87 | 0.855 | 0 | 23 | 0 | 1762.49 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.949 | 78 | 0.63 | 1 | 12 | 0 | 810.16 | 0 | 0.64 | - |
| ridgeline | maker | physical | True | 0.853 | 74 | 0.585 | 3 | 13 | 0 | 525.04 | 0 | 0.726 | - |
| wattage | maker | physical | True | 0.78 | 67 | 0.365 | 4 | 7 | 0 | 418.37 | 0 | 0.401 | - |
| drip-house | maker | physical | True | 0.58 | 121 | 0.602 | 1 | 17 | 0 | 394.55 | 0 | 0.682 | - |
| beanery | maker | physical | True | 0.887 | 70 | 0.449 | 2 | 13 | 0 | 259.1 | 0 | 0.509 | - |
| trailhead | maker | physical | True | 0.904 | 70 | 0.379 | 3 | 6 | 0 | 253.12 | 0 | 0.363 | - |
| weft | maker | physical | True | 0.567 | 49 | 0.592 | 0 | 7 | 0 | 226.16 | 0 | 0.389 | - |
| summit-gear | maker | physical | True | 0.869 | 67 | 0.328 | 1 | 5 | 0 | 214.09 | 0 | 0.362 | - |
| claywork | maker | physical | True | 0.859 | 55 | 0.5 | 2 | 8 | 0 | 195.78 | 0 | 0.367 | - |
| roast-lab | maker | physical | True | 0.754 | 68 | 0.418 | 1 | 8 | 0 | 181.54 | 0 | 0.388 | - |
| hearth | maker | physical | True | 0.635 | 41 | 0.488 | 0 | 6 | 0 | 138.95 | 0 | 0.253 | - |
| loomworks | maker | physical | True | 0.593 | 32 | 0.63 | 0 | 4 | 0 | 125.18 | 0 | 0.243 | - |
| inkwell | maker | physical | True | 0.585 | 30 | 0.467 | 0 | 5 | 0 | 79.7 | 0 | 0.167 | - |
| pagehouse | maker | physical | True | 0.552 | 27 | 0.4 | 0 | 3 | 0 | 47.13 | 0 | 0.108 | - |
| bindery | maker | physical | True | 0.704 | 29 | 0.385 | 2 | 2 | 0 | 34.14 | 0 | 0.207 | - |
| folio | maker | physical | True | 0.799 | 14 | 0.429 | 1 | 2 | 0 | 33.22 | 0 | 0.131 | - |
| kettle-co | maker | physical | True | 0.718 | 59 | 0.121 | 4 | 1 | 0 | 28.03 | 0 | 0.188 | - |
| circuitry | maker | physical | True | 0.604 | 15 | 0.154 | 1 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 708 | 0.031 | 32 | 0 | 3 | 0 | 0 | 0.0 | scam-risk |
| orbit-digest | media | information | True | 0.786 | 78 | 0.513 | 0 | 14 | 0 | 59.4 | 0 | 0.542 | - |
| ledger-line | media | information | True | 0.942 | 104 | 0.567 | 0 | 11 | 0 | 32.66 | 0 | 0.551 | - |
| wok-and-whisk | media | information | True | 0.574 | 115 | 0.574 | 1 | 12 | 0 | 30.82 | 0 | 0.441 | - |
| fulltime-report | media | information | True | 0.83 | 82 | 0.354 | 0 | 5 | 0 | 26.72 | 0 | 0.45 | - |
| lab-notes | media | information | True | 0.662 | 90 | 0.578 | 1 | 3 | 0 | 13.32 | 0 | 0.332 | - |
| pantry-notes | media | information | True | 0.789 | 108 | 0.486 | 0 | 2 | 0 | 11.07 | 0 | 0.464 | - |
| gradient-post | media | information | True | 0.587 | 61 | 0.623 | 0 | 2 | 0 | 7.16 | 0 | 0.293 | - |
| macro-desk | media | information | True | 0.641 | 73 | 0.411 | 0 | 1 | 0 | 5.87 | 0 | 0.213 | - |
| inference-weekly | media | information | True | 0.922 | 47 | 0.66 | 0 | 1 | 0 | 4.87 | 0 | 0.3 | - |
| pitchside | media | information | True | 0.85 | 54 | 0.278 | 1 | 0 | 0 | 0 | 0 | 0.136 | - |
| alpha-leaks | media | information | False | 0.25 | 86 | 0.453 | 1 | 0 | 0 | 0 | 0 | 0.079 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.615 | 35 | 0.857 | 0 | 1 | 0 | 1071.42 | 0 | 0.964 | - |
| siliconyard | supplier | physical | True | 0.762 | 34 | 0.765 | 0 | 1 | 0 | 566.35 | 0 | 0.707 | - |
| terra-agri | supplier | physical | True | 0.763 | 44 | 0.955 | 0 | 1 | 0 | 291.34 | 0 | 0.668 | - |
| millworks | supplier | physical | True | 0.779 | 28 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.633 | 34 | 0.882 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.829 | 40 | 0.795 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.605 | 18 | 0.941 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.667 | 30 | 0.6 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` usb-c hub: principal's interest in 'electronics' is 0.93; utility 0.90
- `accept` FX weekly: principal's interest in 'markets' is 0.85; utility 0.77
- `accept` FX weekly: principal's interest in 'markets' is 0.85; utility 0.77
- `accept` knife skills guide: principal's interest in 'cooking' is 0.57; utility 0.52
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.57; utility 0.52; recommended by a friend
- `accept` commodities note: principal's interest in 'markets' is 0.53; utility 0.47; recommended by a friend
- `reject` [report] spice blending: relevant, but attention for this tick is used up
- `reject` commodities note: relevant, but attention for this tick is used up
- `reject` [report] knife skills guide: relevant, but attention for this tick is used up
- `reject` sci-fi novel: does not ship to the principal
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.69; utility 0.64
- `accept` training science: principal's interest in 'sports' is 0.48; utility 0.42; recommended by a friend
- `produce` coffee: 7 agents interested in coffee, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 10 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 38%
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 13 agents interested in electronics, 12 not reached yet, 0 open intents, acceptance so far 56%
