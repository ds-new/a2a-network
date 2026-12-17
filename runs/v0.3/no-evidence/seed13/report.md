# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 13. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 113 | 3470.29 |
| buyer-pull | 53 | 1992.09 |
| friend | 13 | 315.2 |
| reviewer | 0 | 0 |

Sellers approached buyers 1624 times; 0.4394 of the answered proposals were let through; 14.4 proposals per deal that began with one.
Buyers went looking 239 times (local search 216, asked producers 18, asked friends 0, asked reviewers 0, broadcast 5 intents); 4.5 lookups per deal that began with one.
Persons' needs: 54 of 59 met (0.915), 0.833 of those in the round they came up. 9 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 127 | 127 | 3846.45 |
| physical | maker -> reviewer | 24 | 24 | 953.58 |
| physical | supplier -> maker | 3 | 120 | 920.8 |
| information | media -> person | 5 | 5 | 22.5 |
| information | data -> media | 14 | 14 | 17.65 |
| information | creator -> person | 6 | 6 | 16.6 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 135, 'reviewer': 81, 'creator': 50}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 30 | 626.49 | 1 | 272.8 | 84 | 1 | 173.97 |
| pagehouse | maker | 7 | 122.08 | 0 | 0 | 27 | 0 | 37.38 |
| voltmart | maker | 7 | 539.41 | 0 | 0 | 31 | 0 | 192.91 |
| ridgeline | maker | 16 | 617.31 | 0 | 0 | 61 | 0 | 188.31 |
| loomworks | maker | 10 | 379.23 | 1 | 433.2 | 39 | 1 | 131.73 |
| hearth | maker | 8 | 187.04 | 0 | 0 | 28 | 0 | 59.99 |
| kettle-co | maker | 30 | 736.8 | 0 | 0 | 74 | 0 | 213.2 |
| inkwell | maker | 21 | 357.07 | 1 | 214.8 | 47 | 1 | 102.97 |
| circuitry | maker | 8 | 552.51 | 0 | 0 | 28 | 0 | 156.51 |
| summit-gear | maker | 12 | 577.19 | 0 | 0 | 19 | 0 | 181.19 |
| inference-weekly | media | 0 | 0 | 1 | 1.31 | 33 | 0 | - |
| macro-desk | media | 1 | 5.46 | 2 | 2.34 | 25 | 2 | - |
| lab-notes | media | 2 | 9.89 | 6 | 7.89 | 46 | 2 | - |
| pitchside | media | 2 | 6.43 | 2 | 2.36 | 31 | 7 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.75 | 82 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 439.29 | 70 | 32 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 446.28 | 68 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 9 | 2 | - |
| c00 | creator | 1 | 2.84 | 7 | 127.31 | 24 | 7 | - |
| c08 | creator | 4 | 11.68 | 7 | 209.22 | 25 | 8 | - |
| c16 | creator | 1 | 2.02 | 10 | 370.85 | 25 | 4 | - |

## Supply chain (derived demand)

