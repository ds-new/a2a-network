# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 12. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 72 | 3041.05 |
| friend | 9 | 158.87 |
| reviewer | 23 | 600.86 |

Sellers approached buyers 11 times; 0.1111 of the answered proposals were let through; 11.0 proposals per deal that began with one.
Buyers went looking 377 times (local search 306, asked producers 25, asked friends 4, asked reviewers 35, broadcast 7 intents); 5.2 lookups per deal that began with one.
Persons' needs: 47 of 59 met (0.797), 0.723 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 38 | 38 | 1496.92 |
| physical | supplier -> maker | 3 | 120 | 1304.8 |
| physical | maker -> reviewer | 25 | 25 | 915.14 |
| information | media -> person | 10 | 10 | 39.45 |
| information | data -> media | 21 | 21 | 23.7 |
| information | creator -> person | 7 | 7 | 20.77 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 79.54 | 0 | 0 | 0 | 0 | 17.94 |
| pagehouse | maker | 4 | 59.52 | 1 | 213.6 | 0 | 1 | 11.12 |
| voltmart | maker | 3 | 225.55 | 1 | 878 | 1 | 1 | 77.05 |
| ridgeline | maker | 7 | 269.51 | 0 | 0 | 2 | 0 | 55.01 |
| loomworks | maker | 2 | 75.27 | 0 | 0 | 2 | 0 | 25.77 |
| hearth | maker | 14 | 329.55 | 0 | 0 | 0 | 0 | 79.3 |
| kettle-co | maker | 9 | 229.33 | 0 | 0 | 0 | 0 | 67.63 |
| inkwell | maker | 1 | 18.15 | 1 | 213.2 | 0 | 1 | 6.05 |
| circuitry | maker | 12 | 796.33 | 0 | 0 | 2 | 0 | 202.33 |
| summit-gear | maker | 5 | 219.34 | 0 | 0 | 0 | 0 | 54.34 |
| inference-weekly | media | 0 | 0 | 6 | 6.48 | 0 | 6 | - |
| macro-desk | media | 5 | 15.67 | 4 | 4.64 | 0 | 4 | - |
| lab-notes | media | 3 | 14.25 | 5 | 5.9 | 0 | 5 | - |
| pitchside | media | 2 | 5.9 | 3 | 3.11 | 0 | 5 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.57 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 454.33 | 0 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 392.8 | 0 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 6 | 17.82 | 3 | 139.64 | 0 | 8 | - |
| c08 | creator | 1 | 2.51 | 0 | 0 | 0 | 2 | - |
| c16 | creator | 0 | 0 | 0 | 0 | 0 | 7 | - |

## Supply chain (derived demand)

