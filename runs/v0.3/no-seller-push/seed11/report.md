# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 68 | 2372.62 |
| friend | 4 | 61.67 |
| reviewer | 16 | 839.64 |

Sellers approached buyers 10 times; 0.04 of the answered proposals were let through; 10.0 proposals per deal that began with one.
Buyers went looking 314 times (local search 253, asked producers 22, asked friends 1, asked reviewers 33, broadcast 5 intents); 4.6 lookups per deal that began with one.
Persons' needs: 47 of 61 met (0.77), 0.83 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 36 | 36 | 1598.78 |
| physical | supplier -> maker | 3 | 120 | 856.8 |
| physical | maker -> reviewer | 18 | 18 | 767.38 |
| information | data -> media | 21 | 21 | 22.86 |
| information | media -> person | 7 | 7 | 21.29 |
| information | creator -> person | 3 | 3 | 6.82 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 91.98 | 0 | 0 | 0 | 0 | 30.38 |
| pagehouse | maker | 3 | 47.85 | 1 | 212.8 | 0 | 1 | 11.55 |
| voltmart | maker | 5 | 320.24 | 0 | 0 | 2 | 0 | 72.74 |
| ridgeline | maker | 6 | 240.78 | 0 | 0 | 1 | 0 | 75.78 |
| loomworks | maker | 4 | 162.89 | 1 | 429.6 | 1 | 1 | 63.89 |
| hearth | maker | 8 | 169.02 | 0 | 0 | 0 | 0 | 41.97 |
| kettle-co | maker | 2 | 48.81 | 0 | 0 | 0 | 0 | 14.16 |
| inkwell | maker | 1 | 19.8 | 1 | 214.4 | 0 | 1 | 7.7 |
| circuitry | maker | 10 | 698.37 | 0 | 0 | 2 | 0 | 203.37 |
| summit-gear | maker | 9 | 460.23 | 0 | 0 | 0 | 0 | 163.23 |
| inference-weekly | media | 0 | 0 | 5 | 5.25 | 0 | 7 | - |
| macro-desk | media | 1 | 5.16 | 4 | 4.38 | 0 | 4 | - |
| lab-notes | media | 2 | 5.51 | 5 | 5.37 | 0 | 5 | - |
| pitchside | media | 0 | 0 | 4 | 4.47 | 0 | 4 | - |
| wok-and-whisk | media | 4 | 9.7 | 3 | 3.39 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 7 | 333.97 | 0 | 29 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 365.4 | 0 | 29 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 2 | 3.81 | 0 | 0 | 0 | 14 | - |
| c08 | creator | 1 | 2.97 | 2 | 147.32 | 0 | 4 | - |
| c16 | creator | 0 | 0 | 5 | 248.68 | 0 | 5 | - |

## Supply chain (derived demand)

