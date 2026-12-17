# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 78 | 2210.1 |
| buyer-pull | 34 | 808.06 |
| friend | 11 | 451.19 |
| reviewer | 0 | 0 |

Sellers approached buyers 943 times; 0.5191 of the answered proposals were let through; 12.1 proposals per deal that began with one.
Buyers went looking 266 times (local search 214, asked producers 8, asked friends 4, asked reviewers 38, broadcast 2 intents); 7.8 lookups per deal that began with one.
Persons' needs: 56 of 74 met (0.757), 0.804 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 101 | 101 | 3380.24 |
| information | media -> person | 22 | 22 | 89.11 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 234}.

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

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.7834
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 3469.35 |
| deals_completed | 123 |
| deals_refunded | 9 |
| platform_fee | 0.0 |
| escrow_fees | 20.3 |
| deals_by_escrow | {'escrow-a': 88, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 9.03 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 197 |
| needs_created | 87 |
| a2a_messages | 6009 |
| intents | 2 |
| forwards | 282 |
| blocks | 21 |
| subscriptions | 86 |
| honest_proposals | 546 |
| honest_acceptance | 0.8355 |
| reputation_vs_quality_spearman | 0.631 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5369 | 0.6563 | 0.0201 | 3.11 | 0.763 | 0.0 | 6.0 | 78.48 |
| base skills only | 12 | 0.4864 | 0.5931 | 0.0401 | 2.42 | 0.75 | 0.0 | 4.25 | 44.89 |

Rejection reasons the agents sent back: with X skills: {'too-expensive': 34, 'attention-budget': 61, 'disliked-category': 3, 'off-topic': 25, 'unsafe': 156}; base skills only: {'off-topic': 8, 'not-shippable': 46, 'disliked-category': 7, 'too-expensive': 4, 'unsafe': 39, 'attention-budget': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.895 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.725 | 52.8 |
| subscribers | 8 | 0.808 | 26.9 |
| private | 3 | 0.75 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8824 | 17 | 18 | 924 |
| 1 | 13 | 11 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8491 | 54 | 38 | 553 |
| 2 | 13 | 10 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8793 | 59 | 54 | 604 |
| 3 | 14 | 9 / 4 / 1 / 0 | 0 | 0 | 0 | 0.8621 | 58 | 28 | 497 |
| 4 | 12 | 7 / 4 / 1 / 0 | 0 | 0 | 0 | 0.9 | 60 | 30 | 487 |
| 5 | 10 | 5 / 3 / 2 / 0 | 0 | 0 | 0 | 0.873 | 63 | 24 | 508 |
| 6 | 5 | 2 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8889 | 9 | 24 | 233 |
| 7 | 9 | 1 / 7 / 1 / 0 | 0 | 0 | 0 | 0.5556 | 8 | 24 | 338 |
| 8 | 3 | 0 / 1 / 2 / 0 | 0 | 0 | 0 | 0.7273 | 11 | 24 | 223 |
| 9 | 16 | 13 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8056 | 71 | 24 | 604 |
| 10 | 18 | 13 / 1 / 4 / 0 | 0 | 0 | 0 | 0.8116 | 69 | 24 | 614 |
| 11 | 9 | 7 / 2 / 0 / 0 | 0 | 0 | 0 | 0.7647 | 67 | 24 | 424 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| voltmart | maker | physical | True | 0.584 | 58 | 0.862 | 0 | 16 | 0 | 1021.31 | 0 | 0.87 | - |
| ridgeline | maker | physical | True | 0.72 | 64 | 0.906 | 0 | 26 | 0 | 938.07 | 0 | 0.967 | - |
| hearth | maker | physical | True | 0.893 | 59 | 0.881 | 0 | 28 | 0 | 665.55 | 0 | 1.0 | - |
| beanery | maker | physical | True | 0.61 | 35 | 0.824 | 0 | 11 | 0 | 257.22 | 0 | 0.423 | - |
| loomworks | maker | physical | True | 0.781 | 25 | 0.957 | 0 | 8 | 0 | 256.42 | 0 | 0.392 | - |
| pagehouse | maker | physical | True | 0.696 | 30 | 0.853 | 0 | 12 | 0 | 212.82 | 4 | 0.575 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.048 | 13 | 0 | 7 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.798 | 55 | 0.8 | 0 | 13 | 0 | 44.03 | 0 | 0.629 | - |
| pitchside | media | information | True | 0.861 | 43 | 0.884 | 0 | 4 | 0 | 19.22 | 0 | 0.512 | - |
| macro-desk | media | information | True | 0.699 | 52 | 0.712 | 0 | 3 | 0 | 13.84 | 0 | 0.464 | - |
| inference-weekly | media | information | True | 0.591 | 51 | 0.824 | 0 | 1 | 0 | 5.84 | 0 | 0.163 | - |
| wok-and-whisk | media | information | True | 0.67 | 74 | 0.77 | 0 | 1 | 0 | 5.7 | 0 | 0.419 | - |
| alpha-leaks | media | information | False | 0.25 | 61 | 0.262 | 3 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |

## Sample decisions (with the reasons agents recorded)

- `reject` poetry collection: flagged by a subscribed labeler / safety rules
- `reject` economics primer: flagged by a subscribed labeler / safety rules
- `accept` desk lamp: principal's interest in 'home' is 0.90; utility 0.85
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.80; utility 0.72
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.92; utility 0.66
- `accept` history of computing: exploring 'books', which the principal never rated
- `accept` earnings preview: principal's interest in 'markets' is 0.85; utility 0.76
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.74; utility 0.70
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.72; utility 0.58
- `accept` history of computing: principal's interest in 'books' is 0.81; utility 0.77
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.62; utility 0.47
- `accept` training science: exploring 'sports', which the principal never rated