- input_orders: 17
- goods_lots: 3
- goods_units: 120
- goods_spend: 920.8
- datasets_bought: 14
- data_spend: 17.65
- mean_discount_off_list: 0.1565
- quotes_compared_per_order: 2.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 18
- orders_by_first_touch: {'seller-push': 17}
- makers_units_sold: 149
- makers_units_unsold: 375
- makers_unsold_at_cost: 9240.59
- makers_inputs_left: 376
- makers_markdowns: 112

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 439.29 | 11 | 0.036 | 0 | 0 | 0 | 17 | 0.628 |
| trail-tested | True | 11 | 446.28 | 11 | 0.044 | 0 | 0 | 0 | 14 | 0.622 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.7805
- share_bought_with_test_results: 0.781
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 5777.58 |
| deals_completed | 179 |
| deals_refunded | 11 |
| platform_fee | 0.0 |
| escrow_fees | 32.0 |
| deals_by_escrow | {'escrow-a': 146, 'escrow-b': 33} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.75 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 370 |
| needs_created | 72 |
| a2a_messages | 8654 |
| intents | 5 |
| forwards | 508 |
| blocks | 23 |
| subscriptions | 140 |
| honest_proposals | 987 |
| honest_acceptance | 0.6878 |
| reputation_vs_quality_spearman | 0.333 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5569 | 0.6691 | 0.0335 | 3.74 | 0.926 | 0.0 | 7.25 | 91.47 |
| base skills only | 12 | 0.5461 | 0.6353 | 0.0321 | 3.03 | 0.906 | 0.0 | 4.25 | 48.67 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 63, 'attention-budget': 210, 'too-expensive': 23, 'unsafe': 91, 'blocked': 1}; base skills only: {'off-topic': 10, 'disliked-category': 2, 'too-expensive': 9, 'attention-budget': 31, 'not-shippable': 20, 'unsafe': 27}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.893 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.935 | 70.5 |
| subscribers | 8 | 0.895 | 35.5 |
| private | 3 | 0.889 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 | 0 | 6 | 0 | 1.0 | 16 | 36 | 1159 |
| 1 | 16 | 7 / 9 / 0 / 0 | 2 | 4 | 0 | 0.6281 | 122 | 48 | 813 |
| 2 | 24 | 14 / 8 / 2 / 0 | 2 | 6 | 0 | 0.6 | 107 | 51 | 884 |
| 3 | 25 | 14 / 8 / 3 / 0 | 2 | 6 | 0 | 0.646 | 114 | 62 | 907 |
| 4 | 20 | 13 / 5 / 2 / 0 | 1 | 2 | 0 | 0.648 | 127 | 61 | 916 |
| 5 | 14 | 9 / 3 / 2 / 0 | 0 | 0 | 0 | 0.5818 | 110 | 60 | 723 |
| 6 | 10 | 9 / 1 / 0 / 0 | 5 | 0 | 0 | 0.8529 | 34 | 52 | 457 |
| 7 | 3 | 0 / 2 / 1 / 0 | 0 | 0 | 0 | 0.8824 | 17 | 42 | 281 |
| 8 | 13 | 6 / 6 / 1 / 0 | 1 | 0 | 0 | 0.6923 | 13 | 52 | 418 |
| 9 | 20 | 19 / 0 / 1 / 0 | 3 | 0 | 0 | 0.7913 | 115 | 42 | 738 |
| 10 | 14 | 11 / 2 / 1 / 0 | 1 | 0 | 1 | 0.7117 | 113 | 42 | 655 |
| 11 | 13 | 10 / 3 / 0 / 0 | 0 | 0 | 0 | 0.7835 | 99 | 42 | 703 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.563 | 25 | 0.28 | 0 | 4 | 0 | 11.68 | 0 | 0.433 | - |
| c00 | creator | information | True | 0.823 | 24 | 0.875 | 0 | 1 | 0 | 2.84 | 0 | 0.357 | - |
| c16 | creator | information | True | 0.521 | 25 | 0.88 | 0 | 1 | 0 | 2.02 | 0 | 0.573 | - |
| fieldwire | data | information | True | 0.904 | 17 | 1.0 | 0 | 9 | 0 | 11.33 | 0 | 0.764 | - |
| tickstream | data | information | True | 0.65 | 19 | 1.0 | 0 | 5 | 0 | 6.18 | 0 | 0.389 | - |
| kettle-co | maker | physical | True | 0.759 | 74 | 0.726 | 0 | 30 | 0 | 736.8 | 0 | 0.926 | - |
| beanery | maker | physical | True | 0.66 | 84 | 0.663 | 0 | 30 | 0 | 626.49 | 0 | 0.906 | - |
| ridgeline | maker | physical | True | 0.722 | 61 | 0.767 | 0 | 16 | 0 | 617.31 | 0 | 0.677 | - |
| summit-gear | maker | physical | True | 0.722 | 19 | 0.944 | 0 | 12 | 0 | 577.19 | 0 | 0.617 | - |
| circuitry | maker | physical | True | 0.644 | 28 | 0.519 | 0 | 8 | 0 | 552.51 | 0 | 0.639 | - |
| voltmart | maker | physical | True | 0.644 | 31 | 0.571 | 0 | 7 | 0 | 539.41 | 0 | 0.532 | - |
| loomworks | maker | physical | True | 0.878 | 39 | 0.868 | 0 | 10 | 0 | 379.23 | 0 | 0.728 | - |
| inkwell | maker | physical | True | 0.906 | 47 | 0.745 | 0 | 21 | 0 | 357.07 | 0 | 0.82 | - |
| hearth | maker | physical | True | 0.726 | 28 | 0.786 | 0 | 8 | 0 | 187.04 | 0 | 0.461 | - |
| pagehouse | maker | physical | True | 0.93 | 27 | 0.704 | 0 | 7 | 0 | 122.08 | 0 | 0.486 | - |
| brandz-outlet | maker | physical | False | 0.05 | 590 | 0.024 | 21 | 2 | 9 | 67.67 | 0 | 0.013 | scam-risk |
| lab-notes | media | information | True | 0.839 | 46 | 0.543 | 0 | 2 | 0 | 9.89 | 0 | 0.281 | - |
| pitchside | media | information | True | 0.782 | 31 | 0.548 | 1 | 2 | 0 | 6.43 | 0 | 0.248 | - |
| macro-desk | media | information | True | 0.758 | 25 | 0.64 | 0 | 1 | 0 | 5.46 | 0 | 0.371 | - |
| inference-weekly | media | information | True | 0.631 | 33 | 0.424 | 1 | 0 | 0 | 0 | 0 | 0.101 | - |
| wok-and-whisk | media | information | True | 0.623 | 82 | 0.61 | 0 | 0 | 0 | 0 | 0 | 0.393 | - |
| alpha-leaks | media | information | False | 0.25 | 38 | 0.361 | 0 | 0 | 2 | 0 | 0 | 0.021 | - |
| bench-lab | reviewer | information | True | 0.8 | 70 | 0.557 | 0 | 0 | 0 | 0 | 0 | 0.607 | - |
| trail-tested | reviewer | information | True | 0.8 | 68 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.592 | - |
| deal-radar | reviewer | information | False | 0.1 | 9 | 0.889 | 0 | 0 | 0 | 0 | 0 | 0.281 | - |
| millworks | supplier | physical | True | 0.679 | 16 | 1.0 | 0 | 2 | 0 | 644.76 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.897 | 29 | 1.0 | 0 | 1 | 0 | 271.44 | 0 | 0.882 | - |
| voltparts | supplier | physical | True | 0.786 | 16 | 0.938 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.813 | 23 | 0.957 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` history of computing: principal's interest in 'books' is 0.93; utility 0.84
- `accept` battery chemistry: principal's interest in 'science' is 0.84; utility 0.71
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` cold brew concentrate: principal's interest in 'coffee' is 0.77; utility 0.73
- `accept` wool socks: principal's interest in 'apparel' is 0.77; utility 0.70
- `accept` exoplanet roundup: principal's interest in 'science' is 0.74; utility 0.68
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.74; utility 0.68
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.74; utility 0.67
- `accept` [report] notes on LLM inference costs: principal's interest in 'ai' is 0.60; utility 0.29
- `accept` pour-over kit: principal's interest in 'coffee' is 0.80; utility 0.81; recommended by a friend
- `accept` single-origin beans: principal's interest in 'coffee' is 0.80; utility 0.80; recommended by a friend
- `accept` pour-over kit: principal's interest in 'coffee' is 0.80; utility 0.76
- `produce` coffee: 11 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 55%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.67, list 8.16 vs limit 17.75; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
