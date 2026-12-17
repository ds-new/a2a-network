# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 107 | 6778.05 |
| buyer-pull | 52 | 1639.13 |
| friend | 14 | 382.93 |
| reviewer | 0 | 0 |

Sellers approached buyers 1515 times; 0.4533 of the answered proposals were let through; 14.2 proposals per deal that began with one.
Buyers went looking 262 times (local search 241, asked producers 14, asked friends 2, asked reviewers 0, broadcast 5 intents); 5.0 lookups per deal that began with one.
Persons' needs: 45 of 55 met (0.818), 0.867 of those in the round they came up. 14 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 96 | 96 | 4035.26 |
| physical | supplier -> maker | 7 | 280 | 3847.2 |
| physical | maker -> reviewer | 18 | 18 | 769.14 |
| information | media -> person | 24 | 24 | 98.35 |
| information | creator -> person | 11 | 11 | 31.77 |
| information | data -> media | 17 | 17 | 18.39 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 188, 'reviewer': 62, 'creator': 50}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 170.55 | 0 | 0 | 34 | 0 | 47.35 |
| pagehouse | maker | 5 | 76.61 | 0 | 0 | 6 | 0 | 16.11 |
| voltmart | maker | 15 | 1071.29 | 1 | 1162.4 | 48 | 0 | 328.79 |
| ridgeline | maker | 10 | 407.49 | 1 | 448 | 21 | 1 | 126.99 |
| loomworks | maker | 16 | 644.08 | 2 | 898.4 | 25 | 2 | 252.68 |
| hearth | maker | 13 | 322.85 | 1 | 373.6 | 49 | 0 | 95.7 |
| kettle-co | maker | 17 | 405.75 | 1 | 355.6 | 55 | 1 | 105.45 |
| inkwell | maker | 1 | 19.8 | 0 | 0 | 0 | 0 | 7.7 |
| circuitry | maker | 11 | 756.27 | 0 | 0 | 46 | 0 | 211.77 |
| summit-gear | maker | 16 | 822.38 | 1 | 609.2 | 63 | 1 | 294.38 |
| inference-weekly | media | 1 | 4.17 | 5 | 5.55 | 24 | 1 | - |
| macro-desk | media | 7 | 37.81 | 3 | 3.36 | 67 | 3 | - |
| lab-notes | media | 2 | 8.4 | 3 | 3.18 | 32 | 2 | - |
| pitchside | media | 2 | 10.99 | 3 | 3.18 | 36 | 1 | - |
| wok-and-whisk | media | 12 | 33.13 | 3 | 3.12 | 71 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 7 | 334.46 | 48 | 26 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 366.67 | 55 | 28 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 8 | 2 | - |
| c00 | creator | 1 | 1.9 | 3 | 154.44 | 20 | 7 | - |
| c08 | creator | 9 | 26.84 | 9 | 328.62 | 37 | 4 | - |
| c16 | creator | 1 | 2.21 | 11 | 354.26 | 17 | 5 | - |

## Supply chain (derived demand)

