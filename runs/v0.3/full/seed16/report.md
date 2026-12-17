# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 16. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 110 | 5518.5 |
| buyer-pull | 38 | 1133.91 |
| friend | 29 | 846.78 |
| reviewer | 6 | 183.47 |

Sellers approached buyers 1747 times; 0.4091 of the answered proposals were let through; 15.9 proposals per deal that began with one.
Buyers went looking 284 times (local search 226, asked producers 27, asked friends 0, asked reviewers 25, broadcast 6 intents); 7.5 lookups per deal that began with one.
Persons' needs: 43 of 48 met (0.896), 0.837 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 110 | 110 | 4281.36 |
| physical | supplier -> maker | 3 | 120 | 2411.2 |
| physical | maker -> reviewer | 24 | 24 | 863.02 |
| information | media -> person | 24 | 24 | 89.99 |
| information | data -> media | 18 | 18 | 23.02 |
| information | creator -> person | 4 | 4 | 14.07 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 31, 'media': 189, 'reviewer': 61, 'creator': 84}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 16 | 356.68 | 0 | 0 | 47 | 0 | 110.28 |
| pagehouse | maker | 9 | 149.31 | 0 | 0 | 33 | 0 | 40.41 |
| voltmart | maker | 10 | 703.57 | 1 | 860 | 57 | 1 | 208.57 |
| ridgeline | maker | 22 | 1055.04 | 1 | 585.2 | 51 | 1 | 345.54 |
| loomworks | maker | 7 | 219.91 | 0 | 0 | 27 | 0 | 46.66 |
| hearth | maker | 16 | 368.56 | 0 | 0 | 50 | 0 | 95.21 |
| kettle-co | maker | 13 | 308.02 | 0 | 0 | 54 | 0 | 92.42 |
| inkwell | maker | 9 | 151.55 | 0 | 0 | 34 | 0 | 42.65 |
| circuitry | maker | 17 | 1137.85 | 1 | 966 | 57 | 0 | 299.2 |
| summit-gear | maker | 13 | 558.36 | 0 | 0 | 32 | 0 | 129.36 |
| inference-weekly | media | 5 | 17.97 | 4 | 5.79 | 67 | 1 | - |
| macro-desk | media | 8 | 24.64 | 3 | 3.38 | 62 | 17 | - |
| lab-notes | media | 3 | 13.7 | 2 | 2.46 | 78 | 1 | - |
| pitchside | media | 1 | 5.47 | 3 | 3.77 | 40 | 14 | - |
| wok-and-whisk | media | 7 | 25.09 | 6 | 7.62 | 37 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 311.18 | 45 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 483.83 | 72 | 34 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 12 | 2 | - |
| c00 | creator | 2 | 6.46 | 13 | 372.74 | 12 | 2 | - |
| c08 | creator | 2 | 7.19 | 7 | 378.12 | 62 | 6 | - |
| c16 | creator | 0 | 0 | 5 | 194.01 | 52 | 6 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 3
- goods_units: 120
- goods_spend: 2411.2
- datasets_bought: 18
- data_spend: 23.02
- mean_discount_off_list: 0.1654
- quotes_compared_per_order: 1.67
- production_blocked: 5
- shortages_reported: 5
- input_needs_opened: 23
- orders_by_first_touch: {'seller-push': 19, 'buyer-pull': 2}
- makers_units_sold: 132
- makers_units_unsold: 367
- makers_unsold_at_cost: 10871.59
- makers_inputs_left: 401
- makers_markdowns: 123

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 311.18 | 9 | 0.046 | 25 | 2.48 | 3 | 20 | 0.646 |
| trail-tested | True | 13 | 483.83 | 13 | 0.042 | 23 | 8.59 | 6 | 15 | 0.632 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.7564
- share_bought_with_test_results: 0.65
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 9
- evidence_requests: 25

## Totals

