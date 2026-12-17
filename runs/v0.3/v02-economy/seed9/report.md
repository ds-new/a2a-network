# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 91 | 2683.45 |
| buyer-pull | 38 | 1135.91 |
| friend | 26 | 536.83 |
| reviewer | 0 | 0 |

Sellers approached buyers 940 times; 0.5118 of the answered proposals were let through; 10.3 proposals per deal that began with one.
Buyers went looking 215 times (local search 178, asked producers 0, asked friends 0, asked reviewers 37, broadcast 0 intents); 5.7 lookups per deal that began with one.
Persons' needs: 54 of 63 met (0.857), 0.778 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 108 | 108 | 4173.27 |
| information | media -> person | 47 | 47 | 182.92 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 215}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|

## Supply chain (derived demand)

- input_orders: 0
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 0
- data_spend: 0
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 0
- orders_by_first_touch: {}
- makers_units_sold: 0
- makers_units_unsold: 0
- makers_unsold_at_cost: 0
- makers_inputs_left: 0
- makers_markdowns: 0

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.8147
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 4356.19 |
| deals_completed | 155 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 25.63 |
| deals_by_escrow | {'escrow-a': 118, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.94 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 195 |
| needs_created | 76 |
| a2a_messages | 6332 |
| intents | 0 |
| forwards | 431 |
| blocks | 22 |
| subscriptions | 88 |
| honest_proposals | 562 |
| honest_acceptance | 0.7832 |
| reputation_vs_quality_spearman | 0.526 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5902 | 0.6667 | 0.0235 | 3.25 | 0.862 | 0.0 | 6.75 | 91.24 |
| base skills only | 12 | 0.5535 | 0.6356 | 0.0213 | 2.61 | 0.853 | 0.0 | 6.17 | 71.77 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 31, 'attention-budget': 70, 'off-topic': 12, 'too-expensive': 8, 'unsafe': 51}; base skills only: {'off-topic': 9, 'disliked-category': 9, 'attention-budget': 14, 'unsafe': 51, 'too-expensive': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.871 after learning vs 0.881 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.882 | 51.8 |
| subscribers | 8 | 0.81 | 28.0 |
| private | 3 | 0.875 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2 | 1 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 13 | 21 | 873 |
| 1 | 7 | 4 / 2 / 1 / 0 | 0 | 0 | 0 | 0.75 | 57 | 59 | 539 |
| 2 | 15 | 7 / 6 / 2 / 0 | 0 | 0 | 0 | 0.8 | 60 | 30 | 541 |
| 3 | 16 | 12 / 2 / 2 / 0 | 0 | 0 | 0 | 0.8871 | 63 | 34 | 615 |
| 4 | 20 | 12 / 5 / 3 / 0 | 0 | 0 | 0 | 0.8358 | 67 | 24 | 610 |
| 5 | 19 | 13 / 3 / 3 / 0 | 0 | 0 | 0 | 0.7581 | 62 | 24 | 566 |
| 6 | 4 | 2 / 1 / 1 / 0 | 0 | 0 | 0 | 0.6667 | 9 | 24 | 251 |
| 7 | 7 | 2 / 3 / 2 / 0 | 0 | 0 | 0 | 0.6667 | 6 | 24 | 290 |
| 8 | 13 | 4 / 7 / 2 / 0 | 0 | 0 | 0 | 0.8571 | 14 | 24 | 350 |
| 9 | 20 | 14 / 5 / 1 / 0 | 0 | 0 | 0 | 0.8235 | 69 | 24 | 588 |
| 10 | 19 | 11 / 1 / 7 / 0 | 0 | 0 | 0 | 0.6571 | 70 | 24 | 577 |
| 11 | 13 | 9 / 2 / 2 / 0 | 0 | 0 | 0 | 0.7606 | 72 | 24 | 532 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ridgeline | maker | physical | True | 0.831 | 90 | 0.831 | 0 | 37 | 0 | 1578.43 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.925 | 44 | 0.884 | 0 | 15 | 0 | 1155.1 | 0 | 0.771 | - |
| hearth | maker | physical | True | 0.825 | 59 | 0.814 | 0 | 31 | 0 | 843.41 | 0 | 0.892 | - |
| loomworks | maker | physical | True | 0.571 | 58 | 0.776 | 0 | 9 | 0 | 269.65 | 0 | 0.274 | - |
| beanery | maker | physical | True | 0.699 | 24 | 0.818 | 0 | 9 | 0 | 171.97 | 0 | 0.413 | - |
| pagehouse | maker | physical | True | 0.751 | 25 | 0.92 | 0 | 7 | 0 | 118.18 | 0 | 0.358 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.051 | 11 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.606 | 60 | 0.8 | 0 | 23 | 0 | 69.5 | 0 | 0.524 | - |
| macro-desk | media | information | True | 0.859 | 63 | 0.698 | 0 | 11 | 0 | 45.45 | 0 | 0.531 | - |
| lab-notes | media | information | True | 0.874 | 49 | 0.714 | 0 | 5 | 0 | 32.22 | 0 | 0.353 | - |
| pitchside | media | information | True | 0.902 | 77 | 0.727 | 0 | 5 | 0 | 18.38 | 0 | 0.415 | - |
| inference-weekly | media | information | True | 0.84 | 13 | 0.615 | 0 | 3 | 0 | 10.33 | 0 | 0.239 | - |
| alpha-leaks | media | information | False | 0.25 | 42 | 0.571 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |

## Sample decisions (with the reasons agents recorded)

- `buy` water filter: best match for need 'need water filter (outdoor)': fit 1.00, trust 0.96, list 53.99 vs limit 80.4
- `accept` night train guide: principal's interest in 'travel' is 0.70; utility 0.63
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` transfer rumours: principal's interest in 'sports' is 0.94; utility 0.88
- `accept` ceramic mug set: principal's interest in 'home' is 0.87; utility 0.84
- `accept` poetry collection: exploring 'books', which the principal never rated
- `buy` ceramic mug set: best match for need 'need desk lamp (home)': fit 0.72, trust 0.91, list 28.77 vs limit 33.32
- `accept` transfer rumours: principal's interest in 'sports' is 0.72; utility 0.64
- `reject` wireless earbuds: above the principal's price ceiling
- `accept` ceramic mug set: principal's interest in 'home' is 0.84; utility 0.83; recommended by a friend
- `accept` single-origin beans: principal's interest in 'coffee' is 0.42; utility 0.41
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
