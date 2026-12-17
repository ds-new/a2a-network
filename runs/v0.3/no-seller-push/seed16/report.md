# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 16. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 76 | 3116.87 |
| friend | 13 | 137.13 |
| reviewer | 26 | 873.46 |

Sellers approached buyers 10 times; 0.2 of the answered proposals were let through; 10.0 proposals per deal that began with one.
Buyers went looking 310 times (local search 251, asked producers 17, asked friends 0, asked reviewers 38, broadcast 4 intents); 4.1 lookups per deal that began with one.
Persons' needs: 65 of 73 met (0.89), 0.877 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 2 | 80 | 1713.6 |
| physical | maker -> person | 43 | 43 | 1434.55 |
| physical | maker -> reviewer | 24 | 24 | 856.55 |
| information | creator -> person | 17 | 17 | 53.27 |
| information | media -> person | 10 | 10 | 46.21 |
| information | data -> media | 19 | 19 | 23.28 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 2, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 110.17 | 0 | 0 | 0 | 0 | 33.17 |
| pagehouse | maker | 6 | 100.18 | 0 | 0 | 0 | 0 | 27.58 |
| voltmart | maker | 1 | 76.77 | 1 | 851.6 | 1 | 1 | 27.27 |
| ridgeline | maker | 8 | 341.74 | 0 | 0 | 2 | 0 | 118.99 |
| loomworks | maker | 10 | 321.18 | 0 | 0 | 2 | 0 | 73.68 |
| hearth | maker | 8 | 188.48 | 0 | 0 | 0 | 0 | 49.88 |
| kettle-co | maker | 11 | 255.96 | 0 | 0 | 0 | 0 | 78.86 |
| inkwell | maker | 1 | 17.46 | 0 | 0 | 0 | 0 | 5.36 |
| circuitry | maker | 6 | 371.87 | 1 | 862 | 1 | 1 | 80.32 |
| summit-gear | maker | 9 | 391.47 | 0 | 0 | 0 | 0 | 94.47 |
| inference-weekly | media | 1 | 3.23 | 4 | 5.36 | 0 | 4 | - |
| macro-desk | media | 2 | 6.16 | 4 | 4.41 | 0 | 4 | - |
| lab-notes | media | 5 | 23.94 | 4 | 4.61 | 0 | 4 | - |
| pitchside | media | 1 | 5.15 | 4 | 5.01 | 0 | 5 | - |
| wok-and-whisk | media | 1 | 4.89 | 3 | 3.89 | 0 | 6 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 307.26 | 0 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 481.28 | 0 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 2 | 6.16 | 2 | 43.68 | 0 | 5 | - |
| c08 | creator | 14 | 42.75 | 4 | 85.19 | 0 | 10 | - |
| c16 | creator | 1 | 2.06 | 2 | 6.09 | 0 | 2 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 2
- goods_units: 80
- goods_spend: 1713.6
- datasets_bought: 19
- data_spend: 23.28
- mean_discount_off_list: 0.1394
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 21
- orders_by_first_touch: {'buyer-pull': 21}
- makers_units_sold: 65
- makers_units_unsold: 388
- makers_unsold_at_cost: 11089.55
- makers_inputs_left: 407
- makers_markdowns: 144

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 307.26 | 9 | 0.046 | 38 | 13.03 | 15 | 20 | 0.597 |
| trail-tested | True | 13 | 481.28 | 13 | 0.042 | 35 | 21.13 | 13 | 15 | 0.566 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.7637
- share_bought_with_test_results: 0.879
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 24
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 4127.46 |
| deals_completed | 115 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 21.23 |
| deals_by_escrow | {'escrow-a': 105, 'escrow-b': 10} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 40.82 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 391 |
| needs_created | 85 |
| a2a_messages | 4600 |
| intents | 4 |
| forwards | 259 |
| blocks | 3 |
| subscriptions | 60 |
| honest_proposals | 6 |
| honest_acceptance | 0.375 |
| reputation_vs_quality_spearman | 0.465 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5452 | 0.6618 | 0.0147 | 1.42 | 0.906 | 0.0 | 2.58 | 36.6 |
| base skills only | 12 | 0.5369 | 0.6533 | 0.0222 | 1.56 | 0.878 | 0.0 | 3.25 | 32.26 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 10, 'attention-budget': 60, 'too-expensive': 3}; base skills only: {'not-shippable': 72, 'blocked': 2, 'unsafe': 6, 'too-expensive': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.883 after learning vs 0.908 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.865 | 0.0 |
| subscribers | 8 | 0.88 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 0 / 7 / 0 / 0 | 0 | 4 | 0 | - | 0 | 0 | 1096 |
| 1 | 7 | 0 / 7 / 0 / 0 | 0 | 6 | 0 | - | 0 | 0 | 323 |
| 2 | 10 | 0 / 9 / 0 / 1 | 3 | 6 | 0 | 0.0 | 1 | 0 | 319 |
| 3 | 14 | 0 / 8 / 0 / 6 | 1 | 5 | 0 | 0.5 | 2 | 1 | 398 |
| 4 | 10 | 0 / 8 / 0 / 2 | 3 | 3 | 0 | 0.5 | 1 | 1 | 301 |
| 5 | 10 | 0 / 7 / 0 / 3 | 2 | 0 | 0 | - | 0 | 0 | 323 |
| 6 | 12 | 0 / 5 / 3 / 4 | 2 | 0 | 0 | - | 0 | 2 | 355 |
| 7 | 11 | 0 / 4 / 3 / 4 | 1 | 0 | 0 | 0.0 | 2 | 0 | 325 |
| 8 | 8 | 0 / 4 / 2 / 2 | 4 | 0 | 0 | - | 0 | 0 | 279 |
| 9 | 10 | 0 / 7 / 2 / 1 | 3 | 0 | 0 | - | 0 | 0 | 297 |
| 10 | 6 | 0 / 2 / 2 / 2 | 0 | 0 | 0 | - | 0 | 0 | 278 |
| 11 | 10 | 0 / 8 / 1 / 1 | 2 | 0 | 0 | 1.0 | 0 | 0 | 306 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.695 | 0 | - | 0 | 14 | 0 | 42.75 | 0 | 0.725 | - |
| c00 | creator | information | True | 0.687 | 0 | - | 0 | 2 | 0 | 6.16 | 0 | 0.512 | - |
| c16 | creator | information | True | 0.526 | 0 | - | 0 | 1 | 0 | 2.06 | 0 | 0.3 | - |
| tickstream | data | information | True | 0.811 | 0 | 1.0 | 0 | 13 | 0 | 15.49 | 0 | 0.988 | - |
| fieldwire | data | information | True | 0.625 | 0 | 1.0 | 0 | 6 | 0 | 7.6 | 0 | 0.59 | - |
| summit-gear | maker | physical | True | 0.608 | 0 | - | 0 | 9 | 0 | 391.47 | 0 | 0.767 | - |
| circuitry | maker | physical | True | 0.883 | 1 | 0.0 | 0 | 6 | 0 | 371.87 | 0 | 0.847 | - |
| ridgeline | maker | physical | True | 0.719 | 2 | 0.5 | 0 | 8 | 0 | 341.74 | 0 | 0.586 | - |
| loomworks | maker | physical | True | 0.663 | 2 | 0.0 | 0 | 10 | 0 | 321.18 | 0 | 0.627 | - |
| kettle-co | maker | physical | True | 0.616 | 0 | - | 0 | 11 | 0 | 255.96 | 0 | 0.645 | - |
| hearth | maker | physical | True | 0.644 | 0 | - | 0 | 8 | 0 | 188.48 | 0 | 0.61 | - |
| beanery | maker | physical | True | 0.907 | 0 | - | 0 | 5 | 0 | 110.17 | 0 | 0.586 | - |
| pagehouse | maker | physical | True | 0.733 | 0 | - | 0 | 6 | 0 | 100.18 | 0 | 0.642 | - |
| voltmart | maker | physical | True | 0.695 | 1 | 0.0 | 0 | 1 | 0 | 76.77 | 0 | 0.662 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 11 | 67.67 | 0 | 0.011 | scam-risk |
| inkwell | maker | physical | True | 0.556 | 0 | - | 0 | 1 | 0 | 17.46 | 0 | 0.045 | - |
| lab-notes | media | information | True | 0.926 | 0 | - | 0 | 5 | 0 | 23.94 | 0 | 0.675 | - |
| macro-desk | media | information | True | 0.8 | 0 | - | 0 | 2 | 0 | 6.16 | 0 | 0.708 | - |
| pitchside | media | information | True | 0.91 | 0 | - | 0 | 1 | 0 | 5.15 | 0 | 0.373 | - |
| wok-and-whisk | media | information | True | 0.646 | 0 | - | 0 | 1 | 0 | 4.89 | 0 | 0.335 | - |
| inference-weekly | media | information | True | 0.767 | 0 | - | 0 | 1 | 0 | 3.23 | 0 | 0.324 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.086 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.534 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.598 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.343 | - |
| voltparts | supplier | physical | True | 0.717 | 0 | - | 0 | 2 | 0 | 1705.03 | 0 | 0.99 | - |
| terra-agri | supplier | physical | True | 0.756 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.822 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.935 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` spice blending: principal's interest in 'cooking' is 0.80; utility 0.65
- `accept` [report] weeknight noodle recipes: principal's interest in 'cooking' is 0.80; utility 0.59
- `accept` earnings preview: principal's interest in 'markets' is 0.74; utility 0.69; recommended by a friend
- `reject` mechanical keyboard: does not ship to the principal
- `accept` [report] training science: principal's interest in 'sports' is 0.78; utility 0.72; recommended by a friend
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.70; utility 0.67
- `reject` [report] FX weekly: relevant, but attention for this tick is used up
- `accept` transfer rumours: free and matches need 'need a good read on transfer rumours (sports)' (fit 1.00)
- `reject` [report] match analysis: does not match what the principal likes
- `accept` transfer rumours: exploring 'sports', which the principal never rated
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.92; utility 0.84; recommended by a friend
- `buy` [report] exoplanet roundup: best match for need 'need a good read on exoplanet roundup (science)': fit 0.99, trust 0.88, list 3.19 vs limit 6.53
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 9 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 24.89 vs limit 60.07; also asking 1 other seller(s) for a price