- input_orders: 24
- goods_lots: 7
- goods_units: 280
- goods_spend: 3847.2
- datasets_bought: 17
- data_spend: 18.39
- mean_discount_off_list: 0.1855
- quotes_compared_per_order: 1.71
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 24
- orders_by_first_touch: {'seller-push': 22, 'buyer-pull': 2}
- makers_units_sold: 112
- makers_units_unsold: 505
- makers_unsold_at_cost: 12217.79
- makers_inputs_left: 443
- makers_markdowns: 162

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 334.46 | 7 | 0.059 | 0 | 0 | 0 | 21 | 0.594 |
| trail-tested | True | 9 | 366.67 | 9 | 0.043 | 0 | 0 | 0 | 19 | 0.637 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.7559
- share_bought_with_test_results: 0.857
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 8800.11 |
| deals_completed | 173 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 46.38 |
| deals_by_escrow | {'escrow-a': 147, 'escrow-b': 26} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.36 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 424 |
| needs_created | 68 |
| a2a_messages | 8175 |
| intents | 5 |
| forwards | 393 |
| blocks | 20 |
| subscriptions | 111 |
| honest_proposals | 860 |
| honest_acceptance | 0.7357 |
| reputation_vs_quality_spearman | 0.453 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5392 | 0.6442 | 0.0404 | 3.61 | 0.889 | 0.0 | 6.58 | 79.34 |
| base skills only | 12 | 0.5017 | 0.5769 | 0.044 | 2.53 | 0.75 | 0.0 | 4.33 | 58.84 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 32, 'disliked-category': 1, 'unsafe': 196, 'attention-budget': 137, 'too-expensive': 14}; base skills only: {'off-topic': 20, 'not-shippable': 96, 'attention-budget': 36, 'too-expensive': 12, 'disliked-category': 2, 'unsafe': 21}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.881 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.812 | 68.0 |
| subscribers | 8 | 0.941 | 27.8 |
| private | 3 | 0.5 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 2 / 5 / 0 / 0 | 0 | 4 | 0 | 0.8889 | 18 | 30 | 1214 |
| 1 | 24 | 12 / 12 / 0 / 0 | 3 | 6 | 0 | 0.7196 | 107 | 60 | 893 |
| 2 | 20 | 9 / 10 / 1 / 0 | 1 | 6 | 0 | 0.7157 | 104 | 61 | 818 |
| 3 | 13 | 11 / 2 / 0 / 0 | 2 | 2 | 0 | 0.6667 | 109 | 61 | 711 |
| 4 | 10 | 9 / 1 / 0 / 0 | 1 | 0 | 0 | 0.73 | 100 | 60 | 644 |
| 5 | 33 | 25 / 6 / 2 / 0 | 4 | 0 | 0 | 0.734 | 94 | 49 | 925 |
| 6 | 7 | 2 / 2 / 3 / 0 | 0 | 0 | 0 | 0.7222 | 18 | 58 | 366 |
| 7 | 9 | 5 / 4 / 0 / 0 | 4 | 0 | 0 | 0.625 | 16 | 42 | 373 |
| 8 | 7 | 1 / 5 / 1 / 0 | 1 | 0 | 0 | 0.7857 | 14 | 44 | 329 |
| 9 | 18 | 14 / 1 / 3 / 0 | 4 | 0 | 0 | 0.7766 | 94 | 42 | 659 |
| 10 | 15 | 11 / 2 / 2 / 0 | 3 | 0 | 0 | 0.7979 | 95 | 42 | 662 |
| 11 | 10 | 6 / 2 / 2 / 0 | 1 | 0 | 0 | 0.7447 | 91 | 42 | 581 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.657 | 37 | 0.649 | 0 | 9 | 0 | 26.84 | 0 | 0.548 | - |
| c16 | creator | information | True | 0.793 | 17 | 0.647 | 0 | 1 | 0 | 2.21 | 0 | 0.401 | - |
| c00 | creator | information | True | 0.755 | 20 | 0.75 | 0 | 1 | 0 | 1.9 | 0 | 0.319 | - |
| tickstream | data | information | True | 0.641 | 19 | 0.895 | 0 | 10 | 0 | 10.91 | 0 | 0.631 | - |
| fieldwire | data | information | True | 0.796 | 16 | 0.938 | 0 | 7 | 0 | 7.31 | 0 | 0.694 | - |
| voltmart | maker | physical | True | 0.861 | 48 | 0.812 | 0 | 15 | 0 | 1071.29 | 0 | 0.8 | - |
| summit-gear | maker | physical | True | 0.629 | 63 | 0.839 | 0 | 16 | 0 | 822.38 | 0 | 0.542 | - |
| circuitry | maker | physical | True | 0.942 | 46 | 0.739 | 0 | 11 | 0 | 756.27 | 0 | 0.602 | - |
| loomworks | maker | physical | True | 0.949 | 25 | 0.96 | 0 | 16 | 0 | 644.08 | 0 | 0.807 | - |
| ridgeline | maker | physical | True | 0.806 | 21 | 0.762 | 0 | 10 | 0 | 407.49 | 0 | 0.798 | - |
| kettle-co | maker | physical | True | 0.593 | 55 | 0.75 | 0 | 17 | 0 | 405.75 | 1 | 0.586 | - |
| hearth | maker | physical | True | 0.853 | 49 | 0.694 | 1 | 13 | 0 | 322.85 | 1 | 0.734 | - |
| beanery | maker | physical | True | 0.812 | 34 | 0.559 | 0 | 8 | 0 | 170.55 | 1 | 0.393 | - |
| pagehouse | maker | physical | True | 0.574 | 6 | 0.833 | 0 | 5 | 0 | 76.61 | 0 | 0.373 | - |
| brandz-outlet | maker | physical | False | 0.05 | 591 | 0.031 | 26 | 2 | 11 | 67.67 | 0 | 0.008 | scam-risk |
| inkwell | maker | physical | True | 0.635 | 0 | - | 0 | 1 | 0 | 19.8 | 0 | 0.073 | - |
| macro-desk | media | information | True | 0.807 | 67 | 0.567 | 0 | 7 | 0 | 37.81 | 0 | 0.507 | - |
| wok-and-whisk | media | information | True | 0.567 | 71 | 0.803 | 0 | 12 | 0 | 33.13 | 0 | 0.489 | - |
| pitchside | media | information | True | 0.949 | 36 | 0.583 | 0 | 2 | 0 | 10.99 | 0 | 0.226 | - |
| lab-notes | media | information | True | 0.55 | 32 | 0.75 | 0 | 2 | 0 | 8.4 | 0 | 0.267 | - |
| inference-weekly | media | information | True | 0.944 | 24 | 0.739 | 0 | 1 | 0 | 4.17 | 0 | 0.139 | - |
| alpha-leaks | media | information | False | 0.25 | 56 | 0.574 | 1 | 0 | 1 | 0 | 0 | 0.001 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 48 | 0.521 | 0 | 0 | 0 | 0 | 0 | 0.506 | - |
| trail-tested | reviewer | information | True | 0.8 | 55 | 0.618 | 0 | 0 | 0 | 0 | 0 | 0.474 | - |
| deal-radar | reviewer | information | False | 0.1 | 8 | 0.375 | 0 | 0 | 0 | 0 | 0 | 0.243 | - |
| millworks | supplier | physical | True | 0.779 | 16 | 1.0 | 0 | 4 | 0 | 1945.82 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.633 | 16 | 1.0 | 0 | 1 | 0 | 1156.59 | 0 | 0.422 | - |
| terra-agri | supplier | physical | True | 0.763 | 20 | 1.0 | 0 | 2 | 0 | 725.55 | 0 | 0.629 | - |
| evergrade | supplier | physical | True | 0.615 | 19 | 0.895 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `buy` usb-c hub: best match for need 'need portable ssd (electronics)': fit 0.72, trust 0.86, list 105.05 vs limit 107.11
- `accept` rates outlook: principal's interest in 'markets' is 0.70; utility 0.66; recommended by a friend
- `accept` usb-c hub: principal's interest in 'electronics' is 0.69; utility 0.62; recommended by a friend
- `accept` FX weekly: principal's interest in 'markets' is 0.76; utility 0.73; recommended by a friend
- `accept` [report] commodities note: principal's interest in 'markets' is 0.76; utility 0.73; recommended by a friend
- `accept` cast iron pan: exploring 'home', which the principal never rated
- `accept` espresso blend: principal's interest in 'coffee' is 0.43; utility 0.38; x_rank position 2
- `accept` rain jacket: exploring 'apparel', which the principal never rated (picked by x_rank)
- `reject` cold brew concentrate: relevant, but attention for this tick is used up
- `accept` spice blending: principal's interest in 'cooking' is 0.84; utility 0.80
- `accept` knife skills guide: principal's interest in 'cooking' is 0.83; utility 0.84; recommended by a friend
- `accept` [report] transfer rumours: principal's interest in 'sports' is 0.70; utility 0.63; recommended by a friend
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 6 agents interested in electronics, 4 not reached yet, 0 open intents, acceptance so far 72%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.68, list 35.77 vs limit 76.79
