# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 278 | 12327.13 |
| buyer-pull | 67 | 2264.48 |
| friend | 64 | 1401.68 |
| reviewer | 35 | 953.88 |

Sellers approached buyers 3166 times; 0.5373 of the answered proposals were let through; 11.4 proposals per deal that began with one.
Buyers went looking 596 times (local search 471, asked producers 16, asked friends 0, asked reviewers 104, broadcast 5 intents); 8.9 lookups per deal that began with one.
Persons' needs: 146 of 160 met (0.912), 0.842 of those in the round they came up. 16 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 281 | 281 | 10078.7 |
| physical | supplier -> maker | 10 | 400 | 5686.4 |
| physical | maker -> reviewer | 22 | 22 | 774.37 |
| information | media -> person | 80 | 80 | 295.17 |
| information | creator -> person | 33 | 33 | 91.21 |
| information | data -> media | 18 | 18 | 21.32 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 527, 'reviewer': 170, 'creator': 199}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 26 | 545.69 | 1 | 271.6 | 143 | 1 | 145.29 |
| pagehouse | maker | 7 | 126.88 | 0 | 0 | 24 | 0 | 42.18 |
| voltmart | maker | 12 | 792.49 | 1 | 954 | 39 | 0 | 201.64 |
| ridgeline | maker | 42 | 1706.09 | 1 | 437.6 | 79 | 1 | 493.34 |
| loomworks | maker | 20 | 639.46 | 1 | 435.6 | 35 | 1 | 149.68 |
| hearth | maker | 34 | 873.06 | 0 | 0 | 150 | 0 | 284.01 |
| kettle-co | maker | 63 | 1675.98 | 2 | 629.2 | 160 | 2 | 589.5 |
| inkwell | maker | 47 | 923.68 | 1 | 214 | 108 | 1 | 374.98 |
| circuitry | maker | 32 | 2390.67 | 2 | 2109.2 | 100 | 0 | 807.78 |
| summit-gear | maker | 18 | 940.7 | 1 | 635.2 | 37 | 1 | 346.7 |
| inference-weekly | media | 19 | 61.45 | 5 | 6.13 | 135 | 1 | - |
| macro-desk | media | 25 | 65.6 | 4 | 4.76 | 155 | 2 | - |
| lab-notes | media | 19 | 72.99 | 4 | 4.79 | 188 | 2 | - |
| pitchside | media | 11 | 51.92 | 4 | 4.48 | 106 | 7 | - |
| wok-and-whisk | media | 6 | 32.91 | 1 | 1.16 | 142 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 309.38 | 132 | 29 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 396.98 | 132 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 23 | 2 | - |
| c00 | creator | 9 | 16.83 | 3 | 93.29 | 92 | 8 | - |
| c23 | creator | 18 | 60.68 | 1 | 34.77 | 92 | 2 | - |
| c45 | creator | 6 | 11.15 | 10 | 223.95 | 89 | 6 | - |

## Supply chain (derived demand)

- input_orders: 28
- goods_lots: 10
- goods_units: 400
- goods_spend: 5686.4
- datasets_bought: 18
- data_spend: 21.32
- mean_discount_off_list: 0.173
- quotes_compared_per_order: 1.7
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 29
- orders_by_first_touch: {'seller-push': 27, 'buyer-pull': 1}
- makers_units_sold: 301
- makers_units_unsold: 462
- makers_unsold_at_cost: 13072.25
- makers_inputs_left: 417
- makers_markdowns: 92

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 309.38 | 9 | 0.042 | 102 | 32.34 | 25 | 56 | 0.651 |
| trail-tested | True | 11 | 396.98 | 11 | 0.031 | 103 | 30.98 | 28 | 41 | 0.587 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 101
- mean_true_quality_bought: 0.7834
- share_bought_with_test_results: 0.851
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 50
- evidence_requests: 104

## Totals

