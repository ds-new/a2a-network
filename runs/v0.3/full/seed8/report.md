# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 100 | 4136.8 |
| buyer-pull | 49 | 1505.3 |
| friend | 11 | 241.87 |
| reviewer | 16 | 411.56 |

Sellers approached buyers 1704 times; 0.3969 of the answered proposals were let through; 17.0 proposals per deal that began with one.
Buyers went looking 303 times (local search 234, asked producers 22, asked friends 0, asked reviewers 41, broadcast 6 intents); 6.2 lookups per deal that began with one.
Persons' needs: 64 of 71 met (0.901), 0.797 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 104 | 104 | 3317.99 |
| physical | supplier -> maker | 4 | 160 | 2071.6 |
| physical | maker -> reviewer | 22 | 22 | 782.73 |
| information | media -> person | 26 | 26 | 94.09 |
| information | data -> media | 14 | 14 | 16.24 |
| information | creator -> person | 6 | 6 | 12.88 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 30, 'media': 154, 'reviewer': 62, 'creator': 75}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 10 | 202.76 | 0 | 0 | 61 | 0 | 48.76 |
| pagehouse | maker | 4 | 73.87 | 0 | 0 | 15 | 0 | 25.47 |
| voltmart | maker | 5 | 309.39 | 1 | 861.6 | 17 | 1 | 61.89 |
| ridgeline | maker | 21 | 878.24 | 1 | 432.8 | 55 | 1 | 273.1 |
| loomworks | maker | 2 | 68.28 | 1 | 433.2 | 1 | 1 | 21.45 |
| hearth | maker | 19 | 435.5 | 0 | 0 | 79 | 0 | 108.25 |
| kettle-co | maker | 31 | 713.26 | 1 | 344 | 71 | 0 | 193.51 |
| inkwell | maker | 14 | 239.25 | 0 | 0 | 40 | 0 | 69.85 |
| circuitry | maker | 6 | 425.03 | 0 | 0 | 18 | 0 | 128.03 |
| summit-gear | maker | 12 | 639.98 | 0 | 0 | 22 | 0 | 243.98 |
| inference-weekly | media | 2 | 6.36 | 2 | 2.28 | 77 | 1 | - |
| macro-desk | media | 6 | 14.86 | 2 | 2.56 | 47 | 0 | - |
| lab-notes | media | 9 | 30.45 | 5 | 5.76 | 88 | 3 | - |
| pitchside | media | 5 | 22.56 | 2 | 2.24 | 12 | 15 | - |
| wok-and-whisk | media | 4 | 18.53 | 3 | 3.4 | 45 | 7 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 315.29 | 56 | 29 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 399.43 | 67 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 5 | 2 | - |
| c00 | creator | 4 | 7.83 | 6 | 158.57 | 50 | 14 | - |
| c08 | creator | 0 | 0 | 7 | 279.61 | 66 | 8 | - |
| c16 | creator | 2 | 4.98 | 8 | 167.13 | 24 | 10 | - |

## Supply chain (derived demand)

