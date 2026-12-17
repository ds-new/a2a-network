# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 16. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 111 | 5186.51 |
| buyer-pull | 44 | 1256.99 |
| friend | 26 | 765.96 |
| reviewer | 0 | 0 |

Sellers approached buyers 1715 times; 0.4098 of the answered proposals were let through; 15.5 proposals per deal that began with one.
Buyers went looking 271 times (local search 241, asked producers 24, asked friends 0, asked reviewers 0, broadcast 6 intents); 6.2 lookups per deal that began with one.
Persons' needs: 53 of 60 met (0.883), 0.811 of those in the round they came up. 10 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 107 | 107 | 4108.91 |
| physical | supplier -> maker | 3 | 120 | 2146.8 |
| physical | maker -> reviewer | 23 | 23 | 814.43 |
| information | media -> person | 28 | 28 | 105.56 |
| information | data -> media | 16 | 16 | 19.87 |
| information | creator -> person | 4 | 4 | 13.89 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 184, 'reviewer': 55, 'creator': 88}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 24 | 532.92 | 1 | 323.6 | 54 | 0 | 163.94 |
| pagehouse | maker | 9 | 149.74 | 0 | 0 | 29 | 0 | 40.84 |
| voltmart | maker | 10 | 726.29 | 1 | 966 | 57 | 0 | 234.14 |
| ridgeline | maker | 18 | 893.36 | 0 | 0 | 45 | 0 | 315.86 |
| loomworks | maker | 5 | 161.01 | 0 | 0 | 26 | 0 | 37.26 |
| hearth | maker | 12 | 278.33 | 0 | 0 | 44 | 0 | 74.28 |
| kettle-co | maker | 17 | 430.44 | 0 | 0 | 55 | 0 | 133.99 |
| inkwell | maker | 6 | 104.9 | 0 | 0 | 34 | 0 | 32.3 |
| circuitry | maker | 15 | 1019.02 | 1 | 857.2 | 53 | 1 | 282.09 |
| summit-gear | maker | 12 | 502.81 | 0 | 0 | 32 | 0 | 106.81 |
| inference-weekly | media | 3 | 10.78 | 2 | 2.68 | 64 | 1 | - |
| macro-desk | media | 11 | 34.6 | 3 | 3.38 | 60 | 11 | - |
| lab-notes | media | 5 | 22.55 | 3 | 3.65 | 81 | 1 | - |
| pitchside | media | 1 | 5.63 | 3 | 3.77 | 45 | 14 | - |
| wok-and-whisk | media | 8 | 29.06 | 5 | 6.39 | 41 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 311.18 | 30 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 435.24 | 64 | 40 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 11 | 2 | - |
| c00 | creator | 0 | 0 | 9 | 297.76 | 8 | 5 | - |
| c08 | creator | 3 | 10.41 | 10 | 352.63 | 62 | 5 | - |
| c16 | creator | 1 | 2.61 | 7 | 271.56 | 65 | 9 | - |

## Supply chain (derived demand)

