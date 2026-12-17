# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 14. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 63 | 2558.22 |
| buyer-pull | 43 | 1163.37 |
| friend | 17 | 360.31 |
| reviewer | 0 | 0 |

Sellers approached buyers 886 times; 0.4771 of the answered proposals were let through; 14.1 proposals per deal that began with one.
Buyers went looking 230 times (local search 184, asked producers 3, asked friends 0, asked reviewers 43, broadcast 0 intents); 5.3 lookups per deal that began with one.
Persons' needs: 57 of 68 met (0.838), 0.719 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 94 | 94 | 3928.42 |
| information | media -> person | 29 | 29 | 153.48 |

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

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.7673
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 43

## Totals

| metric | value |
|---|---|
| gmv | 4081.9 |
| deals_completed | 123 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 21.68 |
| deals_by_escrow | {'escrow-a': 106, 'escrow-b': 17} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.19 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 191 |
| needs_created | 81 |
| a2a_messages | 5847 |
| intents | 0 |
| forwards | 312 |
| blocks | 23 |
| subscriptions | 79 |
| honest_proposals | 495 |
| honest_acceptance | 0.7675 |
| reputation_vs_quality_spearman | 0.477 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.538 | 0.6712 | 0.0313 | 3.1 | 0.829 | 0.0 | 5.83 | 61.83 |
| base skills only | 12 | 0.5145 | 0.6197 | 0.059 | 2.12 | 0.848 | 0.0 | 4.42 | 46.86 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 27, 'attention-budget': 48, 'disliked-category': 2, 'too-expensive': 14, 'unsafe': 100}; base skills only: {'off-topic': 14, 'disliked-category': 8, 'attention-budget': 4, 'too-expensive': 7, 'unsafe': 37, 'not-shippable': 12}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.806 | 48.5 |
| subscribers | 8 | 0.826 | 26.8 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 14 | 30 | 886 |
| 1 | 8 | 4 / 4 / 0 / 0 | 0 | 0 | 0 | 0.7692 | 52 | 38 | 442 |
| 2 | 11 | 5 / 5 / 1 / 0 | 0 | 0 | 0 | 0.6909 | 56 | 51 | 547 |
| 3 | 11 | 6 / 5 / 0 / 0 | 0 | 0 | 0 | 0.7586 | 58 | 23 | 483 |
| 4 | 15 | 13 / 1 / 1 / 0 | 0 | 0 | 0 | 0.8571 | 57 | 26 | 538 |
| 5 | 13 | 7 / 4 / 2 / 0 | 0 | 0 | 0 | 0.8704 | 55 | 24 | 546 |
| 6 | 12 | 2 / 7 / 3 / 0 | 0 | 0 | 0 | 0.8 | 10 | 24 | 359 |
| 7 | 8 | 1 / 4 / 3 / 0 | 0 | 0 | 0 | 0.7143 | 7 | 24 | 287 |
| 8 | 8 | 2 / 4 / 2 / 0 | 0 | 0 | 0 | 0.5556 | 8 | 24 | 273 |
| 9 | 15 | 8 / 4 / 3 / 0 | 0 | 0 | 0 | 0.7667 | 62 | 24 | 547 |
| 10 | 5 | 4 / 0 / 1 / 0 | 0 | 0 | 0 | 0.7069 | 61 | 24 | 426 |
| 11 | 16 | 10 / 5 / 1 / 0 | 0 | 0 | 0 | 0.6981 | 55 | 24 | 513 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| voltmart | maker | physical | True | 0.737 | 74 | 0.882 | 0 | 24 | 0 | 1894.3 | 0 | 1.0 | - |
| loomworks | maker | physical | True | 0.803 | 38 | 0.838 | 0 | 26 | 0 | 967.3 | 0 | 0.827 | - |
| hearth | maker | physical | True | 0.816 | 49 | 0.717 | 1 | 21 | 0 | 519.55 | 0 | 0.892 | - |
| pagehouse | maker | physical | True | 0.652 | 37 | 0.811 | 0 | 14 | 0 | 257.36 | 0 | 0.619 | - |
| ridgeline | maker | physical | True | 0.655 | 2 | 0.5 | 0 | 4 | 0 | 147.45 | 2 | 0.354 | - |
| beanery | maker | physical | True | 0.831 | 38 | 0.868 | 0 | 5 | 0 | 113.35 | 0 | 0.448 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.054 | 12 | 0 | 7 | 0 | 0 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.849 | 53 | 0.717 | 0 | 11 | 0 | 59.97 | 0 | 0.619 | - |
| pitchside | media | information | True | 0.782 | 38 | 0.757 | 0 | 8 | 0 | 42.96 | 0 | 0.362 | - |
| inference-weekly | media | information | True | 0.583 | 82 | 0.707 | 0 | 7 | 0 | 33.59 | 0 | 0.509 | - |
| macro-desk | media | information | True | 0.711 | 12 | 0.833 | 0 | 2 | 0 | 6.53 | 0 | 0.132 | - |
| lab-notes | media | information | True | 0.899 | 72 | 0.694 | 0 | 1 | 0 | 5.67 | 0 | 0.435 | - |
| alpha-leaks | media | information | False | 0.25 | 55 | 0.473 | 3 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |

## Sample decisions (with the reasons agents recorded)

- `reject` ceramic mug set: relevant, but attention for this tick is used up
- `reject` ceramic mug set: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` running shorts: principal's interest in 'apparel' is 0.64; utility 0.56
- `accept` running shorts: principal's interest in 'apparel' is 0.64; utility 0.56
- `accept` running shorts: principal's interest in 'apparel' is 0.64; utility 0.56
- `accept` running shorts: principal's interest in 'apparel' is 0.80; utility 0.74
- `accept` wool socks: principal's interest in 'apparel' is 0.80; utility 0.59
- `accept` wool socks: principal's interest in 'apparel' is 0.80; utility 0.57
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.77; utility 0.73
- `accept` transfer rumours: exploring 'sports', which the principal never rated
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
