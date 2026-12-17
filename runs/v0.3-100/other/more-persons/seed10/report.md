# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 291 | 13958.21 |
| buyer-pull | 67 | 1712.39 |
| friend | 62 | 1034.72 |
| reviewer | 36 | 1209.1 |

Sellers approached buyers 3513 times; 0.5277 of the answered proposals were let through; 12.1 proposals per deal that began with one.
Buyers went looking 597 times (local search 485, asked producers 14, asked friends 0, asked reviewers 94, broadcast 4 intents); 8.9 lookups per deal that began with one.
Persons' needs: 149 of 163 met (0.914), 0.886 of those in the round they came up. 18 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 295 | 295 | 10832.11 |
| physical | supplier -> maker | 11 | 440 | 5820.0 |
| physical | maker -> reviewer | 25 | 25 | 889.75 |
| information | media -> person | 67 | 67 | 264.4 |
| information | creator -> person | 38 | 38 | 85.07 |
| information | data -> media | 20 | 20 | 23.09 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 30, 'media': 494, 'reviewer': 164, 'creator': 167}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 20 | 456.33 | 1 | 283.2 | 88 | 1 | 148.33 |
| pagehouse | maker | 31 | 517.99 | 1 | 225.2 | 90 | 1 | 143.86 |
| voltmart | maker | 11 | 800.54 | 1 | 1138.4 | 79 | 0 | 256.04 |
| ridgeline | maker | 44 | 1915.89 | 1 | 714 | 154 | 0 | 612.69 |
| loomworks | maker | 33 | 1290.08 | 2 | 950.4 | 129 | 2 | 489.53 |
| hearth | maker | 46 | 1211.84 | 1 | 344.8 | 151 | 1 | 395.46 |
| kettle-co | maker | 54 | 1368.82 | 1 | 345.2 | 160 | 1 | 427.0 |
| inkwell | maker | 23 | 391.52 | 1 | 225.2 | 90 | 1 | 114.19 |
| circuitry | maker | 29 | 2085.98 | 1 | 900.4 | 147 | 1 | 650.48 |
| summit-gear | maker | 27 | 1439.27 | 1 | 693.2 | 126 | 0 | 550.28 |
| inference-weekly | media | 13 | 38.23 | 3 | 3.59 | 150 | 0 | - |
| macro-desk | media | 4 | 17.59 | 3 | 3.24 | 108 | 1 | - |
| lab-notes | media | 19 | 81.97 | 7 | 8.04 | 146 | 6 | - |
| pitchside | media | 11 | 37.95 | 3 | 3.42 | 153 | 5 | - |
| wok-and-whisk | media | 20 | 74.8 | 4 | 4.8 | 182 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 497.73 | 132 | 34 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 324.01 | 117 | 44 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 37 | 2 | - |
| c00 | creator | 9 | 22.92 | 6 | 168.37 | 92 | 2 | - |
| c23 | creator | 10 | 26.54 | 3 | 21.92 | 91 | 7 | - |
| c45 | creator | 19 | 32.08 | 6 | 72.69 | 87 | 14 | - |

## Supply chain (derived demand)

- input_orders: 31
- goods_lots: 11
- goods_units: 440
- goods_spend: 5820.0
- datasets_bought: 20
- data_spend: 23.09
- mean_discount_off_list: 0.1849
- quotes_compared_per_order: 1.73
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 32
- orders_by_first_touch: {'seller-push': 25, 'buyer-pull': 6}
- makers_units_sold: 318
- makers_units_unsold: 531
- makers_unsold_at_cost: 13887.01
- makers_inputs_left: 371
- makers_markdowns: 90

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 497.73 | 13 | 0.056 | 94 | 63.91 | 39 | 51 | 0.611 |
| trail-tested | True | 10 | 324.01 | 10 | 0.051 | 88 | 8.78 | 11 | 39 | 0.541 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 6 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 93
- mean_true_quality_bought: 0.7005
- share_bought_with_test_results: 0.742
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 50
- evidence_requests: 94

## Totals

