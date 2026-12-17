# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 294 | 15706.65 |
| buyer-pull | 61 | 1564.76 |
| friend | 75 | 1902.21 |
| reviewer | 24 | 1166.72 |

Sellers approached buyers 3156 times; 0.5725 of the answered proposals were let through; 10.7 proposals per deal that began with one.
Buyers went looking 700 times (local search 551, asked producers 30, asked friends 5, asked reviewers 106, broadcast 8 intents); 11.5 lookups per deal that began with one.
Persons' needs: 134 of 162 met (0.827), 0.761 of those in the round they came up. 17 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 272 | 272 | 11510.68 |
| physical | supplier -> maker | 15 | 600 | 7568.0 |
| physical | maker -> reviewer | 18 | 18 | 759.49 |
| information | media -> person | 87 | 87 | 352.21 |
| information | creator -> person | 41 | 41 | 126.88 |
| information | data -> media | 21 | 21 | 23.08 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 30, 'media': 549, 'reviewer': 163, 'creator': 210}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 337.94 | 1 | 279.2 | 76 | 1 | 106.94 |
| pagehouse | maker | 9 | 141.45 | 1 | 236.8 | 33 | 1 | 32.55 |
| voltmart | maker | 41 | 2972.79 | 2 | 1991.2 | 113 | 0 | 963.45 |
| ridgeline | maker | 38 | 1501.85 | 1 | 434 | 112 | 1 | 503.0 |
| loomworks | maker | 33 | 1264.81 | 2 | 867.2 | 83 | 2 | 450.65 |
| hearth | maker | 52 | 1266.92 | 3 | 999.6 | 133 | 3 | 376.11 |
| kettle-co | maker | 37 | 910.85 | 3 | 1081.6 | 131 | 2 | 269.57 |
| inkwell | maker | 7 | 113.78 | 0 | 0 | 32 | 0 | 29.08 |
| circuitry | maker | 26 | 2002.72 | 1 | 1045.6 | 78 | 0 | 715.72 |
| summit-gear | maker | 30 | 1486.16 | 1 | 632.8 | 111 | 1 | 498.34 |
| inference-weekly | media | 12 | 46.95 | 4 | 4.29 | 108 | 2 | - |
| macro-desk | media | 16 | 86.07 | 3 | 3.3 | 170 | 12 | - |
| lab-notes | media | 36 | 121.46 | 8 | 8.93 | 149 | 6 | - |
| pitchside | media | 7 | 39.79 | 3 | 3.41 | 106 | 4 | - |
| wok-and-whisk | media | 16 | 43.9 | 3 | 3.15 | 177 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 7 | 335.96 | 105 | 28 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 355.52 | 132 | 35 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 33 | 2 | - |
| c00 | creator | 7 | 14.8 | 5 | 167.02 | 76 | 7 | - |
| c23 | creator | 17 | 62.87 | 1 | 36.1 | 95 | 15 | - |
| c45 | creator | 17 | 43.12 | 7 | 322.35 | 96 | 10 | - |

## Supply chain (derived demand)

- input_orders: 36
- goods_lots: 15
- goods_units: 600
- goods_spend: 7568.0
- datasets_bought: 21
- data_spend: 23.08
- mean_discount_off_list: 0.1773
- quotes_compared_per_order: 1.73
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 38
- orders_by_first_touch: {'seller-push': 33, 'buyer-pull': 3}
- makers_units_sold: 288
- makers_units_unsold: 622
- makers_unsold_at_cost: 14460.56
- makers_inputs_left: 470
- makers_markdowns: 138

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 335.96 | 7 | 0.059 | 106 | 40.31 | 19 | 57 | 0.627 |
| trail-tested | True | 9 | 355.52 | 9 | 0.047 | 103 | 29.32 | 21 | 46 | 0.578 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 79
- mean_true_quality_bought: 0.8052
- share_bought_with_test_results: 0.848
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 38
- evidence_requests: 106

## Totals

