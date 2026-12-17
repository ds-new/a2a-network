# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 108 | 4569.75 |
| buyer-pull | 0 | 0 |
| friend | 13 | 339.85 |
| reviewer | 0 | 0 |

Sellers approached buyers 1368 times; 0.4742 of the answered proposals were let through; 12.7 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 24 of 57 met (0.421), 0.542 of those in the round they came up. 6 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 79 | 79 | 3269.07 |
| physical | supplier -> maker | 2 | 80 | 1546.8 |
| information | media -> person | 19 | 19 | 58.96 |
| information | creator -> person | 7 | 7 | 19.37 |
| information | data -> media | 14 | 14 | 15.4 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 36, 'media': 201, 'reviewer': 0, 'creator': 48}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 174.7 | 1 | 349.2 | 35 | 0 | 51.5 |
| pagehouse | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| voltmart | maker | 11 | 775.34 | 1 | 1197.6 | 47 | 0 | 230.84 |
| ridgeline | maker | 7 | 278.04 | 0 | 0 | 22 | 0 | 71.79 |
| loomworks | maker | 12 | 437.36 | 0 | 0 | 18 | 0 | 140.36 |
| hearth | maker | 11 | 217.73 | 0 | 0 | 50 | 0 | 44.48 |
| kettle-co | maker | 9 | 203.07 | 0 | 0 | 55 | 0 | 49.07 |
| inkwell | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| circuitry | maker | 7 | 465.59 | 0 | 0 | 47 | 0 | 119.09 |
| summit-gear | maker | 14 | 689.64 | 0 | 0 | 55 | 0 | 227.64 |
| inference-weekly | media | 3 | 13.3 | 4 | 4.5 | 24 | 0 | - |
| macro-desk | media | 0 | 0 | 1 | 1.08 | 59 | 0 | - |
| lab-notes | media | 1 | 3.95 | 4 | 4.6 | 29 | 0 | - |
| pitchside | media | 0 | 0 | 1 | 1.06 | 45 | 0 | - |
| wok-and-whisk | media | 15 | 40.31 | 4 | 4.16 | 72 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 2 | 3.77 | 0 | 0 | 17 | 0 | - |
| c08 | creator | 5 | 14.94 | 6 | 335.5 | 25 | 0 | - |
| c16 | creator | 0 | 0 | 9 | 299.26 | 17 | 0 | - |

## Supply chain (derived demand)

