# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 81 | 2474.55 |
| buyer-pull | 27 | 753.72 |
| friend | 24 | 626.32 |
| reviewer | 0 | 0 |

Sellers approached buyers 933 times; 0.5097 of the answered proposals were let through; 11.5 proposals per deal that began with one.
Buyers went looking 215 times (local search 172, asked producers 4, asked friends 2, asked reviewers 36, broadcast 1 intents); 8.0 lookups per deal that began with one.
Persons' needs: 49 of 57 met (0.86), 0.816 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 101 | 101 | 3712.01 |
| information | media -> person | 31 | 31 | 142.58 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 230}.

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
- mean_true_quality_bought: 0.735
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 3854.59 |
| deals_completed | 132 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 22.41 |
| deals_by_escrow | {'escrow-a': 94, 'escrow-b': 38} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 22.6 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 210 |
| needs_created | 69 |
| a2a_messages | 5986 |
| intents | 1 |
| forwards | 397 |
| blocks | 18 |
| subscriptions | 90 |
| honest_proposals | 544 |
| honest_acceptance | 0.7731 |
| reputation_vs_quality_spearman | 0.333 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5281 | 0.6004 | 0.0126 | 3.32 | 0.821 | 0.0 | 6.17 | 63.67 |
| base skills only | 12 | 0.5427 | 0.6486 | 0.0371 | 2.43 | 0.897 | 0.0 | 4.83 | 54.58 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'attention-budget': 53, 'off-topic': 10, 'unsafe': 107, 'too-expensive': 16}; base skills only: {'off-topic': 14, 'not-shippable': 7, 'too-expensive': 12, 'attention-budget': 11, 'disliked-category': 3, 'unsafe': 24}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.883 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.806 | 50.1 |
| subscribers | 8 | 0.947 | 30.0 |
| private | 3 | 0.857 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 8 | 24 | 893 |
| 1 | 9 | 6 / 2 / 1 / 0 | 0 | 0 | 0 | 0.8333 | 50 | 48 | 523 |
| 2 | 10 | 7 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7963 | 55 | 36 | 500 |
| 3 | 22 | 12 / 7 / 3 / 0 | 0 | 0 | 0 | 0.7541 | 60 | 33 | 671 |
| 4 | 17 | 11 / 1 / 5 / 0 | 0 | 0 | 0 | 0.7231 | 65 | 27 | 566 |
| 5 | 13 | 10 / 1 / 2 / 0 | 0 | 0 | 0 | 0.7761 | 67 | 24 | 488 |
| 6 | 7 | 4 / 1 / 2 / 0 | 0 | 0 | 0 | 0.7143 | 7 | 24 | 273 |
| 7 | 8 | 2 / 4 / 2 / 0 | 0 | 0 | 0 | 1.0 | 6 | 24 | 280 |
| 8 | 5 | 2 / 2 / 1 / 0 | 0 | 0 | 0 | 1.0 | 8 | 24 | 237 |
| 9 | 17 | 10 / 2 / 5 / 0 | 0 | 0 | 0 | 0.7778 | 72 | 24 | 542 |
| 10 | 12 | 9 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7671 | 73 | 24 | 528 |
| 11 | 11 | 8 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7123 | 73 | 24 | 485 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ridgeline | maker | physical | True | 0.586 | 78 | 0.87 | 0 | 28 | 0 | 1280.58 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.796 | 44 | 0.864 | 0 | 15 | 0 | 1022.37 | 0 | 0.929 | - |
| beanery | maker | physical | True | 0.774 | 50 | 0.9 | 0 | 23 | 0 | 569.14 | 0 | 0.847 | - |
| hearth | maker | physical | True | 0.799 | 33 | 0.829 | 0 | 14 | 0 | 337.84 | 2 | 0.742 | - |
| pagehouse | maker | physical | True | 0.892 | 26 | 0.962 | 0 | 14 | 0 | 232.71 | 0 | 0.766 | - |
| loomworks | maker | physical | True | 0.708 | 30 | 0.893 | 0 | 7 | 0 | 230.1 | 0 | 0.53 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.045 | 12 | 0 | 8 | 0 | 0 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.833 | 95 | 0.681 | 0 | 13 | 0 | 56.52 | 0 | 0.714 | - |
| macro-desk | media | information | True | 0.726 | 68 | 0.5 | 0 | 7 | 0 | 33.95 | 0 | 0.471 | - |
| inference-weekly | media | information | True | 0.79 | 35 | 0.8 | 0 | 6 | 0 | 19.29 | 0 | 0.4 | - |
| lab-notes | media | information | True | 0.75 | 36 | 0.806 | 0 | 3 | 0 | 18.7 | 0 | 0.409 | - |
| pitchside | media | information | True | 0.812 | 49 | 0.714 | 0 | 2 | 0 | 8.38 | 0 | 0.363 | - |
| alpha-leaks | media | information | False | 0.25 | 53 | 0.755 | 0 | 0 | 0 | 0 | 0 | 0.109 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] rates outlook: principal's interest in 'markets' is 0.64; utility 0.60; recommended by a friend
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.53; utility 0.54; recommended by a friend
- `accept` commodities note: principal's interest in 'markets' is 0.64; utility 0.52; recommended by a friend
- `accept` wool socks: principal's interest in 'apparel' is 0.70; utility 0.70; recommended by a friend
- `accept` history of computing: principal's interest in 'books' is 0.69; utility 0.66
- `accept` rates outlook: principal's interest in 'markets' is 0.63; utility 0.58
- `reject` pour-over kit: above the principal's price ceiling
- `reject` commodities note: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` Patagonia trek log: exploring 'travel', which the principal never rated
- `reject` single-origin beans: above the principal's price ceiling
- `reject` Premium usb-c hub: does not match what the principal likes