- input_orders: 24
- goods_lots: 3
- goods_units: 120
- goods_spend: 1304.8
- datasets_bought: 21
- data_spend: 23.7
- mean_discount_off_list: 0.1624
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 25
- orders_by_first_touch: {'buyer-pull': 24}
- makers_units_sold: 61
- makers_units_unsold: 442
- makers_unsold_at_cost: 10549.94
- makers_inputs_left: 397
- makers_markdowns: 150

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 454.33 | 11 | 0.033 | 35 | 12.43 | 10 | 19 | 0.625 |
| trail-tested | True | 12 | 392.8 | 12 | 0.039 | 32 | 12.62 | 13 | 13 | 0.559 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.7702
- share_bought_with_test_results: 0.786
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 18
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 3800.78 |
| deals_completed | 104 |
| deals_refunded | 9 |
| platform_fee | 0.0 |
| escrow_fees | 20.39 |
| deals_by_escrow | {'escrow-a': 87, 'escrow-b': 17} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 32.72 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 403 |
| needs_created | 72 |
| a2a_messages | 4404 |
| intents | 7 |
| forwards | 184 |
| blocks | 2 |
| subscriptions | 49 |
| honest_proposals | 7 |
| honest_acceptance | 0.1818 |
| reputation_vs_quality_spearman | 0.296 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5225 | 0.623 | 0.0157 | 1.33 | 0.793 | 0.0 | 2.42 | 31.63 |
| base skills only | 12 | 0.5072 | 0.6613 | 0.0269 | 1.29 | 0.8 | 0.0 | 2.17 | 29.79 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 118, 'too-expensive': 10, 'off-topic': 22, 'attention-budget': 43}; base skills only: {'not-shippable': 50, 'attention-budget': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.87 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.862 | 0.0 |
| subscribers | 8 | 0.708 | 0.0 |
| private | 3 | 0.833 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 0 / 9 / 0 / 0 | 0 | 6 | 0 | - | 0 | 0 | 1124 |
| 1 | 4 | 0 / 4 / 0 / 0 | 1 | 2 | 0 | - | 0 | 0 | 280 |
| 2 | 12 | 0 / 11 / 0 / 1 | 3 | 6 | 0 | - | 0 | 0 | 343 |
| 3 | 9 | 0 / 9 / 0 / 0 | 0 | 6 | 0 | - | 0 | 2 | 272 |
| 4 | 8 | 0 / 8 / 0 / 0 | 1 | 4 | 0 | 0.3333 | 4 | 0 | 264 |
| 5 | 6 | 0 / 4 / 1 / 1 | 2 | 1 | 0 | 0.0 | 1 | 0 | 223 |
| 6 | 9 | 0 / 5 / 1 / 3 | 2 | 0 | 0 | 0.0 | 1 | 1 | 310 |
| 7 | 10 | 0 / 5 / 2 / 3 | 2 | 0 | 0 | 0.0 | 1 | 1 | 304 |
| 8 | 6 | 0 / 2 / 1 / 3 | 1 | 0 | 0 | - | 0 | 0 | 269 |
| 9 | 6 | 0 / 3 / 2 / 1 | 1 | 0 | 0 | 0.0 | 0 | 0 | 258 |
| 10 | 18 | 0 / 7 / 2 / 9 | 6 | 0 | 0 | - | 0 | 0 | 444 |
| 11 | 7 | 0 / 5 / 0 / 2 | 5 | 0 | 0 | - | 0 | 0 | 313 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.637 | 0 | - | 0 | 6 | 0 | 17.82 | 0 | 0.739 | - |
| c08 | creator | information | True | 0.778 | 0 | - | 0 | 1 | 0 | 2.51 | 0 | 0.264 | - |
| c16 | creator | information | True | 0.725 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.041 | - |
| tickstream | data | information | True | 0.609 | 0 | - | 0 | 16 | 0 | 17.89 | 0 | 0.965 | - |
| fieldwire | data | information | True | 0.677 | 0 | - | 0 | 5 | 0 | 5.6 | 0 | 0.641 | - |
| circuitry | maker | physical | True | 0.674 | 2 | 0.0 | 0 | 12 | 0 | 796.33 | 0 | 1.0 | - |
| hearth | maker | physical | True | 0.876 | 0 | - | 0 | 14 | 0 | 329.55 | 0 | 0.852 | - |
| ridgeline | maker | physical | True | 0.719 | 2 | 0.5 | 0 | 7 | 0 | 269.51 | 0 | 0.704 | - |
| kettle-co | maker | physical | True | 0.794 | 0 | - | 0 | 9 | 0 | 229.33 | 0 | 0.59 | - |
| voltmart | maker | physical | True | 0.586 | 1 | 0.0 | 0 | 3 | 0 | 225.55 | 0 | 0.335 | - |
| summit-gear | maker | physical | True | 0.755 | 0 | - | 0 | 5 | 0 | 219.34 | 0 | 0.41 | - |
| beanery | maker | physical | True | 0.878 | 0 | - | 0 | 4 | 0 | 79.54 | 0 | 0.476 | - |
| loomworks | maker | physical | True | 0.94 | 2 | 0.5 | 0 | 2 | 0 | 75.27 | 0 | 0.247 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 9 | 67.67 | 0 | 0.016 | scam-risk |
| pagehouse | maker | physical | True | 0.869 | 0 | 0.0 | 0 | 4 | 0 | 59.52 | 2 | 0.502 | - |
| inkwell | maker | physical | True | 0.693 | 0 | 0.0 | 0 | 1 | 0 | 18.15 | 2 | 0.463 | - |
| macro-desk | media | information | True | 0.791 | 0 | - | 0 | 5 | 0 | 15.67 | 0 | 0.679 | - |
| lab-notes | media | information | True | 0.634 | 0 | - | 0 | 3 | 0 | 14.25 | 0 | 0.625 | - |
| pitchside | media | information | True | 0.829 | 0 | - | 0 | 2 | 0 | 5.9 | 0 | 0.549 | - |
| inference-weekly | media | information | True | 0.565 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.148 | - |
| wok-and-whisk | media | information | True | 0.736 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.358 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.675 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.652 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.407 | - |
| evergrade | supplier | physical | True | 0.917 | 0 | - | 0 | 1 | 0 | 873.61 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.884 | 0 | - | 0 | 2 | 0 | 424.66 | 0 | 0.481 | - |
| terra-agri | supplier | physical | True | 0.65 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.795 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` FX weekly: principal's interest in 'markets' is 0.89; utility 0.72; recommended by a friend
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.63; utility 0.59; recommended by a friend
- `accept` water filter: principal's interest in 'outdoor' is 0.80; utility 0.70; recommended by a friend
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.80; utility 0.73
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `accept` [report] rail pass hacks: principal's interest in 'travel' is 0.91; utility 0.85; recommended by a friend; x_rank position 0
- `accept` rail pass hacks: principal's interest in 'travel' is 0.91; utility 0.85; recommended by a friend; x_rank position 1
- `accept` pour-over kit: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.84; utility 0.79
- `accept` [report] FX weekly: principal's interest in 'markets' is 0.60; utility 0.53; recommended by a friend
- `accept` GPU market weekly: principal's interest in 'ai' is 0.47; utility 0.41; recommended by a friend
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 6 not reached yet, 2 open intents, acceptance so far 20%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.50, list 6.43 vs limit 13.09; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 4 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 25.72 vs limit 71.16; also asking 1 other seller(s) for a price
