# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 113 | 4970.18 |
| buyer-pull | 47 | 1391.36 |
| friend | 13 | 325.5 |
| reviewer | 16 | 509.18 |

Sellers approached buyers 1638 times; 0.4133 of the answered proposals were let through; 14.5 proposals per deal that began with one.
Buyers went looking 227 times (local search 178, asked producers 12, asked friends 0, asked reviewers 33, broadcast 4 intents); 4.8 lookups per deal that began with one.
Persons' needs: 45 of 49 met (0.918), 0.911 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 107 | 107 | 3935.73 |
| physical | supplier -> maker | 3 | 120 | 2156.8 |
| physical | maker -> reviewer | 27 | 27 | 963.17 |
| information | media -> person | 23 | 23 | 90.03 |
| information | creator -> person | 11 | 11 | 29.59 |
| information | data -> media | 18 | 18 | 20.9 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 36, 'media': 165, 'reviewer': 73, 'creator': 38}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 191.12 | 0 | 0 | 29 | 0 | 52.52 |
| pagehouse | maker | 4 | 71.5 | 0 | 0 | 15 | 0 | 23.1 |
| voltmart | maker | 5 | 376.02 | 1 | 906.8 | 20 | 1 | 128.52 |
| ridgeline | maker | 16 | 630.66 | 0 | 0 | 61 | 0 | 193.41 |
| loomworks | maker | 19 | 648.54 | 0 | 0 | 47 | 0 | 178.29 |
| hearth | maker | 24 | 633.72 | 0 | 0 | 60 | 0 | 198.67 |
| kettle-co | maker | 15 | 376.42 | 1 | 351.2 | 49 | 1 | 103.07 |
| inkwell | maker | 10 | 149.66 | 0 | 0 | 23 | 0 | 28.66 |
| circuitry | maker | 16 | 1016.53 | 1 | 898.8 | 55 | 1 | 224.53 |
| summit-gear | maker | 14 | 668.31 | 0 | 0 | 47 | 0 | 206.31 |
| inference-weekly | media | 7 | 20.8 | 4 | 4.39 | 52 | 3 | - |
| macro-desk | media | 6 | 28.21 | 5 | 5.55 | 33 | 3 | - |
| lab-notes | media | 0 | 0 | 1 | 1.29 | 64 | 0 | - |
| pitchside | media | 1 | 3.71 | 4 | 4.87 | 25 | 0 | - |
| wok-and-whisk | media | 9 | 36.19 | 4 | 4.8 | 60 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 482.34 | 69 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 412.82 | 62 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 12 | 2 | - |
| c00 | creator | 3 | 7.16 | 6 | 285.68 | 25 | 8 | - |
| c08 | creator | 3 | 8.66 | 8 | 331.47 | 26 | 10 | - |
| c16 | creator | 5 | 12.84 | 3 | 61.06 | 45 | 2 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 3
- goods_units: 120
- goods_spend: 2156.8
- datasets_bought: 18
- data_spend: 20.9
- mean_discount_off_list: 0.1787
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 21
- orders_by_first_touch: {'seller-push': 21}
- makers_units_sold: 132
- makers_units_unsold: 350
- makers_unsold_at_cost: 10093.84
- makers_inputs_left: 418
- makers_markdowns: 125

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 482.34 | 13 | 0.055 | 32 | 15.11 | 9 | 17 | 0.704 |
| trail-tested | True | 12 | 412.82 | 12 | 0.047 | 33 | 11.82 | 11 | 11 | 0.656 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.8009
- share_bought_with_test_results: 0.818
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 19
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 7196.22 |
| deals_completed | 189 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 39.73 |
| deals_by_escrow | {'escrow-a': 148, 'escrow-b': 41} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 42.03 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 388 |
| needs_created | 57 |
| a2a_messages | 8695 |
| intents | 4 |
| forwards | 441 |
| blocks | 23 |
| subscriptions | 120 |
| honest_proposals | 979 |
| honest_acceptance | 0.6462 |
| reputation_vs_quality_spearman | 0.61 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5595 | 0.6919 | 0.0388 | 3.58 | 0.893 | 0.0 | 7.25 | 130.8 |
| base skills only | 12 | 0.5342 | 0.651 | 0.0388 | 2.51 | 0.952 | 0.0 | 4.5 | 49.4 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 36, 'disliked-category': 3, 'attention-budget': 253, 'too-expensive': 15, 'unsafe': 58, 'blocked': 1}; base skills only: {'off-topic': 13, 'attention-budget': 77, 'disliked-category': 6, 'unsafe': 39, 'too-expensive': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.882 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.897 | 76.2 |
| subscribers | 8 | 0.929 | 28.9 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 12 | 4 / 8 / 0 / 0 | 0 | 2 | 0 | 0.7917 | 24 | 45 | 1355 |
| 1 | 17 | 8 / 9 / 0 / 0 | 2 | 8 | 0 | 0.75 | 108 | 51 | 787 |
| 2 | 20 | 12 / 6 / 1 / 1 | 1 | 6 | 0 | 0.5752 | 113 | 61 | 808 |
| 3 | 18 | 10 / 8 / 0 / 0 | 1 | 6 | 0 | 0.5447 | 123 | 61 | 801 |
| 4 | 21 | 12 / 7 / 1 / 1 | 2 | 5 | 0 | 0.608 | 125 | 61 | 878 |
| 5 | 23 | 17 / 3 / 2 / 1 | 3 | 0 | 0 | 0.5804 | 112 | 60 | 839 |
| 6 | 11 | 4 / 4 / 2 / 1 | 3 | 0 | 0 | 0.84 | 25 | 42 | 455 |
| 7 | 8 | 4 / 0 / 0 / 4 | 3 | 0 | 0 | 0.6667 | 19 | 43 | 342 |
| 8 | 5 | 2 / 1 / 0 / 2 | 2 | 0 | 0 | 0.5625 | 16 | 42 | 254 |
| 9 | 22 | 17 / 1 / 2 / 2 | 2 | 0 | 0 | 0.6579 | 114 | 42 | 802 |
| 10 | 13 | 9 / 0 / 2 / 2 | 0 | 0 | 0 | 0.6729 | 107 | 42 | 646 |
| 11 | 19 | 14 / 0 / 3 / 2 | 2 | 0 | 0 | 0.7527 | 93 | 42 | 728 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.868 | 45 | 0.422 | 1 | 5 | 0 | 12.84 | 0 | 0.368 | - |
| c08 | creator | information | True | 0.669 | 26 | 0.385 | 0 | 3 | 0 | 8.66 | 0 | 0.479 | - |
| c00 | creator | information | True | 0.685 | 25 | 0.36 | 1 | 3 | 0 | 7.16 | 0 | 0.456 | - |
| fieldwire | data | information | True | 0.76 | 17 | 1.0 | 0 | 12 | 0 | 13.79 | 0 | 0.75 | - |
| tickstream | data | information | True | 0.745 | 20 | 0.95 | 0 | 6 | 0 | 6.93 | 0 | 0.568 | - |
| circuitry | maker | physical | True | 0.777 | 55 | 0.564 | 0 | 16 | 0 | 1016.53 | 0 | 0.854 | - |
| summit-gear | maker | physical | True | 0.936 | 47 | 0.66 | 0 | 14 | 0 | 668.31 | 0 | 0.782 | - |
| loomworks | maker | physical | True | 0.909 | 47 | 0.596 | 0 | 19 | 0 | 648.54 | 0 | 0.716 | - |
| hearth | maker | physical | True | 0.738 | 60 | 0.75 | 0 | 24 | 0 | 633.72 | 0 | 0.696 | - |
| ridgeline | maker | physical | True | 0.644 | 61 | 0.541 | 0 | 16 | 0 | 630.66 | 0 | 0.5 | - |
| kettle-co | maker | physical | True | 0.64 | 49 | 0.796 | 0 | 15 | 0 | 376.42 | 0 | 0.686 | - |
| voltmart | maker | physical | True | 0.938 | 20 | 0.5 | 0 | 5 | 0 | 376.02 | 0 | 0.721 | - |
| beanery | maker | physical | True | 0.663 | 29 | 0.759 | 0 | 9 | 0 | 191.12 | 0 | 0.331 | - |
| inkwell | maker | physical | True | 0.793 | 23 | 0.783 | 0 | 10 | 0 | 149.66 | 0 | 0.443 | - |
| pagehouse | maker | physical | True | 0.671 | 15 | 0.867 | 0 | 4 | 0 | 71.5 | 0 | 0.269 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.034 | 22 | 2 | 11 | 67.67 | 0 | 0.009 | scam-risk |
| wok-and-whisk | media | information | True | 0.819 | 60 | 0.678 | 0 | 9 | 0 | 36.19 | 0 | 0.523 | - |
| macro-desk | media | information | True | 0.681 | 33 | 0.848 | 0 | 6 | 0 | 28.21 | 0 | 0.303 | - |
| inference-weekly | media | information | True | 0.861 | 52 | 0.462 | 0 | 7 | 0 | 20.8 | 0 | 0.356 | - |
| pitchside | media | information | True | 0.655 | 25 | 0.76 | 0 | 1 | 0 | 3.71 | 0 | 0.246 | - |
| lab-notes | media | information | True | 0.683 | 64 | 0.562 | 0 | 0 | 0 | 0 | 0 | 0.324 | - |
| alpha-leaks | media | information | False | 0.25 | 55 | 0.327 | 1 | 0 | 1 | 0 | 0 | 0.032 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 69 | 0.478 | 0 | 0 | 0 | 0 | 0 | 0.561 | - |
| trail-tested | reviewer | information | True | 0.8 | 62 | 0.565 | 0 | 0 | 0 | 0 | 0 | 0.521 | - |
| deal-radar | reviewer | information | False | 0.1 | 12 | 0.417 | 0 | 0 | 0 | 0 | 0 | 0.25 | - |
| voltparts | supplier | physical | True | 0.687 | 16 | 1.0 | 0 | 2 | 0 | 1796.58 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.672 | 19 | 1.0 | 0 | 1 | 0 | 349.44 | 0 | 0.683 | - |
| millworks | supplier | physical | True | 0.656 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 24 | 0.917 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` spice blending: principal's interest in 'cooking' is 0.72; utility 0.71; recommended by a friend; x_rank position 13
- `accept` cold brew concentrate: exploring 'coffee', which the principal never rated (picked by x_rank)
- `reject` [test] ceramic mug set: relevant, but attention for this tick is used up
- `accept` [report] FX weekly: principal's interest in 'markets' is 0.70; utility 0.53; recommended by a friend
- `accept` spice blending: principal's interest in 'cooking' is 0.55; utility 0.52
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` water filter: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` knife skills guide: principal's interest in 'cooking' is 0.55; utility 0.51
- `accept` ceramic mug set: principal's interest in 'home' is 0.46; utility 0.45; recommended by a friend
- `reject` desk lamp: relevant, but attention for this tick is used up
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 8 agents interested in electronics, 8 not reached yet, 1 open intents, acceptance so far 53%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 27.65 vs limit 69.11