| metric | value |
|---|---|
| gmv | 16947.17 |
| deals_completed | 444 |
| deals_refunded | 21 |
| platform_fee | 0.0 |
| escrow_fees | 94.92 |
| deals_by_escrow | {'escrow-a': 309, 'escrow-b': 135} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 117.25 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 366 |
| needs_created | 192 |
| a2a_messages | 19004 |
| intents | 5 |
| forwards | 1194 |
| blocks | 52 |
| subscriptions | 359 |
| honest_proposals | 2250 |
| honest_acceptance | 0.7065 |
| reputation_vs_quality_spearman | 0.736 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 34 | 0.5036 | 0.6335 | 0.0298 | 3.38 | 0.904 | 0.0 | 6.06 | 65.57 |
| base skills only | 34 | 0.5012 | 0.6327 | 0.0329 | 2.84 | 0.922 | 0.0 | 5.53 | 45.34 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 105, 'disliked-category': 6, 'unsafe': 249, 'attention-budget': 272, 'too-expensive': 18, 'blocked': 1}; base skills only: {'too-expensive': 31, 'off-topic': 15, 'attention-budget': 185, 'disliked-category': 5, 'not-shippable': 71, 'unsafe': 120}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.879 after learning vs 0.898 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 41 | 0.947 | 60.6 |
| subscribers | 20 | 0.872 | 19.1 |
| private | 7 | 0.833 | 7.6 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 20 | 14 / 6 / 0 / 0 | 0 | 2 | 0 | 0.9114 | 81 | 60 | 2740 |
| 1 | 44 | 30 / 12 / 2 / 0 | 1 | 8 | 0 | 0.747 | 257 | 60 | 1779 |
| 2 | 47 | 29 / 9 / 6 / 3 | 4 | 6 | 0 | 0.659 | 266 | 60 | 1909 |
| 3 | 49 | 31 / 8 / 7 / 3 | 1 | 5 | 0 | 0.683 | 266 | 62 | 1911 |
| 4 | 45 | 31 / 2 / 10 / 2 | 2 | 1 | 0 | 0.6265 | 257 | 61 | 1874 |
| 5 | 34 | 21 / 4 / 8 / 1 | 3 | 0 | 0 | 0.6652 | 229 | 61 | 1469 |
| 6 | 21 | 15 / 1 / 2 / 3 | 4 | 0 | 0 | 0.8105 | 95 | 60 | 944 |
| 7 | 32 | 19 / 4 / 3 / 6 | 4 | 0 | 0 | 0.7912 | 91 | 60 | 1010 |
| 8 | 30 | 9 / 9 / 6 / 6 | 4 | 0 | 0 | 0.7258 | 62 | 60 | 950 |
| 9 | 43 | 30 / 4 / 2 / 7 | 2 | 0 | 0 | 0.7061 | 229 | 60 | 1541 |
| 10 | 45 | 27 / 7 / 9 / 2 | 1 | 0 | 0 | 0.7346 | 214 | 60 | 1555 |
| 11 | 34 | 22 / 1 / 9 / 2 | 2 | 0 | 1 | 0.6946 | 203 | 60 | 1322 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c23 | creator | information | True | 0.643 | 92 | 0.728 | 0 | 18 | 0 | 60.68 | 0 | 0.399 | - |
| c00 | creator | information | True | 0.742 | 92 | 0.707 | 0 | 9 | 0 | 16.83 | 0 | 0.36 | - |
| c45 | creator | information | True | 0.555 | 89 | 0.753 | 0 | 6 | 0 | 11.15 | 0 | 0.338 | - |
| tickstream | data | information | True | 0.892 | 20 | 0.85 | 0 | 12 | 0 | 14.02 | 0 | 0.657 | - |
| fieldwire | data | information | True | 0.941 | 18 | 0.938 | 0 | 6 | 0 | 7.12 | 0 | 0.592 | - |
| circuitry | maker | physical | True | 0.61 | 100 | 0.78 | 0 | 32 | 0 | 2390.67 | 0 | 0.738 | - |
| ridgeline | maker | physical | True | 0.911 | 79 | 0.821 | 0 | 42 | 0 | 1706.09 | 0 | 0.772 | - |
| kettle-co | maker | physical | True | 0.856 | 160 | 0.688 | 0 | 63 | 0 | 1675.98 | 0 | 0.88 | - |
| summit-gear | maker | physical | True | 0.688 | 37 | 0.865 | 0 | 18 | 0 | 940.7 | 0 | 0.533 | - |
| inkwell | maker | physical | True | 0.808 | 108 | 0.824 | 0 | 47 | 0 | 923.68 | 0 | 0.807 | - |
| hearth | maker | physical | True | 0.784 | 150 | 0.766 | 0 | 34 | 0 | 873.06 | 0 | 0.61 | - |
| voltmart | maker | physical | True | 0.593 | 39 | 0.718 | 1 | 12 | 0 | 792.49 | 0 | 0.567 | - |
| loomworks | maker | physical | True | 0.745 | 35 | 0.971 | 0 | 20 | 0 | 639.46 | 0 | 0.592 | - |
| beanery | maker | physical | True | 0.657 | 143 | 0.728 | 1 | 26 | 0 | 545.69 | 0 | 0.569 | - |
| pagehouse | maker | physical | True | 0.589 | 24 | 0.565 | 0 | 7 | 0 | 126.88 | 0 | 0.263 | - |
| brandz-outlet | maker | physical | False | 0.05 | 724 | 0.044 | 41 | 2 | 14 | 67.67 | 0 | 0.005 | scam-risk |
| lab-notes | media | information | True | 0.606 | 188 | 0.681 | 0 | 19 | 0 | 72.99 | 0 | 0.43 | - |
| macro-desk | media | information | True | 0.687 | 155 | 0.645 | 0 | 25 | 0 | 65.6 | 0 | 0.466 | - |
| inference-weekly | media | information | True | 0.67 | 135 | 0.615 | 0 | 19 | 0 | 61.45 | 0 | 0.346 | - |
| pitchside | media | information | True | 0.717 | 106 | 0.587 | 0 | 11 | 0 | 51.92 | 0 | 0.351 | - |
| wok-and-whisk | media | information | True | 0.564 | 142 | 0.62 | 0 | 6 | 0 | 32.91 | 0 | 0.373 | - |
| alpha-leaks | media | information | False | 0.25 | 169 | 0.399 | 6 | 0 | 7 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 132 | 0.598 | 0 | 0 | 0 | 0 | 0 | 0.423 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.576 | 0 | 0 | 0 | 0 | 0 | 0.426 | - |
| deal-radar | reviewer | information | False | 0.1 | 23 | 0.652 | 0 | 0 | 0 | 0 | 0 | 0.191 | - |
| evergrade | supplier | physical | True | 0.682 | 21 | 1.0 | 0 | 6 | 0 | 3795.32 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.759 | 14 | 1.0 | 0 | 2 | 0 | 1379.47 | 0 | 0.873 | - |
| terra-agri | supplier | physical | True | 0.847 | 23 | 0.957 | 0 | 2 | 0 | 483.17 | 0 | 0.855 | - |
| millworks | supplier | physical | True | 0.673 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [test] ceramic mug set: principal's interest in 'home' is 0.66; utility 0.54; recommended by a friend
- `accept` [test] trail running shoes: principal's interest in 'outdoor' is 0.80; utility 0.65
- `accept` ceramic mug set: principal's interest in 'home' is 0.68; utility 0.56
- `accept` [test] merino t-shirt: principal's interest in 'apparel' is 0.88; utility 0.73; recommended by a friend
- `accept` night train guide: free and matches need 'need a good read on night train guide (travel)' (fit 1.00)
- `accept` single-origin beans: principal's interest in 'coffee' is 0.74; utility 0.53; recommended by a friend
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.61; utility 0.54; x_rank position 3
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `accept` ceramic mug set: principal's interest in 'home' is 0.57; utility 0.52; recommended by a friend
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `reject` desk lamp: above the principal's price ceiling
- `produce` coffee: 18 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 70%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.71, list 8.11 vs limit 20.17; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 11 agents interested in electronics, 11 not reached yet, 1 open intents, acceptance so far 59%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.73, list 29.35 vs limit 62.47
