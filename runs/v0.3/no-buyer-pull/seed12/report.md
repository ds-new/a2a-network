# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 12. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 103 | 3564.09 |
| buyer-pull | 0 | 0 |
| friend | 19 | 751.68 |
| reviewer | 0 | 0 |

Sellers approached buyers 1479 times; 0.4663 of the answered proposals were let through; 14.4 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 34 of 70 met (0.486), 0.559 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 94 | 94 | 3205.94 |
| physical | supplier -> maker | 2 | 80 | 1047.2 |
| information | creator -> person | 9 | 9 | 26.9 |
| information | media -> person | 6 | 6 | 22.86 |
| information | data -> media | 11 | 11 | 12.87 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 36, 'media': 175, 'reviewer': 0, 'creator': 81}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 139.08 | 0 | 0 | 32 | 0 | 31.28 |
| pagehouse | maker | 2 | 28.53 | 0 | 0 | 24 | 0 | 4.33 |
| voltmart | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ridgeline | maker | 15 | 552.19 | 0 | 0 | 53 | 0 | 90.19 |
| loomworks | maker | 4 | 145.47 | 0 | 0 | 30 | 0 | 46.47 |
| hearth | maker | 27 | 682.91 | 1 | 392 | 93 | 0 | 193.96 |
| kettle-co | maker | 16 | 452.18 | 0 | 0 | 71 | 0 | 144.18 |
| inkwell | maker | 1 | 16.99 | 0 | 0 | 23 | 0 | 4.89 |
| circuitry | maker | 9 | 532.57 | 0 | 0 | 23 | 0 | 87.07 |
| summit-gear | maker | 13 | 603.55 | 1 | 655.2 | 35 | 0 | 174.55 |
| inference-weekly | media | 2 | 5.47 | 3 | 3.45 | 48 | 0 | - |
| macro-desk | media | 0 | 0 | 1 | 1.29 | 36 | 0 | - |
| lab-notes | media | 1 | 4.27 | 4 | 4.71 | 53 | 0 | - |
| pitchside | media | 3 | 12.51 | 1 | 1.03 | 45 | 0 | - |
| wok-and-whisk | media | 0 | 0 | 2 | 2.39 | 37 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 4 | 12.95 | 0 | 0 | 58 | 0 | - |
| c08 | creator | 4 | 10.15 | 5 | 99.8 | 42 | 0 | - |
| c16 | creator | 1 | 3.31 | 8 | 249.28 | 17 | 0 | - |

## Supply chain (derived demand)

