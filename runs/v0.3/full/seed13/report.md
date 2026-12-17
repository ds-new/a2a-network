# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 13. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 93 | 3381.51 |
| buyer-pull | 33 | 1217.66 |
| friend | 25 | 577.16 |
| reviewer | 22 | 715.42 |

Sellers approached buyers 1599 times; 0.4339 of the answered proposals were let through; 17.2 proposals per deal that began with one.
Buyers went looking 246 times (local search 176, asked producers 22, asked friends 0, asked reviewers 42, broadcast 6 intents); 7.5 lookups per deal that began with one.
Persons' needs: 64 of 66 met (0.97), 0.938 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 121 | 121 | 3590.93 |
| physical | supplier -> maker | 4 | 160 | 1283.6 |
| physical | maker -> reviewer | 24 | 24 | 953.07 |
| information | media -> person | 10 | 10 | 42.53 |
| information | data -> media | 11 | 11 | 13.63 |
| information | creator -> person | 3 | 3 | 7.99 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 34, 'media': 157, 'reviewer': 78, 'creator': 48}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 23 | 466.14 | 1 | 274 | 74 | 1 | 111.94 |
| pagehouse | maker | 7 | 121.11 | 0 | 0 | 30 | 0 | 36.41 |
| voltmart | maker | 5 | 353.96 | 0 | 0 | 24 | 0 | 106.46 |
| ridgeline | maker | 19 | 767.38 | 0 | 0 | 57 | 0 | 247.63 |
| loomworks | maker | 12 | 474.27 | 1 | 434.8 | 44 | 1 | 177.27 |
| hearth | maker | 8 | 182.3 | 0 | 0 | 22 | 0 | 55.25 |
| kettle-co | maker | 31 | 782.93 | 1 | 360.8 | 71 | 1 | 240.08 |
| inkwell | maker | 24 | 408.84 | 1 | 214 | 46 | 1 | 120.94 |
| circuitry | maker | 10 | 660.93 | 0 | 0 | 17 | 0 | 165.93 |
| summit-gear | maker | 4 | 183.44 | 0 | 0 | 15 | 0 | 51.44 |
| inference-weekly | media | 0 | 0 | 1 | 1.16 | 42 | 1 | - |
| macro-desk | media | 1 | 5.6 | 1 | 1.17 | 27 | 1 | - |
| lab-notes | media | 1 | 4.78 | 4 | 5.19 | 46 | 1 | - |
| pitchside | media | 4 | 11.89 | 2 | 2.36 | 37 | 13 | - |
| wok-and-whisk | media | 4 | 18.31 | 3 | 3.75 | 88 | 4 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 438.77 | 69 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 446.29 | 64 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 1 | 2.84 | 9 | 182.11 | 24 | 5 | - |
| c08 | creator | 1 | 2.92 | 8 | 255.04 | 24 | 8 | - |
| c16 | creator | 1 | 2.2 | 6 | 171.88 | 25 | 9 | - |

## Supply chain (derived demand)

