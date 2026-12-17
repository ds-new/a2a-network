# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 96 | 4711.32 |
| buyer-pull | 51 | 1310.86 |
| friend | 16 | 245.79 |
| reviewer | 6 | 257.68 |

Sellers approached buyers 1504 times; 0.4301 of the answered proposals were let through; 15.7 proposals per deal that began with one.
Buyers went looking 315 times (local search 246, asked producers 23, asked friends 3, asked reviewers 37, broadcast 6 intents); 6.2 lookups per deal that began with one.
Persons' needs: 47 of 63 met (0.746), 0.894 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 88 | 88 | 3595.96 |
| physical | supplier -> maker | 4 | 160 | 1998.0 |
| physical | maker -> reviewer | 18 | 18 | 769.74 |
| information | media -> person | 26 | 26 | 96.16 |
| information | creator -> person | 18 | 18 | 49.54 |
| information | data -> media | 15 | 15 | 16.25 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 159, 'reviewer': 65, 'creator': 41}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 13 | 295.43 | 1 | 277.2 | 40 | 1 | 95.23 |
| pagehouse | maker | 2 | 31.31 | 0 | 0 | 0 | 0 | 7.11 |
| voltmart | maker | 15 | 1052.41 | 1 | 918 | 42 | 1 | 309.91 |
| ridgeline | maker | 7 | 307.21 | 0 | 0 | 23 | 0 | 92.71 |
| loomworks | maker | 17 | 672.2 | 1 | 448 | 27 | 1 | 265.25 |
| hearth | maker | 15 | 336.55 | 1 | 354.8 | 45 | 1 | 86.3 |
| kettle-co | maker | 8 | 199.55 | 0 | 0 | 49 | 0 | 64.8 |
| inkwell | maker | 4 | 66.11 | 0 | 0 | 0 | 0 | 17.71 |
| circuitry | maker | 9 | 631.73 | 0 | 0 | 48 | 0 | 186.23 |
| summit-gear | maker | 14 | 666.0 | 0 | 0 | 61 | 0 | 204.0 |
| inference-weekly | media | 4 | 16.96 | 5 | 5.55 | 24 | 1 | - |
| macro-desk | media | 5 | 27.23 | 3 | 3.36 | 71 | 3 | - |
| lab-notes | media | 0 | 0 | 2 | 2.1 | 32 | 1 | - |
| pitchside | media | 0 | 0 | 2 | 2.12 | 37 | 1 | - |
| wok-and-whisk | media | 17 | 47.54 | 3 | 3.12 | 71 | 13 | - |
| bench-lab | reviewer | 0 | 0 | 7 | 334.91 | 51 | 27 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 366.82 | 53 | 29 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 8 | 2 | - |
| c00 | creator | 4 | 7.41 | 4 | 136.43 | 17 | 10 | - |
| c08 | creator | 13 | 38.79 | 7 | 342.44 | 34 | 10 | - |
| c16 | creator | 1 | 2.21 | 11 | 382.52 | 17 | 12 | - |

## Supply chain (derived demand)