| metric | value |
|---|---|
| gmv | 20340.34 |
| deals_completed | 454 |
| deals_refunded | 22 |
| platform_fee | 0.0 |
| escrow_fees | 110.28 |
| deals_by_escrow | {'escrow-a': 365, 'escrow-b': 89} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 151.12 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 428 |
| needs_created | 198 |
| a2a_messages | 19752 |
| intents | 8 |
| forwards | 1349 |
| blocks | 48 |
| subscriptions | 372 |
| honest_proposals | 2245 |
| honest_acceptance | 0.7451 |
| reputation_vs_quality_spearman | 0.556 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 34 | 0.5412 | 0.6443 | 0.026 | 3.4 | 0.844 | 0.0 | 5.88 | 71.07 |
| base skills only | 34 | 0.5417 | 0.6649 | 0.0349 | 3.16 | 0.806 | 0.0 | 5.88 | 76.26 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 96, 'disliked-category': 7, 'attention-budget': 239, 'too-expensive': 51, 'unsafe': 522, 'blocked': 1}; base skills only: {'off-topic': 23, 'attention-budget': 183, 'disliked-category': 5, 'not-shippable': 246, 'too-expensive': 41, 'unsafe': 114}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.896 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 41 | 0.829 | 60.3 |
| subscribers | 20 | 0.867 | 21.6 |
| private | 7 | 0.667 | 2.9 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 6 / 8 / 2 / 0 | 0 | 6 | 0 | 0.9322 | 60 | 51 | 2654 |
| 1 | 45 | 25 / 10 / 6 / 4 | 3 | 4 | 0 | 0.7292 | 243 | 60 | 1794 |
| 2 | 42 | 28 / 6 / 7 / 1 | 3 | 5 | 0 | 0.664 | 252 | 60 | 1726 |
| 3 | 55 | 36 / 9 / 9 / 1 | 1 | 2 | 0 | 0.7609 | 233 | 61 | 1909 |
| 4 | 41 | 31 / 1 / 7 / 2 | 3 | 0 | 0 | 0.7838 | 223 | 60 | 1692 |
| 5 | 30 | 24 / 3 / 2 / 1 | 5 | 0 | 0 | 0.7357 | 227 | 62 | 1534 |
| 6 | 35 | 27 / 2 / 5 / 1 | 5 | 0 | 0 | 0.837 | 135 | 60 | 1273 |
| 7 | 33 | 13 / 8 / 10 / 2 | 4 | 0 | 0 | 0.7625 | 81 | 61 | 1047 |
| 8 | 27 | 7 / 6 / 8 / 6 | 3 | 1 | 0 | 0.6571 | 68 | 60 | 954 |
| 9 | 45 | 38 / 2 / 2 / 3 | 3 | 0 | 0 | 0.7472 | 265 | 60 | 1819 |
| 10 | 42 | 31 / 3 / 8 / 0 | 3 | 0 | 1 | 0.7313 | 225 | 60 | 1617 |
| 11 | 43 | 28 / 3 / 9 / 3 | 3 | 0 | 0 | 0.7359 | 233 | 60 | 1733 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c23 | creator | information | True | 0.795 | 95 | 0.734 | 0 | 17 | 0 | 62.87 | 0 | 0.394 | - |
| c45 | creator | information | True | 0.708 | 96 | 0.792 | 0 | 17 | 0 | 43.12 | 0 | 0.482 | - |
| c00 | creator | information | True | 0.755 | 76 | 0.855 | 0 | 7 | 0 | 14.8 | 0 | 0.348 | - |
| tickstream | data | information | True | 0.641 | 19 | 0.765 | 0 | 11 | 0 | 12.21 | 0 | 0.564 | - |
| fieldwire | data | information | True | 0.796 | 18 | 0.944 | 0 | 10 | 0 | 10.66 | 0 | 0.669 | - |
| voltmart | maker | physical | True | 0.861 | 113 | 0.77 | 0 | 41 | 0 | 2972.79 | 0 | 0.821 | - |
| circuitry | maker | physical | True | 0.942 | 78 | 0.671 | 0 | 26 | 0 | 2002.72 | 0 | 0.668 | - |
| ridgeline | maker | physical | True | 0.806 | 112 | 0.899 | 0 | 38 | 0 | 1501.85 | 0 | 0.671 | - |
| summit-gear | maker | physical | True | 0.629 | 111 | 0.802 | 0 | 30 | 0 | 1486.16 | 0 | 0.658 | - |
| hearth | maker | physical | True | 0.853 | 133 | 0.843 | 0 | 52 | 0 | 1266.92 | 3 | 0.669 | - |
| loomworks | maker | physical | True | 0.949 | 83 | 0.831 | 0 | 33 | 0 | 1264.81 | 0 | 0.673 | - |
| kettle-co | maker | physical | True | 0.593 | 131 | 0.763 | 0 | 37 | 0 | 910.85 | 3 | 0.536 | - |
| beanery | maker | physical | True | 0.812 | 76 | 0.757 | 0 | 15 | 0 | 337.94 | 0 | 0.432 | - |
| pagehouse | maker | physical | True | 0.574 | 33 | 0.943 | 0 | 9 | 0 | 141.45 | 2 | 0.321 | - |
| inkwell | maker | physical | True | 0.635 | 32 | 0.848 | 0 | 7 | 0 | 113.78 | 2 | 0.182 | - |
| brandz-outlet | maker | physical | False | 0.05 | 715 | 0.052 | 36 | 2 | 17 | 67.67 | 0 | 0.003 | scam-risk |
| lab-notes | media | information | True | 0.55 | 149 | 0.77 | 0 | 36 | 0 | 121.46 | 0 | 0.439 | - |
| macro-desk | media | information | True | 0.807 | 170 | 0.659 | 0 | 16 | 0 | 86.07 | 0 | 0.491 | - |
| inference-weekly | media | information | True | 0.944 | 108 | 0.62 | 0 | 12 | 0 | 46.95 | 0 | 0.386 | - |
| wok-and-whisk | media | information | True | 0.567 | 177 | 0.661 | 0 | 16 | 0 | 43.9 | 0 | 0.365 | - |
| pitchside | media | information | True | 0.949 | 106 | 0.594 | 0 | 7 | 0 | 39.79 | 0 | 0.366 | - |
| alpha-leaks | media | information | False | 0.25 | 163 | 0.469 | 3 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 105 | 0.571 | 0 | 0 | 0 | 0 | 0 | 0.364 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.614 | 0 | 0 | 0 | 0 | 0 | 0.388 | - |
| deal-radar | reviewer | information | False | 0.1 | 33 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.149 | - |
| evergrade | supplier | physical | True | 0.615 | 25 | 1.0 | 0 | 6 | 0 | 4005.08 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.763 | 27 | 0.963 | 0 | 6 | 0 | 1851.1 | 0 | 0.826 | - |
| voltparts | supplier | physical | True | 0.633 | 22 | 0.95 | 0 | 3 | 0 | 1673.99 | 0 | 0.625 | - |
| millworks | supplier | physical | True | 0.779 | 18 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` Premium wireless earbuds: flagged by a subscribed labeler / safety rules
- `accept` portable ssd: principal's interest in 'electronics' is 0.71; utility 0.70; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` running shorts: does not ship to the principal
- `accept` FX weekly: principal's interest in 'markets' is 0.58; utility 0.56
- `accept` [report] fusion progress recap: exploring 'science', which the principal never rated
- `accept` pour-over kit: principal's interest in 'coffee' is 0.56; utility 0.47; x_rank position 3
- `reject` single-origin beans: above the principal's price ceiling
- `reject` [test] pour-over kit: relevant, but attention for this tick is used up
- `accept` [test] espresso blend: principal's interest in 'coffee' is 0.85; utility 0.71; recommended by a friend
- `accept` economics primer: principal's interest in 'books' is 0.69; utility 0.67; recommended by a friend
- `accept` economics primer: principal's interest in 'books' is 0.69; utility 0.64; recommended by a friend
- `produce` coffee: 19 agents interested in coffee, 9 not reached yet, 1 open intents, acceptance so far 72%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 8.49 vs limit 23.25; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.78, list 7.29 vs limit 18.68; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 29.09 vs limit 63.14
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.82, list 32.17 vs limit 82.84; also asking 1 other seller(s) for a price
