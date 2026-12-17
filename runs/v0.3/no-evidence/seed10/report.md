# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 134 | 6049.14 |
| buyer-pull | 64 | 1949.73 |
| friend | 27 | 624.69 |
| reviewer | 0 | 0 |

Sellers approached buyers 1701 times; 0.4298 of the answered proposals were let through; 12.7 proposals per deal that began with one.
Buyers went looking 241 times (local search 217, asked producers 18, asked friends 0, asked reviewers 0, broadcast 6 intents); 3.8 lookups per deal that began with one.
Persons' needs: 53 of 59 met (0.898), 0.849 of those in the round they came up. 12 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 140 | 140 | 4795.14 |
| physical | supplier -> maker | 5 | 200 | 2716.8 |
| physical | maker -> reviewer | 27 | 27 | 958.84 |
| information | media -> person | 29 | 29 | 113.45 |
| information | creator -> person | 8 | 8 | 20.89 |
| information | data -> media | 16 | 16 | 18.44 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 37, 'media': 187, 'reviewer': 70, 'creator': 47}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 12 | 254.62 | 0 | 0 | 25 | 0 | 69.82 |
| pagehouse | maker | 8 | 126.09 | 0 | 0 | 18 | 0 | 29.29 |
| voltmart | maker | 6 | 449.03 | 1 | 910.8 | 17 | 1 | 152.03 |
| ridgeline | maker | 24 | 973.26 | 0 | 0 | 56 | 0 | 296.76 |
| loomworks | maker | 20 | 697.75 | 1 | 475.2 | 48 | 1 | 204.37 |
| hearth | maker | 30 | 758.8 | 1 | 351.2 | 68 | 1 | 231.35 |
| kettle-co | maker | 22 | 549.36 | 1 | 345.2 | 56 | 1 | 137.41 |
| inkwell | maker | 15 | 224.11 | 0 | 0 | 25 | 0 | 42.61 |
| circuitry | maker | 10 | 644.8 | 0 | 0 | 61 | 0 | 149.8 |
| summit-gear | maker | 18 | 950.83 | 1 | 634.4 | 53 | 1 | 356.83 |
| inference-weekly | media | 4 | 11.93 | 2 | 2.23 | 52 | 1 | - |
| macro-desk | media | 4 | 17.74 | 6 | 6.86 | 55 | 4 | - |
| lab-notes | media | 5 | 21.42 | 2 | 2.19 | 75 | 2 | - |
| pitchside | media | 3 | 10.74 | 1 | 1.12 | 43 | 0 | - |
| wok-and-whisk | media | 13 | 48.85 | 5 | 6.04 | 50 | 12 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 480.02 | 71 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 410.81 | 50 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 12 | 2 | - |
| c00 | creator | 3 | 7.39 | 8 | 334.58 | 32 | 5 | - |
| c08 | creator | 0 | 0 | 10 | 150.45 | 18 | 5 | - |
| c16 | creator | 5 | 12.58 | 6 | 87.81 | 47 | 1 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 5
- goods_units: 200
- goods_spend: 2716.8
- datasets_bought: 16
- data_spend: 18.44
- mean_discount_off_list: 0.1805
- quotes_compared_per_order: 2.0
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 22
- orders_by_first_touch: {'seller-push': 21}
- makers_units_sold: 165
- makers_units_unsold: 377
- makers_unsold_at_cost: 10715.96
- makers_inputs_left: 438
- makers_markdowns: 120

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 480.02 | 13 | 0.055 | 0 | 0 | 0 | 17 | 0.664 |
| trail-tested | True | 12 | 410.81 | 12 | 0.047 | 0 | 0 | 0 | 11 | 0.622 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 34
- mean_true_quality_bought: 0.7559
- share_bought_with_test_results: 0.676
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8623.56 |
| deals_completed | 225 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 46.66 |
| deals_by_escrow | {'escrow-a': 174, 'escrow-b': 51} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 28.44 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 385 |
| needs_created | 71 |
| a2a_messages | 9481 |
| intents | 6 |
| forwards | 436 |
| blocks | 26 |
| subscriptions | 137 |
| honest_proposals | 1034 |
| honest_acceptance | 0.6696 |
| reputation_vs_quality_spearman | 0.59 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5607 | 0.6909 | 0.0391 | 3.73 | 0.889 | 0.0 | 8.33 | 124.27 |
| base skills only | 12 | 0.5472 | 0.6744 | 0.0232 | 2.99 | 0.913 | 0.0 | 6.42 | 68.48 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 37, 'disliked-category': 3, 'attention-budget': 242, 'too-expensive': 21, 'unsafe': 72, 'blocked': 2}; base skills only: {'off-topic': 14, 'attention-budget': 73, 'disliked-category': 6, 'unsafe': 41, 'too-expensive': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.896 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.868 | 77.8 |
| subscribers | 8 | 0.933 | 33.9 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 11 | 4 / 7 / 0 / 0 | 0 | 2 | 0 | 0.7917 | 24 | 45 | 1347 |
| 1 | 17 | 8 / 9 / 0 / 0 | 2 | 8 | 0 | 0.7593 | 108 | 51 | 789 |
| 2 | 24 | 13 / 9 / 2 / 0 | 1 | 6 | 0 | 0.5478 | 117 | 60 | 873 |
| 3 | 25 | 12 / 10 / 3 / 0 | 1 | 6 | 0 | 0.6083 | 123 | 62 | 939 |
| 4 | 22 | 16 / 5 / 1 / 0 | 2 | 5 | 0 | 0.6429 | 128 | 60 | 868 |
| 5 | 23 | 18 / 2 / 3 / 0 | 4 | 0 | 0 | 0.5948 | 116 | 53 | 864 |
| 6 | 11 | 7 / 3 / 1 / 0 | 3 | 0 | 0 | 0.9091 | 33 | 50 | 508 |
| 7 | 10 | 4 / 4 / 2 / 0 | 2 | 0 | 0 | 0.7273 | 22 | 43 | 417 |
| 8 | 11 | 1 / 6 / 4 / 0 | 0 | 0 | 0 | 0.5714 | 14 | 42 | 375 |
| 9 | 21 | 18 / 0 / 3 / 0 | 2 | 0 | 0 | 0.6923 | 130 | 42 | 781 |
| 10 | 28 | 19 / 3 / 6 / 0 | 2 | 0 | 1 | 0.687 | 115 | 42 | 887 |
| 11 | 22 | 14 / 6 / 2 / 0 | 2 | 0 | 1 | 0.7476 | 104 | 42 | 833 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.868 | 47 | 0.426 | 1 | 5 | 0 | 12.58 | 0 | 0.459 | - |
| c00 | creator | information | True | 0.685 | 32 | 0.625 | 1 | 3 | 0 | 7.39 | 0 | 0.53 | - |
| c08 | creator | information | True | 0.669 | 18 | 0.389 | 1 | 0 | 0 | 0 | 0 | 0.357 | - |
| fieldwire | data | information | True | 0.76 | 19 | 0.895 | 0 | 11 | 0 | 12.4 | 0 | 0.906 | - |
| tickstream | data | information | True | 0.745 | 20 | 1.0 | 0 | 5 | 0 | 5.88 | 0 | 0.629 | - |
| ridgeline | maker | physical | True | 0.644 | 56 | 0.655 | 0 | 24 | 0 | 973.26 | 0 | 0.745 | - |
| summit-gear | maker | physical | True | 0.936 | 53 | 0.679 | 0 | 18 | 0 | 950.83 | 0 | 0.912 | - |
| hearth | maker | physical | True | 0.738 | 68 | 0.754 | 1 | 30 | 0 | 758.8 | 0 | 0.815 | - |
| loomworks | maker | physical | True | 0.909 | 48 | 0.646 | 0 | 20 | 0 | 697.75 | 0 | 0.965 | - |
| circuitry | maker | physical | True | 0.777 | 61 | 0.583 | 2 | 10 | 0 | 644.8 | 0 | 0.554 | - |
| kettle-co | maker | physical | True | 0.64 | 56 | 0.75 | 0 | 22 | 0 | 549.36 | 0 | 0.765 | - |
| voltmart | maker | physical | True | 0.938 | 17 | 0.588 | 0 | 6 | 0 | 449.03 | 0 | 0.827 | - |
| beanery | maker | physical | True | 0.663 | 25 | 0.8 | 0 | 12 | 0 | 254.62 | 0 | 0.482 | - |
| inkwell | maker | physical | True | 0.793 | 25 | 0.8 | 0 | 15 | 0 | 224.11 | 0 | 0.637 | - |
| pagehouse | maker | physical | True | 0.671 | 18 | 0.875 | 0 | 8 | 0 | 126.09 | 0 | 0.328 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.032 | 23 | 2 | 11 | 67.67 | 0 | 0.01 | scam-risk |
| wok-and-whisk | media | information | True | 0.819 | 50 | 0.62 | 0 | 13 | 0 | 48.85 | 0 | 0.517 | - |
| lab-notes | media | information | True | 0.683 | 75 | 0.587 | 0 | 5 | 0 | 21.42 | 0 | 0.399 | - |
| macro-desk | media | information | True | 0.681 | 55 | 0.593 | 0 | 4 | 0 | 17.74 | 0 | 0.383 | - |
| inference-weekly | media | information | True | 0.861 | 52 | 0.577 | 0 | 4 | 0 | 11.93 | 0 | 0.423 | - |
| pitchside | media | information | True | 0.655 | 43 | 0.814 | 0 | 3 | 0 | 10.74 | 0 | 0.394 | - |
| alpha-leaks | media | information | False | 0.25 | 63 | 0.238 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 71 | 0.535 | 0 | 0 | 0 | 0 | 0 | 0.604 | - |
| trail-tested | reviewer | information | True | 0.8 | 50 | 0.54 | 0 | 0 | 0 | 0 | 0 | 0.55 | - |
| deal-radar | reviewer | information | False | 0.1 | 12 | 0.417 | 0 | 0 | 0 | 0 | 0 | 0.274 | - |
| millworks | supplier | physical | True | 0.656 | 16 | 1.0 | 0 | 2 | 0 | 1104.05 | 0 | 0.979 | - |
| voltparts | supplier | physical | True | 0.687 | 16 | 1.0 | 0 | 1 | 0 | 906.25 | 0 | 0.818 | - |
| terra-agri | supplier | physical | True | 0.672 | 19 | 1.0 | 0 | 2 | 0 | 692.91 | 0 | 0.764 | - |
| evergrade | supplier | physical | True | 0.811 | 24 | 0.917 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.72; utility 0.65
- `accept` poetry collection: principal's interest in 'books' is 0.57; utility 0.51
- `accept` [test] cast iron pan: principal's interest in 'home' is 0.57; utility 0.49
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.72; utility 0.52; recommended by a friend
- `accept` [test] mechanical keyboard: exploring 'electronics', which the principal never rated
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` GPU market weekly: principal's interest in 'ai' is 0.75; utility 0.66
- `accept` water filter: principal's interest in 'outdoor' is 0.67; utility 0.61
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` linen sheets: principal's interest in 'home' is 0.62; utility 0.59
- `accept` linen sheets: principal's interest in 'home' is 0.62; utility 0.59
- `accept` ultralight tent: principal's interest in 'outdoor' is 0.59; utility 0.56
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 3 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 68%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 7 not reached yet, 1 open intents, acceptance so far 57%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 27.65 vs limit 69.11; also asking 1 other seller(s) for a price