- input_orders: 13
- goods_lots: 2
- goods_units: 80
- goods_spend: 1047.2
- datasets_bought: 11
- data_spend: 12.87
- mean_discount_off_list: 0.1874
- quotes_compared_per_order: 1.0
- production_blocked: 6
- shortages_reported: 6
- input_needs_opened: 15
- orders_by_first_touch: {'seller-push': 13}
- makers_units_sold: 94
- makers_units_unsold: 358
- makers_unsold_at_cost: 8474.95
- makers_inputs_left: 408
- makers_markdowns: 123

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 19 | 0.496 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 13 | 0.371 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 14
- mean_true_quality_bought: 0.8036
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 4315.77 |
| deals_completed | 122 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 26.09 |
| deals_by_escrow | {'escrow-a': 68, 'escrow-b': 54} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 32.83 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 352 |
| needs_created | 82 |
| a2a_messages | 7119 |
| intents | 0 |
| forwards | 303 |
| blocks | 20 |
| subscriptions | 96 |
| honest_proposals | 839 |
| honest_acceptance | 0.7877 |
| reputation_vs_quality_spearman | 0.493 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.6128 | 0.7092 | 0.0268 | 3.1 | 0.567 | 0.0 | 5.33 | 76.82 |
| base skills only | 12 | 0.6111 | 0.7449 | 0.0329 | 1.69 | 0.425 | 4.0 | 3.75 | 66.45 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 13, 'disliked-category': 1, 'attention-budget': 140, 'too-expensive': 16, 'unsafe': 54}; base skills only: {'off-topic': 14, 'attention-budget': 20, 'not-shippable': 3, 'unsafe': 26, 'disliked-category': 1, 'blocked': 1, 'too-expensive': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.885 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.595 | 66.8 |
| subscribers | 8 | 0.414 | 24.6 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 25 | 42 | 1048 |
| 1 | 7 | 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8182 | 101 | 60 | 623 |
| 2 | 5 | 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7835 | 97 | 60 | 573 |
| 3 | 16 | 14 / 0 / 2 / 0 | 1 | 0 | 2 | 0.8 | 86 | 60 | 693 |
| 4 | 8 | 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.7356 | 89 | 60 | 619 |
| 5 | 19 | 15 / 0 / 4 / 0 | 3 | 0 | 0 | 0.7692 | 93 | 51 | 734 |
| 6 | 6 | 1 / 0 / 5 / 0 | 0 | 0 | 0 | 0.7647 | 17 | 41 | 322 |
| 7 | 2 | 2 / 0 / 0 / 0 | 0 | 0 | 2 | 0.875 | 16 | 46 | 226 |
| 8 | 3 | 2 / 0 / 1 / 0 | 0 | 0 | 0 | 0.9167 | 12 | 42 | 227 |
| 9 | 22 | 21 / 0 / 1 / 0 | 4 | 0 | 1 | 0.8163 | 101 | 42 | 733 |
| 10 | 13 | 9 / 0 / 4 / 0 | 0 | 0 | 0 | 0.7573 | 103 | 42 | 611 |
| 11 | 21 | 19 / 0 / 2 / 0 | 3 | 0 | 0 | 0.7374 | 99 | 42 | 710 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.637 | 58 | 0.707 | 0 | 4 | 0 | 12.95 | 0 | 0.545 | - |
| c08 | creator | information | True | 0.778 | 42 | 0.667 | 0 | 4 | 0 | 10.15 | 0 | 0.482 | - |
| c16 | creator | information | True | 0.725 | 17 | 0.706 | 0 | 1 | 0 | 3.31 | 0 | 0.587 | - |
| tickstream | data | information | True | 0.609 | 19 | 1.0 | 0 | 8 | 0 | 9.11 | 0 | 0.795 | - |
| fieldwire | data | information | True | 0.677 | 17 | 1.0 | 0 | 3 | 0 | 3.65 | 0 | 0.708 | - |
| hearth | maker | physical | True | 0.876 | 93 | 0.833 | 0 | 27 | 0 | 682.91 | 0 | 0.998 | - |
| summit-gear | maker | physical | True | 0.755 | 35 | 0.882 | 0 | 13 | 0 | 603.55 | 0 | 0.954 | - |
| ridgeline | maker | physical | True | 0.719 | 53 | 0.885 | 0 | 15 | 0 | 552.19 | 0 | 0.852 | - |
| circuitry | maker | physical | True | 0.674 | 23 | 0.87 | 0 | 9 | 0 | 532.57 | 0 | 0.747 | - |
| kettle-co | maker | physical | True | 0.794 | 71 | 0.676 | 0 | 16 | 0 | 452.18 | 0 | 0.819 | - |
| loomworks | maker | physical | True | 0.94 | 30 | 0.8 | 0 | 4 | 0 | 145.47 | 0 | 0.441 | - |
| beanery | maker | physical | True | 0.878 | 32 | 0.844 | 0 | 7 | 0 | 139.08 | 0 | 0.564 | - |
| pagehouse | maker | physical | True | 0.869 | 24 | 0.583 | 0 | 2 | 0 | 28.53 | 0 | 0.205 | - |
| inkwell | maker | physical | True | 0.693 | 23 | 0.591 | 0 | 1 | 0 | 16.99 | 0 | 0.179 | - |
| voltmart | maker | physical | True | 0.586 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.026 | 28 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| pitchside | media | information | True | 0.829 | 45 | 0.778 | 0 | 3 | 0 | 12.51 | 0 | 0.424 | - |
| inference-weekly | media | information | True | 0.565 | 48 | 0.66 | 0 | 2 | 0 | 5.47 | 0 | 0.341 | - |
| lab-notes | media | information | True | 0.634 | 53 | 0.623 | 0 | 1 | 0 | 4.27 | 0 | 0.304 | - |
| macro-desk | media | information | True | 0.791 | 36 | 0.75 | 0 | 0 | 0 | 0 | 0 | 0.593 | - |
| wok-and-whisk | media | information | True | 0.736 | 37 | 0.892 | 0 | 0 | 0 | 0 | 0 | 0.104 | - |
| alpha-leaks | media | information | False | 0.25 | 52 | 0.308 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.884 | 21 | 1.0 | 0 | 1 | 0 | 651.92 | 0 | 0.865 | - |
| terra-agri | supplier | physical | True | 0.65 | 25 | 1.0 | 0 | 1 | 0 | 390.04 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.795 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.917 | 21 | 0.952 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` commodities note: principal's interest in 'markets' is 0.91; utility 0.83; recommended by a friend
- `accept` commodities note: principal's interest in 'markets' is 0.91; utility 0.82; recommended by a friend
- `accept` earnings preview: principal's interest in 'markets' is 0.91; utility 0.77
- `accept` earnings preview: principal's interest in 'markets' is 0.90; utility 0.77
- `accept` commodities note: principal's interest in 'markets' is 0.90; utility 0.75; recommended by a friend
- `accept` commodities note: principal's interest in 'markets' is 0.90; utility 0.72; recommended by a friend
- `accept` running shorts: principal's interest in 'apparel' is 0.61; utility 0.57
- `accept` running shorts: principal's interest in 'apparel' is 0.61; utility 0.54
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.83; utility 0.83; recommended by a friend
- `accept` running shorts: principal's interest in 'apparel' is 0.71; utility 0.71; recommended by a friend
- `accept` running shorts: principal's interest in 'apparel' is 0.71; utility 0.64
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 3 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 33%