| metric | value |
|---|---|
| gmv | 17914.42 |
| deals_completed | 456 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 97.82 |
| deals_by_escrow | {'escrow-a': 355, 'escrow-b': 101} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 124.82 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 371 |
| needs_created | 196 |
| a2a_messages | 20287 |
| intents | 4 |
| forwards | 1403 |
| blocks | 50 |
| subscriptions | 389 |
| honest_proposals | 2586 |
| honest_acceptance | 0.6777 |
| reputation_vs_quality_spearman | 0.47 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 34 | 0.5593 | 0.6834 | 0.0234 | 3.67 | 0.9 | 0.0 | 6.29 | 70.47 |
| base skills only | 34 | 0.5389 | 0.6405 | 0.0311 | 2.99 | 0.932 | 0.0 | 5.47 | 46.39 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 61, 'attention-budget': 440, 'disliked-category': 2, 'too-expensive': 84, 'unsafe': 168, 'blocked': 2}; base skills only: {'off-topic': 19, 'attention-budget': 259, 'too-expensive': 63, 'not-shippable': 6, 'disliked-category': 13, 'unsafe': 134, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.881 after learning vs 0.901 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 41 | 0.913 | 68.4 |
| subscribers | 20 | 0.933 | 20.2 |
| private | 7 | 0.867 | 8.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 20 | 7 / 11 / 2 / 0 | 0 | 5 | 0 | 0.8889 | 63 | 60 | 2687 |
| 1 | 36 | 21 / 11 / 2 / 2 | 3 | 2 | 0 | 0.6667 | 271 | 60 | 1775 |
| 2 | 58 | 42 / 12 / 4 / 0 | 2 | 6 | 0 | 0.6632 | 289 | 60 | 2192 |
| 3 | 56 | 40 / 6 / 7 / 3 | 4 | 5 | 0 | 0.6493 | 290 | 60 | 2053 |
| 4 | 41 | 22 / 12 / 5 / 2 | 1 | 6 | 0 | 0.6416 | 280 | 62 | 1747 |
| 5 | 41 | 30 / 1 / 6 / 4 | 2 | 0 | 0 | 0.6766 | 276 | 61 | 1802 |
| 6 | 27 | 16 / 3 / 2 / 6 | 5 | 0 | 0 | 0.7339 | 110 | 60 | 1076 |
| 7 | 18 | 9 / 3 / 1 / 5 | 1 | 1 | 0 | 0.8718 | 79 | 61 | 874 |
| 8 | 25 | 12 / 2 / 4 / 7 | 4 | 0 | 0 | 0.7183 | 71 | 60 | 893 |
| 9 | 39 | 34 / 2 / 3 / 0 | 4 | 0 | 0 | 0.7185 | 271 | 60 | 1636 |
| 10 | 52 | 30 / 3 / 15 / 4 | 4 | 0 | 0 | 0.6336 | 293 | 60 | 1792 |
| 11 | 43 | 28 / 1 / 11 / 3 | 1 | 0 | 0 | 0.6436 | 293 | 60 | 1760 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c45 | creator | information | True | 0.726 | 87 | 0.678 | 0 | 19 | 0 | 32.08 | 0 | 0.376 | - |
| c23 | creator | information | True | 0.751 | 91 | 0.505 | 0 | 10 | 0 | 26.54 | 0 | 0.392 | - |
| c00 | creator | information | True | 0.685 | 92 | 0.674 | 0 | 9 | 0 | 22.92 | 0 | 0.384 | - |
| tickstream | data | information | True | 0.745 | 20 | 0.85 | 0 | 11 | 0 | 12.7 | 0 | 0.615 | - |
| fieldwire | data | information | True | 0.76 | 16 | 0.812 | 0 | 9 | 0 | 10.19 | 0 | 0.618 | - |
| circuitry | maker | physical | True | 0.777 | 147 | 0.66 | 0 | 29 | 0 | 2085.98 | 0 | 0.663 | - |
| ridgeline | maker | physical | True | 0.644 | 154 | 0.68 | 0 | 44 | 0 | 1915.89 | 0 | 0.677 | - |
| summit-gear | maker | physical | True | 0.936 | 126 | 0.736 | 0 | 27 | 0 | 1439.27 | 0 | 0.7 | - |
| kettle-co | maker | physical | True | 0.64 | 160 | 0.755 | 0 | 54 | 0 | 1368.82 | 0 | 0.694 | - |
| loomworks | maker | physical | True | 0.909 | 129 | 0.824 | 0 | 33 | 0 | 1290.08 | 0 | 0.701 | - |
| hearth | maker | physical | True | 0.738 | 151 | 0.804 | 0 | 46 | 0 | 1211.84 | 0 | 0.677 | - |
| voltmart | maker | physical | True | 0.938 | 79 | 0.584 | 2 | 11 | 0 | 800.54 | 0 | 0.545 | - |
| pagehouse | maker | physical | True | 0.671 | 90 | 0.719 | 0 | 31 | 0 | 517.99 | 0 | 0.582 | - |
| beanery | maker | physical | True | 0.663 | 88 | 0.79 | 1 | 20 | 0 | 456.33 | 0 | 0.414 | - |
| inkwell | maker | physical | True | 0.793 | 90 | 0.761 | 0 | 23 | 0 | 391.52 | 0 | 0.504 | - |
| brandz-outlet | maker | physical | False | 0.05 | 724 | 0.05 | 38 | 2 | 13 | 67.67 | 0 | 0.004 | scam-risk |
| lab-notes | media | information | True | 0.683 | 146 | 0.555 | 1 | 19 | 0 | 81.97 | 0 | 0.419 | - |
| wok-and-whisk | media | information | True | 0.819 | 182 | 0.615 | 0 | 20 | 0 | 74.8 | 0 | 0.464 | - |
| inference-weekly | media | information | True | 0.861 | 150 | 0.573 | 0 | 13 | 0 | 38.23 | 0 | 0.481 | - |
| pitchside | media | information | True | 0.655 | 153 | 0.595 | 0 | 11 | 0 | 37.95 | 0 | 0.348 | - |
| macro-desk | media | information | True | 0.681 | 108 | 0.676 | 0 | 4 | 0 | 17.59 | 0 | 0.252 | - |
| alpha-leaks | media | information | False | 0.25 | 166 | 0.307 | 3 | 0 | 1 | 0 | 0 | 0.002 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 132 | 0.576 | 0 | 0 | 0 | 0 | 0 | 0.374 | - |
| trail-tested | reviewer | information | True | 0.8 | 117 | 0.59 | 0 | 0 | 0 | 0 | 0 | 0.406 | - |
| deal-radar | reviewer | information | False | 0.1 | 37 | 0.514 | 0 | 0 | 0 | 0 | 0 | 0.15 | - |
| millworks | supplier | physical | True | 0.656 | 16 | 1.0 | 0 | 6 | 0 | 2793.94 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.687 | 16 | 1.0 | 0 | 3 | 0 | 2372.08 | 0 | 0.855 | - |
| terra-agri | supplier | physical | True | 0.672 | 25 | 1.0 | 0 | 2 | 0 | 624.86 | 0 | 0.677 | - |
| evergrade | supplier | physical | True | 0.811 | 21 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` league preview: principal's interest in 'sports' is 0.81; utility 0.75; recommended by a friend
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.93; utility 0.73
- `accept` transfer rumours: principal's interest in 'sports' is 0.81; utility 0.70
- `accept` training science: principal's interest in 'sports' is 0.82; utility 0.75
- `accept` agent protocol deep dive: exploring 'ai', which the principal never rated
- `reject` spice blending: relevant, but attention for this tick is used up
- `reject` [report] agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` trail running shoes: above the principal's price ceiling
- `reject` RL fine-tuning tricks: relevant, but attention for this tick is used up
- `accept` commodities note: principal's interest in 'markets' is 0.88; utility 0.79
- `accept` water filter: principal's interest in 'outdoor' is 0.65; utility 0.56; recommended by a friend
- `accept` exoplanet roundup: exploring 'science', which the principal never rated
- `produce` coffee: 12 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 73%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.77, list 8.69 vs limit 26.5; also asking 1 other seller(s) for a price
- `produce` books: 11 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 72%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.71, list 6.93 vs limit 17.58; also asking 1 other seller(s) for a price
- `produce` electronics: 17 agents interested in electronics, 8 not reached yet, 1 open intents, acceptance so far 56%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.80, list 35.03 vs limit 66.44