- input_orders: 15
- goods_lots: 4
- goods_units: 160
- goods_spend: 1283.6
- datasets_bought: 11
- data_spend: 13.63
- mean_discount_off_list: 0.1633
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 16
- orders_by_first_touch: {'seller-push': 15}
- makers_units_sold: 143
- makers_units_unsold: 369
- makers_unsold_at_cost: 8951.22
- makers_inputs_left: 428
- makers_markdowns: 104

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 438.77 | 11 | 0.036 | 41 | 8.11 | 6 | 17 | 0.615 |
| trail-tested | True | 11 | 446.29 | 11 | 0.044 | 42 | 19.76 | 17 | 14 | 0.624 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 41
- mean_true_quality_bought: 0.8171
- share_bought_with_test_results: 0.854
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 21
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 5891.75 |
| deals_completed | 173 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 32.27 |
| deals_by_escrow | {'escrow-a': 139, 'escrow-b': 34} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 51.26 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 362 |
| needs_created | 76 |
| a2a_messages | 8514 |
| intents | 6 |
| forwards | 495 |
| blocks | 24 |
| subscriptions | 136 |
| honest_proposals | 969 |
| honest_acceptance | 0.6857 |
| reputation_vs_quality_spearman | 0.533 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5721 | 0.698 | 0.0255 | 3.54 | 1.0 | 0.0 | 6.5 | 78.64 |
| base skills only | 12 | 0.5543 | 0.6684 | 0.0257 | 2.7 | 0.943 | 0.0 | 4.67 | 45.74 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 33, 'attention-budget': 175, 'too-expensive': 23, 'unsafe': 92, 'blocked': 2}; base skills only: {'off-topic': 10, 'disliked-category': 2, 'too-expensive': 10, 'attention-budget': 31, 'not-shippable': 8, 'unsafe': 29}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.861 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 1.0 | 69.7 |
| subscribers | 8 | 0.958 | 33.4 |
| private | 3 | 0.889 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 | 0 | 6 | 0 | 1.0 | 16 | 36 | 1161 |
| 1 | 16 | 7 / 8 / 0 / 1 | 2 | 4 | 0 | 0.6446 | 122 | 48 | 821 |
| 2 | 23 | 14 / 8 / 1 / 0 | 2 | 6 | 0 | 0.6095 | 107 | 51 | 871 |
| 3 | 24 | 14 / 6 / 2 / 2 | 2 | 6 | 0 | 0.6667 | 113 | 62 | 920 |
| 4 | 22 | 10 / 3 / 6 / 3 | 1 | 2 | 0 | 0.6281 | 122 | 61 | 913 |
| 5 | 15 | 11 / 1 / 3 / 0 | 2 | 0 | 0 | 0.6754 | 115 | 60 | 749 |
| 6 | 9 | 4 / 0 / 3 / 2 | 2 | 0 | 0 | 0.931 | 29 | 60 | 461 |
| 7 | 7 | 3 / 1 / 1 / 2 | 1 | 0 | 0 | 0.6923 | 26 | 44 | 330 |
| 8 | 9 | 2 / 0 / 2 / 5 | 0 | 0 | 0 | 0.75 | 16 | 42 | 353 |
| 9 | 13 | 11 / 0 / 2 / 0 | 2 | 0 | 0 | 0.6814 | 113 | 42 | 643 |
| 10 | 13 | 7 / 0 / 2 / 4 | 1 | 0 | 0 | 0.699 | 104 | 42 | 632 |
| 11 | 15 | 9 / 0 / 3 / 3 | 0 | 0 | 0 | 0.7907 | 86 | 42 | 660 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.563 | 24 | 0.333 | 1 | 1 | 0 | 2.92 | 0 | 0.383 | - |
| c00 | creator | information | True | 0.823 | 24 | 0.875 | 0 | 1 | 0 | 2.84 | 0 | 0.391 | - |
| c16 | creator | information | True | 0.521 | 25 | 0.76 | 0 | 1 | 0 | 2.2 | 0 | 0.28 | - |
| tickstream | data | information | True | 0.65 | 20 | 0.9 | 0 | 6 | 0 | 7.33 | 0 | 0.51 | - |
| fieldwire | data | information | True | 0.904 | 19 | 0.889 | 0 | 5 | 0 | 6.19 | 0 | 0.615 | - |
| kettle-co | maker | physical | True | 0.759 | 71 | 0.614 | 0 | 31 | 0 | 782.93 | 0 | 0.874 | - |
| ridgeline | maker | physical | True | 0.722 | 57 | 0.789 | 0 | 19 | 0 | 767.38 | 0 | 0.607 | - |
| circuitry | maker | physical | True | 0.644 | 17 | 0.294 | 1 | 10 | 0 | 660.93 | 0 | 0.603 | - |
| loomworks | maker | physical | True | 0.878 | 44 | 0.841 | 0 | 12 | 0 | 474.27 | 0 | 0.625 | - |
| beanery | maker | physical | True | 0.66 | 74 | 0.603 | 0 | 23 | 0 | 466.14 | 0 | 0.751 | - |
| inkwell | maker | physical | True | 0.906 | 46 | 0.773 | 0 | 24 | 0 | 408.84 | 0 | 0.708 | - |
| voltmart | maker | physical | True | 0.644 | 24 | 0.409 | 1 | 5 | 0 | 353.96 | 0 | 0.248 | - |
| summit-gear | maker | physical | True | 0.722 | 15 | 0.933 | 0 | 4 | 0 | 183.44 | 0 | 0.198 | - |
| hearth | maker | physical | True | 0.726 | 22 | 1.0 | 0 | 8 | 0 | 182.3 | 0 | 0.356 | - |
| pagehouse | maker | physical | True | 0.93 | 30 | 0.793 | 0 | 7 | 0 | 121.11 | 0 | 0.424 | - |
| brandz-outlet | maker | physical | False | 0.05 | 590 | 0.024 | 21 | 2 | 9 | 67.67 | 0 | 0.011 | scam-risk |
| wok-and-whisk | media | information | True | 0.623 | 88 | 0.648 | 0 | 4 | 0 | 18.31 | 0 | 0.329 | - |
| pitchside | media | information | True | 0.782 | 37 | 0.622 | 0 | 4 | 0 | 11.89 | 0 | 0.354 | - |
| macro-desk | media | information | True | 0.758 | 27 | 0.593 | 0 | 1 | 0 | 5.6 | 0 | 0.297 | - |
| lab-notes | media | information | True | 0.839 | 46 | 0.609 | 0 | 1 | 0 | 4.78 | 0 | 0.198 | - |
| inference-weekly | media | information | True | 0.631 | 42 | 0.571 | 0 | 0 | 0 | 0 | 0 | 0.115 | - |
| alpha-leaks | media | information | False | 0.25 | 31 | 0.29 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 69 | 0.536 | 0 | 0 | 0 | 0 | 0 | 0.514 | - |
| trail-tested | reviewer | information | True | 0.8 | 64 | 0.531 | 0 | 0 | 0 | 0 | 0 | 0.493 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.778 | 0 | 0 | 0 | 0 | 0 | 0.238 | - |
| millworks | supplier | physical | True | 0.679 | 16 | 1.0 | 0 | 2 | 0 | 645.56 | 0 | 0.858 | - |
| terra-agri | supplier | physical | True | 0.897 | 29 | 1.0 | 0 | 2 | 0 | 631.63 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.786 | 16 | 0.938 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.813 | 23 | 0.957 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` economics primer: principal's interest in 'books' is 0.90; utility 0.80
- `accept` earnings preview: principal's interest in 'markets' is 0.75; utility 0.63
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` [report] training science: principal's interest in 'sports' is 0.74; utility 0.69; recommended by a friend
- `accept` fusion progress recap: principal's interest in 'science' is 0.72; utility 0.64
- `accept` economics primer: exploring 'books', which the principal never rated
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.71; utility 0.60
- `accept` GPU market weekly: principal's interest in 'ai' is 0.71; utility 0.57
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.71; utility 0.57
- `accept` spice blending: exploring 'cooking', which the principal never rated
- `buy` headlamp: best match for need 'need headlamp (outdoor)': fit 0.95, trust 0.70, list 62.46 vs limit 79.51, tested quality 0.62 from 2 report(s)
- `accept` GPU market weekly: principal's interest in 'ai' is 0.63; utility 0.53
- `produce` coffee: 10 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 57%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.67, list 8.16 vs limit 17.75; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