- input_orders: 18
- goods_lots: 4
- goods_units: 160
- goods_spend: 2071.6
- datasets_bought: 14
- data_spend: 16.24
- mean_discount_off_list: 0.161
- quotes_compared_per_order: 1.75
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 20
- orders_by_first_touch: {'seller-push': 17, 'buyer-pull': 1}
- makers_units_sold: 124
- makers_units_unsold: 441
- makers_unsold_at_cost: 11882.83
- makers_inputs_left: 375
- makers_markdowns: 149

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 315.29 | 9 | 0.042 | 40 | 5.08 | 5 | 14 | 0.583 |
| trail-tested | True | 11 | 399.43 | 11 | 0.031 | 41 | 11.81 | 16 | 12 | 0.571 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 39
- mean_true_quality_bought: 0.8251
- share_bought_with_test_results: 0.846
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 13
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6295.53 |
| deals_completed | 176 |
| deals_refunded | 15 |
| platform_fee | 0.0 |
| escrow_fees | 34.51 |
| deals_by_escrow | {'escrow-a': 130, 'escrow-b': 46} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 24.88 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 419 |
| needs_created | 85 |
| a2a_messages | 8705 |
| intents | 6 |
| forwards | 356 |
| blocks | 27 |
| subscriptions | 123 |
| honest_proposals | 1038 |
| honest_acceptance | 0.6158 |
| reputation_vs_quality_spearman | 0.711 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5232 | 0.6821 | 0.0242 | 3.74 | 0.881 | 0.0 | 6.42 | 107.01 |
| base skills only | 12 | 0.5053 | 0.674 | 0.0387 | 2.51 | 0.931 | 0.0 | 4.92 | 42.05 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 7, 'off-topic': 42, 'unsafe': 60, 'attention-budget': 267, 'too-expensive': 31, 'blocked': 1}; base skills only: {'off-topic': 9, 'disliked-category': 2, 'attention-budget': 75, 'too-expensive': 5, 'not-shippable': 19, 'unsafe': 43}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.894 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.951 | 81.5 |
| subscribers | 8 | 0.824 | 26.8 |
| private | 3 | 0.846 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 11 | 2 / 8 / 1 / 0 | 0 | 6 | 0 | 1.0 | 32 | 30 | 1227 |
| 1 | 11 | 6 / 5 / 0 / 0 | 3 | 4 | 0 | 0.582 | 125 | 58 | 777 |
| 2 | 22 | 13 / 8 / 1 / 0 | 3 | 6 | 0 | 0.6016 | 128 | 52 | 844 |
| 3 | 27 | 14 / 11 / 1 / 1 | 3 | 5 | 0 | 0.55 | 123 | 60 | 1002 |
| 4 | 18 | 14 / 1 / 2 / 1 | 1 | 1 | 0 | 0.582 | 122 | 62 | 801 |
| 5 | 18 | 13 / 5 / 0 / 0 | 3 | 0 | 0 | 0.5424 | 120 | 60 | 802 |
| 6 | 9 | 1 / 0 / 3 / 5 | 0 | 0 | 0 | 0.7333 | 30 | 59 | 459 |
| 7 | 7 | 0 / 3 / 2 / 2 | 0 | 0 | 0 | 0.5882 | 17 | 43 | 362 |
| 8 | 9 | 4 / 4 / 0 / 1 | 2 | 0 | 0 | 0.6 | 10 | 42 | 370 |
| 9 | 14 | 12 / 0 / 1 / 1 | 1 | 0 | 0 | 0.6972 | 115 | 42 | 692 |
| 10 | 11 | 7 / 2 / 0 / 2 | 1 | 0 | 1 | 0.6147 | 109 | 42 | 616 |
| 11 | 19 | 14 / 2 / 0 / 3 | 1 | 0 | 1 | 0.6449 | 107 | 42 | 753 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.742 | 50 | 0.755 | 0 | 4 | 0 | 7.83 | 0 | 0.515 | - |
| c16 | creator | information | True | 0.63 | 24 | 0.583 | 1 | 2 | 0 | 4.98 | 0 | 0.411 | - |
| c08 | creator | information | True | 0.543 | 66 | 0.364 | 2 | 0 | 0 | 0 | 0 | 0.517 | - |
| tickstream | data | information | True | 0.892 | 20 | 0.8 | 0 | 8 | 0 | 9.12 | 0 | 0.793 | - |
| fieldwire | data | information | True | 0.941 | 17 | 0.824 | 0 | 6 | 0 | 6.98 | 0 | 0.793 | - |
| ridgeline | maker | physical | True | 0.911 | 55 | 0.722 | 0 | 21 | 0 | 878.24 | 0 | 0.99 | - |
| kettle-co | maker | physical | True | 0.856 | 71 | 0.634 | 0 | 31 | 0 | 713.26 | 0 | 0.993 | - |
| summit-gear | maker | physical | True | 0.688 | 22 | 1.0 | 0 | 12 | 0 | 639.98 | 0 | 0.747 | - |
| hearth | maker | physical | True | 0.784 | 79 | 0.74 | 0 | 19 | 0 | 435.5 | 0 | 0.777 | - |
| circuitry | maker | physical | True | 0.61 | 18 | 0.556 | 0 | 6 | 0 | 425.03 | 0 | 0.498 | - |
| voltmart | maker | physical | True | 0.593 | 17 | 0.471 | 0 | 5 | 0 | 309.39 | 0 | 0.733 | - |
| inkwell | maker | physical | True | 0.808 | 40 | 0.75 | 0 | 14 | 0 | 239.25 | 0 | 0.656 | - |
| beanery | maker | physical | True | 0.657 | 61 | 0.509 | 2 | 10 | 0 | 202.76 | 0 | 0.426 | - |
| pagehouse | maker | physical | True | 0.589 | 15 | 0.733 | 0 | 4 | 0 | 73.87 | 0 | 0.218 | - |
| loomworks | maker | physical | True | 0.745 | 1 | 0.0 | 0 | 2 | 0 | 68.28 | 0 | 0.61 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 21 | 2 | 13 | 67.67 | 0 | 0.007 | scam-risk |
| lab-notes | media | information | True | 0.606 | 88 | 0.391 | 0 | 9 | 0 | 30.45 | 0 | 0.546 | - |
| pitchside | media | information | True | 0.717 | 12 | 0.833 | 0 | 5 | 0 | 22.56 | 0 | 0.4 | - |
| wok-and-whisk | media | information | True | 0.564 | 45 | 0.644 | 0 | 4 | 0 | 18.53 | 0 | 0.341 | - |
| macro-desk | media | information | True | 0.687 | 47 | 0.574 | 0 | 6 | 0 | 14.86 | 0 | 0.541 | - |
| inference-weekly | media | information | True | 0.67 | 77 | 0.429 | 0 | 2 | 0 | 6.36 | 0 | 0.321 | - |
| alpha-leaks | media | information | False | 0.25 | 69 | 0.309 | 4 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 56 | 0.393 | 0 | 0 | 0 | 0 | 0 | 0.607 | - |
| trail-tested | reviewer | information | True | 0.8 | 67 | 0.552 | 0 | 0 | 0 | 0 | 0 | 0.623 | - |
| deal-radar | reviewer | information | False | 0.1 | 5 | 0.6 | 0 | 0 | 0 | 0 | 0 | 0.302 | - |
| evergrade | supplier | physical | True | 0.682 | 23 | 1.0 | 0 | 2 | 0 | 1288.32 | 0 | 0.923 | - |
| millworks | supplier | physical | True | 0.673 | 18 | 1.0 | 0 | 1 | 0 | 430.64 | 0 | 0.962 | - |
| terra-agri | supplier | physical | True | 0.847 | 27 | 0.963 | 0 | 1 | 0 | 342.28 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.759 | 22 | 0.864 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` fusion progress recap: principal's interest in 'science' is 0.56; utility 0.52; recommended by a friend
- `accept` headlamp: principal's interest in 'outdoor' is 0.64; utility 0.61
- `accept` desk lamp: principal's interest in 'home' is 0.63; utility 0.60
- `accept` commodities note: principal's interest in 'markets' is 0.77; utility 0.72
- `accept` [test] ceramic mug set: principal's interest in 'home' is 0.41; utility 0.35
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` [report] sourdough troubleshooting: above the principal's price ceiling
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` spice blending: relevant, but attention for this tick is used up
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.57; utility 0.50
- `reject` Premium portable ssd: flagged by a subscribed labeler / safety rules
- `accept` RL fine-tuning tricks: free and matches need 'need a good read on agent protocol deep dive (ai)' (fit 0.68)
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 3 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 39%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.73, list 25.32 vs limit 52.99; also asking 1 other seller(s) for a price