- input_orders: 19
- goods_lots: 3
- goods_units: 120
- goods_spend: 2146.8
- datasets_bought: 16
- data_spend: 19.87
- mean_discount_off_list: 0.1714
- quotes_compared_per_order: 1.33
- production_blocked: 4
- shortages_reported: 4
- input_needs_opened: 21
- orders_by_first_touch: {'seller-push': 18, 'buyer-pull': 1}
- makers_units_sold: 128
- makers_units_unsold: 392
- makers_unsold_at_cost: 11222.17
- makers_inputs_left: 380
- makers_markdowns: 121

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 311.18 | 9 | 0.046 | 0 | 0 | 0 | 20 | 0.658 |
| trail-tested | True | 12 | 435.24 | 12 | 0.045 | 0 | 0 | 0 | 15 | 0.6 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 22
- mean_true_quality_bought: 0.7955
- share_bought_with_test_results: 0.636
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 7209.46 |
| deals_completed | 181 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 37.49 |
| deals_by_escrow | {'escrow-a': 160, 'escrow-b': 21} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 34.07 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 374 |
| needs_created | 69 |
| a2a_messages | 8932 |
| intents | 6 |
| forwards | 588 |
| blocks | 25 |
| subscriptions | 131 |
| honest_proposals | 1064 |
| honest_acceptance | 0.6284 |
| reputation_vs_quality_spearman | 0.45 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5879 | 0.679 | 0.0141 | 3.94 | 0.871 | 0.0 | 7.08 | 107.54 |
| base skills only | 12 | 0.5508 | 0.6597 | 0.0208 | 3.0 | 0.897 | 0.0 | 4.5 | 45.38 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 23, 'too-expensive': 24, 'attention-budget': 285, 'unsafe': 67, 'blocked': 2}; base skills only: {'off-topic': 12, 'not-shippable': 39, 'disliked-category': 2, 'attention-budget': 52, 'too-expensive': 4, 'unsafe': 30}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.895 after learning vs 0.908 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.886 | 79.2 |
| subscribers | 8 | 0.889 | 33.4 |
| private | 3 | 0.857 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 2 / 8 / 0 / 0 | 0 | 4 | 0 | 0.963 | 27 | 39 | 1271 |
| 1 | 17 | 9 / 7 / 1 / 0 | 1 | 6 | 0 | 0.6031 | 133 | 60 | 886 |
| 2 | 23 | 13 / 8 / 2 / 0 | 3 | 6 | 0 | 0.5868 | 122 | 52 | 891 |
| 3 | 18 | 10 / 6 / 2 / 0 | 3 | 4 | 0 | 0.5581 | 129 | 60 | 825 |
| 4 | 23 | 17 / 5 / 1 / 0 | 2 | 3 | 0 | 0.6016 | 123 | 61 | 890 |
| 5 | 19 | 14 / 2 / 3 / 0 | 3 | 0 | 0 | 0.608 | 126 | 61 | 800 |
| 6 | 5 | 0 / 3 / 2 / 0 | 0 | 0 | 0 | 0.75 | 24 | 48 | 363 |
| 7 | 14 | 7 / 2 / 5 / 0 | 2 | 0 | 1 | 0.65 | 21 | 42 | 483 |
| 8 | 6 | 3 / 1 / 2 / 0 | 2 | 0 | 0 | 0.9 | 11 | 43 | 319 |
| 9 | 18 | 13 / 2 / 3 / 0 | 3 | 0 | 1 | 0.6525 | 120 | 42 | 769 |
| 10 | 16 | 12 / 0 / 4 / 0 | 0 | 0 | 2 | 0.625 | 121 | 42 | 787 |
| 11 | 12 | 11 / 0 / 1 / 0 | 0 | 0 | 0 | 0.6822 | 107 | 42 | 648 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.695 | 62 | 0.629 | 0 | 3 | 0 | 10.41 | 0 | 0.587 | - |
| c16 | creator | information | True | 0.526 | 65 | 0.631 | 0 | 1 | 0 | 2.61 | 0 | 0.458 | - |
| c00 | creator | information | True | 0.687 | 8 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.407 | - |
| fieldwire | data | information | True | 0.625 | 15 | 0.867 | 0 | 9 | 0 | 11.33 | 0 | 0.722 | - |
| tickstream | data | information | True | 0.811 | 23 | 0.87 | 0 | 7 | 0 | 8.38 | 0 | 0.822 | - |
| circuitry | maker | physical | True | 0.883 | 53 | 0.604 | 1 | 15 | 0 | 1019.02 | 0 | 0.876 | - |
| ridgeline | maker | physical | True | 0.719 | 45 | 0.711 | 0 | 18 | 0 | 893.36 | 0 | 0.809 | - |
| voltmart | maker | physical | True | 0.695 | 57 | 0.625 | 0 | 10 | 0 | 726.29 | 0 | 0.801 | - |
| beanery | maker | physical | True | 0.907 | 54 | 0.635 | 0 | 24 | 0 | 532.92 | 0 | 0.876 | - |
| summit-gear | maker | physical | True | 0.608 | 32 | 0.688 | 1 | 12 | 0 | 502.81 | 0 | 0.472 | - |
| kettle-co | maker | physical | True | 0.616 | 55 | 0.566 | 0 | 17 | 0 | 430.44 | 0 | 0.535 | - |
| hearth | maker | physical | True | 0.644 | 44 | 0.381 | 2 | 12 | 0 | 278.33 | 0 | 0.56 | - |
| loomworks | maker | physical | True | 0.663 | 26 | 0.615 | 0 | 5 | 0 | 161.01 | 0 | 0.357 | - |
| pagehouse | maker | physical | True | 0.733 | 29 | 0.69 | 0 | 9 | 0 | 149.74 | 0 | 0.41 | - |
| inkwell | maker | physical | True | 0.556 | 34 | 0.606 | 0 | 6 | 0 | 104.9 | 0 | 0.255 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.01 | 25 | 2 | 9 | 67.67 | 0 | 0.012 | scam-risk |
| macro-desk | media | information | True | 0.8 | 60 | 0.483 | 0 | 11 | 0 | 34.6 | 0 | 0.598 | - |
| wok-and-whisk | media | information | True | 0.646 | 41 | 0.585 | 0 | 8 | 0 | 29.06 | 0 | 0.507 | - |
| lab-notes | media | information | True | 0.926 | 81 | 0.519 | 0 | 5 | 0 | 22.55 | 0 | 0.461 | - |
| inference-weekly | media | information | True | 0.767 | 64 | 0.547 | 0 | 3 | 0 | 10.78 | 0 | 0.365 | - |
| pitchside | media | information | True | 0.91 | 45 | 0.705 | 0 | 1 | 0 | 5.63 | 0 | 0.264 | - |
| alpha-leaks | media | information | False | 0.25 | 48 | 0.489 | 0 | 0 | 1 | 0 | 0 | 0.05 | - |
| bench-lab | reviewer | information | True | 0.8 | 30 | 0.433 | 0 | 0 | 0 | 0 | 0 | 0.475 | - |
| trail-tested | reviewer | information | True | 0.8 | 64 | 0.578 | 0 | 0 | 0 | 0 | 0 | 0.526 | - |
| deal-radar | reviewer | information | False | 0.1 | 11 | 0.455 | 0 | 0 | 0 | 0 | 0 | 0.261 | - |
| voltparts | supplier | physical | True | 0.717 | 16 | 1.0 | 0 | 2 | 0 | 1814.08 | 0 | 0.989 | - |
| terra-agri | supplier | physical | True | 0.756 | 25 | 1.0 | 0 | 1 | 0 | 321.98 | 0 | 0.614 | - |
| millworks | supplier | physical | True | 0.822 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.935 | 20 | 0.9 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` espresso blend: principal's interest in 'coffee' is 0.57; utility 0.53; recommended by a friend
- `accept` [test] pour-over kit: principal's interest in 'coffee' is 0.57; utility 0.52; recommended by a friend
- `accept` cold brew concentrate: principal's interest in 'coffee' is 0.57; utility 0.43
- `accept` pour-over kit: principal's interest in 'coffee' is 0.63; utility 0.62; recommended by a friend
- `accept` [report] match analysis: principal's interest in 'sports' is 0.69; utility 0.51
- `accept` [test] mechanical keyboard: principal's interest in 'electronics' is 0.40; utility 0.33
- `accept` espresso blend: principal's interest in 'coffee' is 0.84; utility 0.76
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.75; utility 0.63
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.75; utility 0.63
- `buy` [report] fusion progress recap: best match for need 'need a good read on fusion progress recap (science)': fit 1.00, trust 0.79, list 4.04 vs limit 6.53
- `accept` cold brew concentrate: principal's interest in 'coffee' is 0.82; utility 0.79
- `accept` rain jacket: principal's interest in 'apparel' is 0.60; utility 0.53; recommended by a friend
- `produce` coffee: 8 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 55%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.68, list 9.96 vs limit 21.04
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.67, list 29.72 vs limit 53.47