- input_orders: 16
- goods_lots: 2
- goods_units: 80
- goods_spend: 1546.8
- datasets_bought: 14
- data_spend: 15.4
- mean_discount_off_list: 0.1877
- quotes_compared_per_order: 1.5
- production_blocked: 5
- shortages_reported: 5
- input_needs_opened: 18
- orders_by_first_touch: {'seller-push': 16}
- makers_units_sold: 79
- makers_units_unsold: 378
- makers_unsold_at_cost: 9622.8
- makers_inputs_left: 403
- makers_markdowns: 142

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 21 | 0.537 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 19 | 0.496 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 12
- mean_true_quality_bought: 0.6943
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 4909.6 |
| deals_completed | 121 |
| deals_refunded | 5 |
| platform_fee | 0.0 |
| escrow_fees | 26.27 |
| deals_by_escrow | {'escrow-a': 95, 'escrow-b': 26} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.27 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 363 |
| needs_created | 66 |
| a2a_messages | 6894 |
| intents | 0 |
| forwards | 395 |
| blocks | 20 |
| subscriptions | 92 |
| honest_proposals | 724 |
| honest_acceptance | 0.8183 |
| reputation_vs_quality_spearman | 0.431 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5466 | 0.6884 | 0.0404 | 3.1 | 0.545 | 0.0 | 6.33 | 89.96 |
| base skills only | 12 | 0.5359 | 0.6725 | 0.0437 | 1.59 | 0.25 | 2.0 | 2.42 | 30.19 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 12, 'disliked-category': 4, 'unsafe': 72, 'attention-budget': 74, 'too-expensive': 1}; base skills only: {'off-topic': 14, 'not-shippable': 15, 'attention-budget': 15, 'too-expensive': 6, 'unsafe': 36}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.882 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.656 | 60.1 |
| subscribers | 8 | 0.136 | 23.2 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8889 | 18 | 30 | 1055 |
| 1 | 17 | 17 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8387 | 95 | 60 | 716 |
| 2 | 11 | 9 / 0 / 2 / 0 | 2 | 0 | 0 | 0.7976 | 85 | 60 | 625 |
| 3 | 18 | 16 / 0 / 2 / 0 | 2 | 0 | 0 | 0.7975 | 81 | 60 | 704 |
| 4 | 17 | 16 / 0 / 1 / 0 | 1 | 0 | 0 | 0.8313 | 84 | 60 | 684 |
| 5 | 11 | 10 / 0 / 1 / 0 | 1 | 0 | 0 | 0.7654 | 82 | 58 | 591 |
| 6 | 2 | 0 / 0 / 2 / 0 | 0 | 0 | 1 | 0.7 | 10 | 41 | 238 |
| 7 | 1 | 1 / 0 / 0 / 0 | 1 | 0 | 1 | 1.0 | 9 | 51 | 194 |
| 8 | 1 | 1 / 0 / 0 / 0 | 1 | 0 | 2 | 0.875 | 8 | 42 | 180 |
| 9 | 15 | 15 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8721 | 86 | 42 | 626 |
| 10 | 16 | 13 / 0 / 3 / 0 | 2 | 0 | 0 | 0.7765 | 89 | 42 | 671 |
| 11 | 11 | 9 / 0 / 2 / 0 | 2 | 0 | 0 | 0.8378 | 77 | 42 | 610 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.657 | 25 | 0.88 | 0 | 5 | 0 | 14.94 | 0 | 0.692 | - |
| c00 | creator | information | True | 0.755 | 17 | 0.824 | 0 | 2 | 0 | 3.77 | 0 | 0.188 | - |
| c16 | creator | information | True | 0.793 | 17 | 0.706 | 0 | 0 | 0 | 0 | 0 | 0.571 | - |
| tickstream | data | information | True | 0.641 | 19 | 1.0 | 0 | 8 | 0 | 9.02 | 0 | 0.517 | - |
| fieldwire | data | information | True | 0.796 | 17 | 1.0 | 0 | 6 | 0 | 6.24 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.861 | 47 | 0.8 | 0 | 11 | 0 | 775.34 | 0 | 0.844 | - |
| summit-gear | maker | physical | True | 0.629 | 55 | 0.926 | 0 | 14 | 0 | 689.64 | 0 | 0.771 | - |
| circuitry | maker | physical | True | 0.942 | 47 | 0.636 | 0 | 7 | 0 | 465.59 | 0 | 0.748 | - |
| loomworks | maker | physical | True | 0.949 | 18 | 1.0 | 0 | 12 | 0 | 437.36 | 0 | 0.76 | - |
| ridgeline | maker | physical | True | 0.806 | 22 | 0.909 | 0 | 7 | 0 | 278.04 | 0 | 0.654 | - |
| hearth | maker | physical | True | 0.853 | 50 | 0.851 | 0 | 11 | 0 | 217.73 | 0 | 0.647 | - |
| kettle-co | maker | physical | True | 0.593 | 55 | 0.852 | 0 | 9 | 0 | 203.07 | 0 | 0.471 | - |
| beanery | maker | physical | True | 0.812 | 35 | 0.882 | 0 | 8 | 0 | 174.7 | 0 | 0.626 | - |
| pagehouse | maker | physical | True | 0.574 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| inkwell | maker | physical | True | 0.635 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.036 | 26 | 0 | 4 | 0 | 0 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.567 | 72 | 0.792 | 0 | 15 | 0 | 40.31 | 0 | 0.765 | - |
| inference-weekly | media | information | True | 0.944 | 24 | 0.833 | 0 | 3 | 0 | 13.3 | 0 | 0.248 | - |
| lab-notes | media | information | True | 0.55 | 29 | 0.655 | 0 | 1 | 0 | 3.95 | 0 | 0.135 | - |
| macro-desk | media | information | True | 0.807 | 59 | 0.627 | 0 | 0 | 0 | 0 | 0 | 0.63 | - |
| pitchside | media | information | True | 0.949 | 45 | 0.651 | 0 | 0 | 0 | 0 | 0 | 0.302 | - |
| alpha-leaks | media | information | False | 0.25 | 56 | 0.714 | 0 | 0 | 1 | 0 | 0 | 0.176 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.633 | 16 | 1.0 | 0 | 1 | 0 | 1191.61 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.763 | 20 | 1.0 | 0 | 1 | 0 | 347.45 | 0 | 0.322 | - |
| millworks | supplier | physical | True | 0.779 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.615 | 19 | 0.889 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` rates outlook: principal's interest in 'markets' is 0.79; utility 0.68
- `accept` earnings preview: principal's interest in 'markets' is 0.79; utility 0.64
- `accept` portable ssd: principal's interest in 'electronics' is 0.40; utility 0.37
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.78; utility 0.75; recommended by a friend
- `accept` rates outlook: principal's interest in 'markets' is 0.43; utility 0.37; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` [report] FX weekly: principal's interest in 'markets' is 0.86; utility 0.75; x_rank position 3
- `accept` espresso blend: principal's interest in 'coffee' is 0.47; utility 0.42; x_rank position 2
- `reject` rates outlook: relevant, but attention for this tick is used up
- `accept` league preview: principal's interest in 'sports' is 0.60; utility 0.52; recommended by a friend
- `accept` spice blending: principal's interest in 'cooking' is 0.86; utility 0.84; recommended by a friend
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.86; utility 0.81
- `produce` coffee: 5 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 79%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 10.75 vs limit 27.05
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 77%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 36.85 vs limit 86.0; also asking 1 other seller(s) for a price