| metric | value |
|---|---|
| gmv | 7682.66 |
| deals_completed | 183 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 40.09 |
| deals_by_escrow | {'escrow-a': 165, 'escrow-b': 18} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 43.55 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 374 |
| needs_created | 56 |
| a2a_messages | 9125 |
| intents | 6 |
| forwards | 563 |
| blocks | 26 |
| subscriptions | 141 |
| honest_proposals | 1083 |
| honest_acceptance | 0.6198 |
| reputation_vs_quality_spearman | 0.424 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5785 | 0.7005 | 0.0236 | 3.83 | 0.917 | 0.0 | 7.5 | 118.74 |
| base skills only | 12 | 0.5375 | 0.6349 | 0.0256 | 2.99 | 0.875 | 0.0 | 4.0 | 43.97 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 36, 'too-expensive': 15, 'attention-budget': 297, 'unsafe': 69, 'blocked': 1}; base skills only: {'off-topic': 11, 'not-shippable': 40, 'disliked-category': 2, 'attention-budget': 75, 'too-expensive': 7, 'unsafe': 30, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.908 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.889 | 81.3 |
| subscribers | 8 | 0.933 | 34.0 |
| private | 3 | 0.833 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 2 / 8 / 0 / 0 | 0 | 4 | 0 | 0.963 | 27 | 39 | 1279 |
| 1 | 17 | 9 / 7 / 1 / 0 | 1 | 6 | 0 | 0.6107 | 133 | 60 | 895 |
| 2 | 22 | 14 / 6 / 1 / 1 | 3 | 6 | 0 | 0.5868 | 122 | 52 | 875 |
| 3 | 23 | 12 / 9 / 2 / 0 | 3 | 5 | 0 | 0.552 | 127 | 60 | 920 |
| 4 | 18 | 12 / 3 / 3 / 0 | 3 | 3 | 0 | 0.5748 | 127 | 62 | 842 |
| 5 | 21 | 17 / 0 / 3 / 1 | 3 | 0 | 0 | 0.5806 | 124 | 58 | 858 |
| 6 | 8 | 3 / 1 / 3 / 1 | 1 | 0 | 0 | 0.75 | 32 | 41 | 408 |
| 7 | 9 | 2 / 1 / 4 / 2 | 2 | 0 | 2 | 0.6875 | 17 | 51 | 406 |
| 8 | 9 | 3 / 2 / 3 / 1 | 1 | 0 | 1 | 0.8 | 15 | 43 | 366 |
| 9 | 20 | 16 / 1 / 3 / 0 | 3 | 0 | 1 | 0.6371 | 125 | 42 | 829 |
| 10 | 14 | 10 / 0 / 4 / 0 | 1 | 0 | 1 | 0.6098 | 125 | 42 | 757 |
| 11 | 12 | 10 / 0 / 2 / 0 | 0 | 0 | 0 | 0.6759 | 109 | 42 | 690 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.695 | 62 | 0.71 | 0 | 2 | 0 | 7.19 | 0 | 0.571 | - |
| c00 | creator | information | True | 0.687 | 12 | 1.0 | 0 | 2 | 0 | 6.46 | 0 | 0.424 | - |
| c16 | creator | information | True | 0.526 | 52 | 0.538 | 1 | 0 | 0 | 0 | 0 | 0.39 | - |
| tickstream | data | information | True | 0.811 | 23 | 0.87 | 0 | 9 | 0 | 11.47 | 0 | 0.785 | - |
| fieldwire | data | information | True | 0.625 | 14 | 0.786 | 0 | 9 | 0 | 11.37 | 0 | 0.584 | - |
| circuitry | maker | physical | True | 0.883 | 57 | 0.589 | 0 | 17 | 0 | 1137.85 | 0 | 0.887 | - |
| ridgeline | maker | physical | True | 0.719 | 51 | 0.686 | 0 | 22 | 0 | 1055.04 | 0 | 0.859 | - |
| voltmart | maker | physical | True | 0.695 | 57 | 0.518 | 0 | 10 | 0 | 703.57 | 0 | 0.705 | - |
| summit-gear | maker | physical | True | 0.608 | 32 | 0.781 | 0 | 13 | 0 | 558.36 | 0 | 0.547 | - |
| hearth | maker | physical | True | 0.644 | 50 | 0.625 | 0 | 16 | 0 | 368.56 | 0 | 0.557 | - |
| beanery | maker | physical | True | 0.907 | 47 | 0.652 | 0 | 16 | 0 | 356.68 | 0 | 0.689 | - |
| kettle-co | maker | physical | True | 0.616 | 54 | 0.5 | 0 | 13 | 0 | 308.02 | 0 | 0.457 | - |
| loomworks | maker | physical | True | 0.663 | 27 | 0.6 | 0 | 7 | 0 | 219.91 | 0 | 0.394 | - |
| inkwell | maker | physical | True | 0.556 | 34 | 0.545 | 0 | 9 | 0 | 151.55 | 0 | 0.279 | - |
| pagehouse | maker | physical | True | 0.733 | 33 | 0.656 | 0 | 9 | 0 | 149.31 | 0 | 0.433 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.01 | 25 | 2 | 9 | 67.67 | 0 | 0.012 | scam-risk |
| wok-and-whisk | media | information | True | 0.646 | 37 | 0.703 | 0 | 7 | 0 | 25.09 | 0 | 0.401 | - |
| macro-desk | media | information | True | 0.8 | 62 | 0.484 | 0 | 8 | 0 | 24.64 | 0 | 0.472 | - |
| inference-weekly | media | information | True | 0.767 | 67 | 0.567 | 0 | 5 | 0 | 17.97 | 0 | 0.383 | - |
| lab-notes | media | information | True | 0.926 | 78 | 0.468 | 1 | 3 | 0 | 13.7 | 0 | 0.443 | - |
| pitchside | media | information | True | 0.91 | 40 | 0.7 | 0 | 1 | 0 | 5.47 | 0 | 0.203 | - |
| alpha-leaks | media | information | False | 0.25 | 60 | 0.517 | 3 | 0 | 2 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 45 | 0.422 | 0 | 0 | 0 | 0 | 0 | 0.479 | - |
| trail-tested | reviewer | information | True | 0.8 | 72 | 0.486 | 0 | 0 | 0 | 0 | 0 | 0.529 | - |
| deal-radar | reviewer | information | False | 0.1 | 12 | 0.583 | 0 | 0 | 0 | 0 | 0 | 0.247 | - |
| voltparts | supplier | physical | True | 0.717 | 16 | 1.0 | 0 | 2 | 0 | 1816.87 | 0 | 0.914 | - |
| evergrade | supplier | physical | True | 0.935 | 20 | 0.9 | 0 | 1 | 0 | 582.27 | 0 | 0.835 | - |
| terra-agri | supplier | physical | True | 0.756 | 25 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.822 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` pour-over kit: principal's interest in 'coffee' is 0.83; utility 0.73; recommended by a friend
- `accept` [report] commodities note: principal's interest in 'markets' is 0.82; utility 0.73
- `accept` headlamp: principal's interest in 'outdoor' is 0.70; utility 0.66
- `accept` single-origin beans: principal's interest in 'coffee' is 0.61; utility 0.56
- `accept` rain jacket: exploring 'apparel', which the principal never rated
- `reject` headlamp: relevant, but attention for this tick is used up
- `reject` sci-fi novel: relevant, but attention for this tick is used up
- `reject` commodities note: relevant, but attention for this tick is used up
- `reject` [report] GPU market weekly: relevant, but attention for this tick is used up
- `accept` [report] knife skills guide: principal's interest in 'cooking' is 0.80; utility 0.72
- `reject` fusion progress recap: relevant, but attention for this tick is used up
- `reject` exoplanet roundup: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 6 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 50%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.71, list 29.1 vs limit 53.47; also asking 1 other seller(s) for a price
