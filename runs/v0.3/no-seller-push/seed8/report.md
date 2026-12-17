# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 76 | 3074.77 |
| friend | 7 | 19.03 |
| reviewer | 23 | 553.09 |

Sellers approached buyers 9 times; 0.0909 of the answered proposals were let through; 9.0 proposals per deal that began with one.
Buyers went looking 241 times (local search 191, asked producers 16, asked friends 0, asked reviewers 30, broadcast 4 intents); 3.2 lookups per deal that began with one.
Persons' needs: 53 of 57 met (0.93), 0.83 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 3 | 120 | 1737.2 |
| physical | maker -> person | 35 | 35 | 1023.79 |
| physical | maker -> reviewer | 22 | 22 | 786.42 |
| information | media -> person | 17 | 17 | 58.65 |
| information | data -> media | 21 | 21 | 24.11 |
| information | creator -> person | 8 | 8 | 16.72 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 82.26 | 0 | 0 | 0 | 0 | 20.66 |
| pagehouse | maker | 1 | 19.32 | 0 | 0 | 0 | 0 | 7.22 |
| voltmart | maker | 1 | 70.18 | 1 | 871.6 | 1 | 1 | 20.68 |
| ridgeline | maker | 11 | 419.16 | 1 | 430.8 | 1 | 1 | 122.16 |
| loomworks | maker | 6 | 201.21 | 1 | 434.8 | 1 | 1 | 55.34 |
| hearth | maker | 14 | 326.16 | 0 | 0 | 0 | 0 | 83.61 |
| kettle-co | maker | 7 | 167.82 | 0 | 0 | 0 | 0 | 52.32 |
| inkwell | maker | 6 | 98.39 | 0 | 0 | 0 | 0 | 25.79 |
| circuitry | maker | 3 | 220.58 | 0 | 0 | 2 | 0 | 72.08 |
| summit-gear | maker | 2 | 110.54 | 0 | 0 | 0 | 0 | 44.54 |
| inference-weekly | media | 1 | 3.19 | 4 | 4.56 | 0 | 4 | - |
| macro-desk | media | 8 | 19.92 | 5 | 6.02 | 0 | 5 | - |
| lab-notes | media | 2 | 8 | 5 | 5.73 | 0 | 5 | - |
| pitchside | media | 4 | 17.78 | 4 | 4.48 | 0 | 4 | - |
| wok-and-whisk | media | 2 | 8.62 | 3 | 3.32 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 314.41 | 0 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 404.0 | 0 | 33 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 4 | 6.62 | 2 | 57.94 | 0 | 6 | - |
| c08 | creator | 2 | 4.5 | 1 | 36.64 | 0 | 9 | - |
| c16 | creator | 2 | 4.73 | 4 | 89.52 | 0 | 16 | - |

## Supply chain (derived demand)

- input_orders: 24
- goods_lots: 3
- goods_units: 120
- goods_spend: 1737.2
- datasets_bought: 21
- data_spend: 24.11
- mean_discount_off_list: 0.1429
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 24
- orders_by_first_touch: {'buyer-pull': 24}
- makers_units_sold: 55
- makers_units_unsold: 462
- makers_unsold_at_cost: 12421.39
- makers_inputs_left: 383
- makers_markdowns: 157

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 314.41 | 9 | 0.042 | 29 | 5.33 | 6 | 14 | 0.524 |
| trail-tested | True | 11 | 404.0 | 11 | 0.031 | 30 | 12.28 | 17 | 12 | 0.486 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.7688
- share_bought_with_test_results: 0.8
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 22
- evidence_requests: 30

## Totals

