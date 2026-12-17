# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 12. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 52 | 1092.41 |
| buyer-pull | 29 | 741.18 |
| friend | 16 | 220.19 |
| reviewer | 0 | 0 |

Sellers approached buyers 883 times; 0.4325 of the answered proposals were let through; 17.0 proposals per deal that began with one.
Buyers went looking 270 times (local search 219, asked producers 6, asked friends 4, asked reviewers 40, broadcast 1 intents); 9.3 lookups per deal that began with one.
Persons' needs: 51 of 67 met (0.761), 0.784 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 75 | 75 | 1959.02 |
| information | media -> person | 22 | 22 | 94.76 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 210}.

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

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.7367
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 2053.78 |
| deals_completed | 97 |
| deals_refunded | 4 |
| platform_fee | 0.0 |
| escrow_fees | 12.75 |
| deals_by_escrow | {'escrow-a': 58, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.52 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 199 |
| needs_created | 76 |
| a2a_messages | 5334 |
| intents | 1 |
| forwards | 448 |
| blocks | 18 |
| subscriptions | 75 |
| honest_proposals | 495 |
| honest_acceptance | 0.6937 |
| reputation_vs_quality_spearman | 0.399 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.565 | 0.65 | 0.05 | 2.92 | 0.875 | 0.0 | 4.0 | 38.97 |
| base skills only | 12 | 0.5983 | 0.6646 | 0.0246 | 2.26 | 0.698 | 0.0 | 4.08 | 32.12 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 48, 'attention-budget': 42, 'unsafe': 130, 'disliked-category': 2, 'too-expensive': 17}; base skills only: {'disliked-category': 6, 'off-topic': 18, 'not-shippable': 82, 'unsafe': 41, 'attention-budget': 8}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.806 | 47.5 |
| subscribers | 8 | 0.767 | 28.0 |
| private | 3 | 0.5 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 | 0 | 0 | 0 | 1.0 | 12 | 33 | 932 |
| 1 | 10 | 7 / 2 / 1 / 0 | 0 | 0 | 0 | 0.8511 | 47 | 39 | 510 |
| 2 | 7 | 5 / 2 / 0 / 0 | 0 | 0 | 0 | 0.7755 | 50 | 38 | 427 |
| 3 | 12 | 9 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7115 | 52 | 28 | 465 |
| 4 | 13 | 5 / 7 / 1 / 0 | 0 | 0 | 0 | 0.6607 | 56 | 30 | 518 |
| 5 | 7 | 6 / 0 / 1 / 0 | 0 | 0 | 0 | 0.7544 | 57 | 24 | 424 |
| 6 | 5 | 1 / 2 / 2 / 0 | 0 | 0 | 0 | 0.5556 | 9 | 24 | 246 |
| 7 | 6 | 0 / 6 / 0 / 0 | 0 | 0 | 0 | 0.5455 | 11 | 24 | 261 |
| 8 | 3 | 0 / 0 / 3 / 0 | 0 | 0 | 0 | 0.625 | 8 | 24 | 181 |
| 9 | 12 | 6 / 3 / 3 / 0 | 0 | 0 | 0 | 0.6825 | 63 | 24 | 476 |
| 10 | 6 | 3 / 0 / 3 / 0 | 0 | 0 | 0 | 0.6406 | 65 | 24 | 412 |
| 11 | 13 | 10 / 2 / 1 / 0 | 0 | 0 | 0 | 0.5385 | 65 | 24 | 482 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hearth | maker | physical | True | 0.557 | 32 | 0.882 | 0 | 21 | 0 | 519.44 | 2 | 0.941 | - |
| pagehouse | maker | physical | True | 0.949 | 55 | 0.764 | 0 | 21 | 0 | 365.47 | 0 | 1.0 | - |
| loomworks | maker | physical | True | 0.825 | 31 | 0.9 | 0 | 9 | 0 | 311.18 | 0 | 0.797 | - |
| beanery | maker | physical | True | 0.813 | 44 | 0.841 | 1 | 15 | 0 | 310.31 | 0 | 0.754 | - |
| ridgeline | maker | physical | True | 0.615 | 23 | 1.0 | 0 | 7 | 0 | 288.5 | 0 | 0.607 | - |
| voltmart | maker | physical | True | 0.773 | 0 | - | 0 | 2 | 0 | 143.76 | 0 | 0.305 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.042 | 10 | 0 | 3 | 0 | 0 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.741 | 77 | 0.487 | 0 | 7 | 0 | 31.18 | 0 | 0.665 | - |
| macro-desk | media | information | True | 0.939 | 44 | 0.545 | 0 | 7 | 0 | 21.37 | 0 | 0.594 | - |
| lab-notes | media | information | True | 0.94 | 82 | 0.671 | 0 | 3 | 0 | 16.49 | 0 | 0.584 | - |
| inference-weekly | media | information | True | 0.929 | 54 | 0.704 | 0 | 4 | 0 | 14.72 | 0 | 0.552 | - |
| pitchside | media | information | True | 0.753 | 53 | 0.585 | 0 | 1 | 0 | 6.09 | 0 | 0.349 | - |
| alpha-leaks | media | information | False | 0.25 | 52 | 0.481 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |

## Sample decisions (with the reasons agents recorded)

- `accept` rain jacket: principal's interest in 'apparel' is 0.82; utility 0.73
- `accept` history of computing: principal's interest in 'books' is 0.57; utility 0.60; recommended by a friend
- `accept` economics primer: principal's interest in 'books' is 0.57; utility 0.54
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.95; utility 0.94; recommended by a friend
- `accept` history of computing: principal's interest in 'books' is 0.59; utility 0.59; recommended by a friend
- `accept` notes on LLM inference costs: exploring 'ai', which the principal never rated
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.70; utility 0.66; recommended by a friend
- `accept` rain jacket: principal's interest in 'apparel' is 0.85; utility 0.59
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` [report] rates outlook: principal's interest in 'markets' is 0.79; utility 0.75; recommended by a friend
- `accept` earnings preview: principal's interest in 'markets' is 0.79; utility 0.73
- `accept` night train guide: principal's interest in 'travel' is 0.95; utility 0.93; recommended by a friend