- input_orders: 24
- goods_lots: 3
- goods_units: 120
- goods_spend: 856.8
- datasets_bought: 21
- data_spend: 22.86
- mean_discount_off_list: 0.1539
- quotes_compared_per_order: 2.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 24
- orders_by_first_touch: {'buyer-pull': 24}
- makers_units_sold: 52
- makers_units_unsold: 484
- makers_unsold_at_cost: 11281.4
- makers_inputs_left: 364
- makers_markdowns: 180

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 333.97 | 7 | 0.059 | 31 | 9.0 | 7 | 21 | 0.617 |
| trail-tested | True | 9 | 365.4 | 9 | 0.048 | 31 | 14.96 | 9 | 19 | 0.526 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.8206
- share_bought_with_test_results: 0.833
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 15
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 3273.93 |
| deals_completed | 88 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 17.59 |
| deals_by_escrow | {'escrow-a': 77, 'escrow-b': 11} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 26.38 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 427 |
| needs_created | 71 |
| a2a_messages | 3995 |
| intents | 5 |
| forwards | 167 |
| blocks | 0 |
| subscriptions | 44 |
| honest_proposals | 6 |
| honest_acceptance | 0.0588 |
| reputation_vs_quality_spearman | 0.418 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5059 | 0.6604 | 0.0126 | 1.1 | 0.767 | 0.0 | 1.75 | 26.33 |
| base skills only | 12 | 0.4773 | 0.6341 | 0.0122 | 1.14 | 0.774 | 0.0 | 2.08 | 37.09 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 169, 'too-expensive': 5, 'attention-budget': 17, 'off-topic': 19}; base skills only: {'not-shippable': 57, 'unsafe': 4, 'too-expensive': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.884 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.805 | 0.0 |
| subscribers | 8 | 0.786 | 0.0 |
| private | 3 | 0.5 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 4 | 0 | - | 0 | 0 | 1067 |
| 1 | 14 | 0 / 14 / 0 / 0 | 1 | 6 | 0 | - | 0 | 0 | 415 |
| 2 | 16 | 0 / 14 / 0 / 2 | 3 | 6 | 0 | - | 0 | 0 | 415 |
| 3 | 7 | 0 / 3 / 1 / 3 | 0 | 2 | 0 | 1.0 | 1 | 2 | 268 |
| 4 | 4 | 0 / 4 / 0 / 0 | 2 | 0 | 0 | 0.0 | 2 | 1 | 216 |
| 5 | 11 | 0 / 7 / 0 / 4 | 2 | 0 | 0 | 0.0 | 2 | 0 | 318 |
| 6 | 7 | 0 / 3 / 2 / 2 | 2 | 0 | 0 | 0.0 | 1 | 1 | 239 |
| 7 | 3 | 0 / 3 / 0 / 0 | 2 | 0 | 0 | - | 0 | 0 | 160 |
| 8 | 4 | 0 / 3 / 1 / 0 | 1 | 0 | 0 | - | 0 | 0 | 182 |
| 9 | 3 | 0 / 1 / 0 / 2 | 1 | 0 | 0 | 0.0 | 0 | 0 | 215 |
| 10 | 6 | 0 / 5 / 0 / 1 | 5 | 0 | 0 | - | 0 | 0 | 231 |
| 11 | 8 | 0 / 6 / 0 / 2 | 5 | 0 | 1 | - | 0 | 0 | 269 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.755 | 0 | - | 0 | 2 | 0 | 3.81 | 0 | 0.343 | - |
| c08 | creator | information | True | 0.657 | 0 | - | 0 | 1 | 0 | 2.97 | 0 | 0.538 | - |
| c16 | creator | information | True | 0.793 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.549 | - |
| fieldwire | data | information | True | 0.796 | 0 | - | 0 | 11 | 0 | 11.92 | 0 | 1.0 | - |
| tickstream | data | information | True | 0.641 | 0 | - | 0 | 10 | 0 | 10.73 | 0 | 0.62 | - |
| circuitry | maker | physical | True | 0.942 | 2 | 0.0 | 0 | 10 | 0 | 698.37 | 0 | 0.937 | - |
| summit-gear | maker | physical | True | 0.629 | 0 | - | 0 | 9 | 0 | 460.23 | 0 | 0.768 | - |
| voltmart | maker | physical | True | 0.861 | 2 | 0.0 | 0 | 5 | 0 | 320.24 | 0 | 0.503 | - |
| ridgeline | maker | physical | True | 0.806 | 1 | 0.0 | 0 | 6 | 0 | 240.78 | 0 | 0.784 | - |
| hearth | maker | physical | True | 0.853 | 0 | 0.0 | 0 | 8 | 0 | 169.02 | 1 | 0.737 | - |
| loomworks | maker | physical | True | 0.949 | 1 | 1.0 | 0 | 4 | 0 | 162.89 | 0 | 0.847 | - |
| beanery | maker | physical | True | 0.812 | 0 | 0.0 | 0 | 4 | 0 | 91.98 | 1 | 0.467 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 8 | 67.67 | 0 | 0.019 | scam-risk |
| kettle-co | maker | physical | True | 0.593 | 0 | 0.0 | 0 | 2 | 0 | 48.81 | 1 | 0.158 | - |
| pagehouse | maker | physical | True | 0.574 | 0 | 0.0 | 0 | 3 | 0 | 47.85 | 4 | 0.515 | - |
| inkwell | maker | physical | True | 0.635 | 0 | 0.0 | 0 | 1 | 0 | 19.8 | 4 | 0.389 | - |
| wok-and-whisk | media | information | True | 0.567 | 0 | - | 0 | 4 | 0 | 9.7 | 0 | 0.734 | - |
| lab-notes | media | information | True | 0.55 | 0 | - | 0 | 2 | 0 | 5.51 | 0 | 0.423 | - |
| macro-desk | media | information | True | 0.807 | 0 | - | 0 | 1 | 0 | 5.16 | 0 | 0.595 | - |
| inference-weekly | media | information | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.133 | - |
| pitchside | media | information | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.485 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.002 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.591 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.637 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.398 | - |
| evergrade | supplier | physical | True | 0.615 | 0 | - | 0 | 1 | 0 | 427.45 | 0 | 0.831 | - |
| millworks | supplier | physical | True | 0.779 | 0 | - | 0 | 2 | 0 | 425.07 | 0 | 0.604 | - |
| terra-agri | supplier | physical | True | 0.763 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.633 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` sci-fi novel: flagged by a subscribed labeler / safety rules
- `reject` history of computing: flagged by a subscribed labeler / safety rules
- `accept` cast iron pan: exploring 'home', which the principal never rated (picked by x_rank)
- `reject` linen sheets: does not ship to the principal
- `reject` cast iron pan: does not ship to the principal
- `reject` cast iron pan: does not ship to the principal
- `accept` spice blending: principal's interest in 'cooking' is 0.90; utility 0.85; recommended by a friend
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.90; utility 0.85; recommended by a friend
- `accept` pour-over kit: principal's interest in 'coffee' is 0.80; utility 0.72; recommended by a friend
- `accept` [report] knife skills guide: principal's interest in 'cooking' is 0.82; utility 0.76
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.82; utility 0.76
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.82; utility 0.76
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.50, list 6.32 vs limit 13.59; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