| metric | value |
|---|---|
| gmv | 3646.89 |
| deals_completed | 106 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 18.58 |
| deals_by_escrow | {'escrow-a': 97, 'escrow-b': 9} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 19.24 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 406 |
| needs_created | 69 |
| a2a_messages | 4152 |
| intents | 4 |
| forwards | 111 |
| blocks | 0 |
| subscriptions | 35 |
| honest_proposals | 5 |
| honest_acceptance | 0.2 |
| reputation_vs_quality_spearman | 0.671 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.469 | 0.6622 | 0.0135 | 1.03 | 0.867 | 0.0 | 2.17 | 26.45 |
| base skills only | 12 | 0.4646 | 0.6 | 0.0 | 1.08 | 1.0 | 0.0 | 2.83 | 24.08 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 27, 'unsafe': 20, 'attention-budget': 47, 'too-expensive': 10}; base skills only: {'not-shippable': 6, 'off-topic': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.874 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.879 | 0.0 |
| subscribers | 8 | 1.0 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 0 / 9 / 0 / 0 | 0 | 6 | 0 | - | 0 | 0 | 1084 |
| 1 | 6 | 0 / 6 / 0 / 0 | 1 | 4 | 0 | - | 0 | 0 | 268 |
| 2 | 11 | 0 / 11 / 0 / 0 | 3 | 6 | 0 | - | 0 | 0 | 302 |
| 3 | 15 | 0 / 12 / 0 / 3 | 1 | 5 | 0 | 1.0 | 1 | 0 | 448 |
| 4 | 7 | 0 / 5 / 0 / 2 | 2 | 1 | 0 | 0.0 | 1 | 2 | 245 |
| 5 | 11 | 0 / 9 / 1 / 1 | 4 | 0 | 0 | - | 0 | 0 | 304 |
| 6 | 4 | 0 / 1 / 1 / 2 | 1 | 0 | 0 | 0.0 | 2 | 0 | 224 |
| 7 | 8 | 0 / 3 / 2 / 3 | 1 | 0 | 0 | 0.0 | 1 | 2 | 261 |
| 8 | 8 | 0 / 3 / 1 / 4 | 3 | 0 | 0 | - | 0 | 0 | 247 |
| 9 | 7 | 0 / 2 / 0 / 5 | 1 | 0 | 0 | - | 0 | 0 | 255 |
| 10 | 10 | 0 / 7 / 1 / 2 | 3 | 0 | 0 | - | 0 | 0 | 259 |
| 11 | 10 | 0 / 8 / 1 / 1 | 4 | 0 | 0 | - | 0 | 0 | 255 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.742 | 0 | - | 0 | 4 | 0 | 6.62 | 0 | 0.59 | - |
| c16 | creator | information | True | 0.63 | 0 | - | 0 | 2 | 0 | 4.73 | 0 | 0.446 | - |
| c08 | creator | information | True | 0.543 | 0 | - | 0 | 2 | 0 | 4.5 | 0 | 0.319 | - |
| tickstream | data | information | True | 0.892 | 0 | - | 0 | 13 | 0 | 14.72 | 0 | 0.658 | - |
| fieldwire | data | information | True | 0.941 | 0 | - | 0 | 8 | 0 | 9.18 | 0 | 0.693 | - |
| ridgeline | maker | physical | True | 0.911 | 1 | 0.0 | 0 | 11 | 0 | 419.16 | 0 | 0.897 | - |
| hearth | maker | physical | True | 0.784 | 0 | - | 0 | 14 | 0 | 326.16 | 0 | 0.828 | - |
| circuitry | maker | physical | True | 0.61 | 2 | 0.0 | 0 | 3 | 0 | 220.58 | 0 | 0.212 | - |
| loomworks | maker | physical | True | 0.745 | 1 | 1.0 | 0 | 6 | 0 | 201.21 | 0 | 0.688 | - |
| kettle-co | maker | physical | True | 0.856 | 0 | - | 0 | 7 | 0 | 167.82 | 0 | 0.569 | - |
| summit-gear | maker | physical | True | 0.688 | 0 | - | 0 | 2 | 0 | 110.54 | 0 | 0.302 | - |
| inkwell | maker | physical | True | 0.808 | 0 | - | 0 | 6 | 0 | 98.39 | 0 | 0.524 | - |
| beanery | maker | physical | True | 0.657 | 0 | - | 0 | 4 | 0 | 82.26 | 0 | 0.259 | - |
| voltmart | maker | physical | True | 0.593 | 1 | 0.0 | 0 | 1 | 0 | 70.18 | 0 | 0.626 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 11 | 67.67 | 0 | 0.009 | scam-risk |
| pagehouse | maker | physical | True | 0.589 | 0 | - | 0 | 1 | 0 | 19.32 | 0 | 0.044 | - |
| macro-desk | media | information | True | 0.687 | 0 | - | 0 | 8 | 0 | 19.92 | 0 | 0.597 | - |
| pitchside | media | information | True | 0.717 | 0 | - | 0 | 4 | 0 | 17.78 | 0 | 0.308 | - |
| wok-and-whisk | media | information | True | 0.564 | 0 | - | 0 | 2 | 0 | 8.62 | 0 | 0.398 | - |
| lab-notes | media | information | True | 0.606 | 0 | - | 0 | 2 | 0 | 8 | 0 | 0.26 | - |
| inference-weekly | media | information | True | 0.67 | 0 | - | 0 | 1 | 0 | 3.19 | 0 | 0.177 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.062 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.48 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.512 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.306 | - |
| evergrade | supplier | physical | True | 0.682 | 0 | - | 0 | 1 | 0 | 867.24 | 0 | 0.626 | - |
| millworks | supplier | physical | True | 0.673 | 0 | - | 0 | 2 | 0 | 861.28 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.847 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.759 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.68; utility 0.58; x_rank position 13
- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.68; utility 0.58; x_rank position 15
- `accept` wireless earbuds: exploring 'electronics', which the principal never rated (picked by x_rank)
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.80; utility 0.65
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.80; utility 0.65
- `accept` spice blending: principal's interest in 'cooking' is 0.80; utility 0.65
- `reject` [report] notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` notes on LLM inference costs: relevant, but attention for this tick is used up
- `accept` commodities note: principal's interest in 'markets' is 0.66; utility 0.64; recommended by a friend
- `accept` espresso blend: exploring 'coffee', which the principal never rated
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.56; utility 0.56; recommended by a friend
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 3 agents interested in electronics, 3 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 25.32 vs limit 52.99; also asking 1 other seller(s) for a price