- input_orders: 19
- goods_lots: 4
- goods_units: 160
- goods_spend: 1998.0
- datasets_bought: 15
- data_spend: 16.25
- mean_discount_off_list: 0.1852
- quotes_compared_per_order: 1.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 20
- orders_by_first_touch: {'seller-push': 17, 'buyer-pull': 2}
- makers_units_sold: 104
- makers_units_unsold: 451
- makers_unsold_at_cost: 10999.94
- makers_inputs_left: 385
- makers_markdowns: 159

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 334.91 | 7 | 0.059 | 36 | 2.65 | 2 | 21 | 0.618 |
| trail-tested | True | 9 | 366.82 | 9 | 0.043 | 36 | 5.53 | 4 | 19 | 0.613 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.78
- share_bought_with_test_results: 0.815
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 6
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6525.65 |
| deals_completed | 169 |
| deals_refunded | 15 |
| platform_fee | 0.0 |
| escrow_fees | 34.79 |
| deals_by_escrow | {'escrow-a': 140, 'escrow-b': 29} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 20.44 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 415 |
| needs_created | 76 |
| a2a_messages | 8218 |
| intents | 6 |
| forwards | 477 |
| blocks | 24 |
| subscriptions | 114 |
| honest_proposals | 849 |
| honest_acceptance | 0.698 |
| reputation_vs_quality_spearman | 0.574 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5423 | 0.6784 | 0.039 | 3.56 | 0.763 | 0.0 | 7.0 | 90.97 |
| base skills only | 12 | 0.5186 | 0.6148 | 0.0492 | 2.54 | 0.72 | 0.0 | 4.0 | 45.41 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 23, 'disliked-category': 1, 'unsafe': 221, 'attention-budget': 155, 'too-expensive': 7, 'blocked': 2}; base skills only: {'off-topic': 15, 'not-shippable': 76, 'attention-budget': 31, 'too-expensive': 8, 'disliked-category': 2, 'unsafe': 28}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.867 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.744 | 67.2 |
| subscribers | 8 | 0.867 | 27.5 |
| private | 3 | 0.4 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 2 / 5 / 0 / 0 | 0 | 4 | 0 | 0.8889 | 18 | 30 | 1212 |
| 1 | 22 | 10 / 12 / 0 / 0 | 3 | 6 | 0 | 0.7103 | 107 | 60 | 868 |
| 2 | 24 | 15 / 7 / 2 / 0 | 1 | 6 | 0 | 0.7212 | 104 | 61 | 841 |
| 3 | 11 | 9 / 2 / 0 / 0 | 2 | 2 | 0 | 0.7075 | 106 | 61 | 709 |
| 4 | 12 | 9 / 1 / 1 / 1 | 1 | 0 | 0 | 0.69 | 100 | 60 | 642 |
| 5 | 16 | 12 / 2 / 1 / 1 | 4 | 0 | 0 | 0.7778 | 90 | 57 | 691 |
| 6 | 7 | 2 / 4 / 1 / 0 | 1 | 0 | 0 | 0.6 | 15 | 41 | 357 |
| 7 | 7 | 2 / 4 / 0 / 1 | 1 | 0 | 0 | 0.6429 | 14 | 42 | 331 |
| 8 | 11 | 3 / 5 / 2 / 1 | 2 | 0 | 1 | 0.7333 | 16 | 53 | 438 |
| 9 | 21 | 16 / 1 / 4 / 0 | 2 | 0 | 0 | 0.6667 | 94 | 42 | 737 |
| 10 | 15 | 6 / 4 / 3 / 2 | 1 | 0 | 0 | 0.6526 | 94 | 42 | 680 |
| 11 | 16 | 10 / 4 / 2 / 0 | 1 | 0 | 0 | 0.6374 | 91 | 42 | 712 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.657 | 34 | 0.529 | 0 | 13 | 0 | 38.79 | 0 | 0.641 | - |
| c00 | creator | information | True | 0.755 | 17 | 0.647 | 0 | 4 | 0 | 7.41 | 0 | 0.414 | - |
| c16 | creator | information | True | 0.793 | 17 | 0.706 | 0 | 1 | 0 | 2.21 | 0 | 0.523 | - |
| tickstream | data | information | True | 0.641 | 19 | 0.895 | 0 | 9 | 0 | 9.84 | 0 | 0.739 | - |
| fieldwire | data | information | True | 0.796 | 17 | 0.938 | 0 | 6 | 0 | 6.26 | 0 | 0.761 | - |
| voltmart | maker | physical | True | 0.861 | 42 | 0.81 | 0 | 15 | 0 | 1052.41 | 0 | 0.993 | - |
| loomworks | maker | physical | True | 0.949 | 27 | 0.963 | 0 | 17 | 0 | 672.2 | 0 | 0.884 | - |
| summit-gear | maker | physical | True | 0.629 | 61 | 0.836 | 0 | 14 | 0 | 666.0 | 0 | 0.615 | - |
| circuitry | maker | physical | True | 0.942 | 48 | 0.688 | 1 | 9 | 0 | 631.73 | 0 | 0.71 | - |
| hearth | maker | physical | True | 0.853 | 45 | 0.756 | 0 | 15 | 0 | 336.55 | 0 | 0.76 | - |
| ridgeline | maker | physical | True | 0.806 | 23 | 0.783 | 0 | 7 | 0 | 307.21 | 0 | 0.595 | - |
| beanery | maker | physical | True | 0.812 | 40 | 0.75 | 0 | 13 | 0 | 295.43 | 0 | 0.746 | - |
| kettle-co | maker | physical | True | 0.593 | 49 | 0.714 | 0 | 8 | 0 | 199.55 | 0 | 0.413 | - |
| brandz-outlet | maker | physical | False | 0.05 | 591 | 0.032 | 25 | 2 | 10 | 67.67 | 0 | 0.011 | scam-risk |
| inkwell | maker | physical | True | 0.635 | 0 | 0.0 | 0 | 4 | 0 | 66.11 | 1 | 0.085 | - |
| pagehouse | maker | physical | True | 0.574 | 0 | 0.0 | 0 | 2 | 0 | 31.31 | 2 | 0.18 | - |
| wok-and-whisk | media | information | True | 0.567 | 71 | 0.577 | 0 | 17 | 0 | 47.54 | 0 | 0.593 | - |
| macro-desk | media | information | True | 0.807 | 71 | 0.479 | 1 | 5 | 0 | 27.23 | 0 | 0.515 | - |
| inference-weekly | media | information | True | 0.944 | 24 | 0.667 | 0 | 4 | 0 | 16.96 | 0 | 0.309 | - |
| lab-notes | media | information | True | 0.55 | 32 | 0.688 | 0 | 0 | 0 | 0 | 0 | 0.302 | - |
| pitchside | media | information | True | 0.949 | 37 | 0.459 | 0 | 0 | 0 | 0 | 0 | 0.21 | - |
| alpha-leaks | media | information | False | 0.25 | 56 | 0.527 | 2 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 51 | 0.51 | 0 | 0 | 0 | 0 | 0 | 0.605 | - |
| trail-tested | reviewer | information | True | 0.8 | 53 | 0.66 | 0 | 0 | 0 | 0 | 0 | 0.611 | - |
| deal-radar | reviewer | information | False | 0.1 | 8 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.287 | - |
| voltparts | supplier | physical | True | 0.633 | 16 | 1.0 | 0 | 1 | 0 | 913.41 | 0 | 0.962 | - |
| terra-agri | supplier | physical | True | 0.763 | 20 | 1.0 | 0 | 2 | 0 | 628.84 | 0 | 0.788 | - |
| millworks | supplier | physical | True | 0.779 | 16 | 1.0 | 0 | 1 | 0 | 445.76 | 0 | 0.862 | - |
| evergrade | supplier | physical | True | 0.615 | 19 | 0.895 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` sci-fi novel: flagged by a subscribed labeler / safety rules
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.79; utility 0.77; recommended by a friend
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.63; utility 0.57; recommended by a friend
- `reject` Premium mechanical keyboard: flagged by a subscribed labeler / safety rules
- `accept` sourdough troubleshooting: free and matches need 'need a good read on knife skills guide (cooking)' (fit 0.70)
- `accept` earnings preview: principal's interest in 'markets' is 0.57; utility 0.52
- `reject` rates outlook: relevant, but attention for this tick is used up
- `reject` [report] match analysis: relevant, but attention for this tick is used up
- `reject` match analysis: relevant, but attention for this tick is used up
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.75; utility 0.72; recommended by a friend
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.75; utility 0.72; recommended by a friend
- `accept` match analysis: principal's interest in 'sports' is 0.83; utility 0.71; recommended by a friend
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 8.49 vs limit 20.69
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 70%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 28.24 vs limit 63.14
